import time
import httpx
import pytest
from sqlalchemy import select
from backend.app import auth
from backend.app.models import Profile

@pytest.mark.parametrize('path',['/api/me','/api/me/permissions','/api/moderation/status'])
def test_no_token(client,path): assert client.get(path).status_code==401

def test_invalid_token(client,signed):
    assert client.get('/api/me',headers={'Authorization':'Bearer invalid'}).status_code==401

@pytest.mark.parametrize('claims',[{'exp':1},{'iss':'https://attacker.invalid'},{'aud':'wrong'},{'sub':'invalid'},{'session_id':'invalid'}])
def test_invalid_claims(client,signed,claims):
    assert client.get('/api/me',headers=signed(**claims)).status_code==401

def test_bad_signature(client,signed):
    import jwt
    from cryptography.hazmat.primitives.asymmetric import rsa
    headers=signed();claims=jwt.decode(headers['Authorization'][7:],options={'verify_signature':False})
    headers['Authorization']='Bearer '+jwt.encode(claims,rsa.generate_private_key(public_exponent=65537,key_size=2048),algorithm='RS256')
    assert client.get('/api/me',headers=headers).status_code==401

def test_profile_persists_and_role_is_not_metadata(client,signed):
    headers=signed();first=client.get('/api/me',headers=headers)
    assert first.status_code==200
    p=first.json();assert p['role']=='tourist'
    result=client.patch('/api/me',headers=headers,json={'name':'Renan Souza','phone':'+55 22 99999-9999'})
    assert result.status_code==200
    assert client.get('/api/me',headers=headers).json()['name']=='Renan Souza'
    with client.db_factory() as db: assert db.get(Profile,p['id']).name=='Renan Souza'
    assert client.get('/api/me/permissions',headers=headers).json()['permissions']==['profile:read','profile:write']

def test_cross_user_and_privilege_escalation(client,signed):
    a,b=signed(),signed();pa=client.get('/api/me',headers=a).json();pb=client.get('/api/me',headers=b).json()
    for data in [{'id':pb['id'],'name':'Invader'},{'role':'administrator'},{'status':'active'},{'email':'other@example.org'},{'name':None},{'name':' '}]:
        assert client.patch('/api/me',headers=a,json=data).status_code==422
    assert client.patch('/api/me/'+pb['id'],headers=a,json={'name':'Invader'}).status_code in (404,405)
    assert client.get('/api/me',headers=b).json()['name']==pb['name']
    assert client.get('/api/moderation/status',headers=a).status_code==403
    assert client.get('/api/contents?include_pending=true',headers=a).status_code==403
    assert client.post('/api/contents',headers=a,json={}).status_code==403

def test_duplicate_identity_and_no_email_linking(client,signed):
    a=signed();p=client.get('/api/me',headers=a).json()
    uid=next(iter(signed.users));assert client.get('/api/me',headers=signed(uid)).json()['id']==p['id']
    b=signed();uid2=list(signed.users)[-1];signed.users[uid2]['email']=p['email']
    assert client.get('/api/me',headers=b).json()['id']!=p['id']

def test_unconfirmed_and_disabled(client,signed):
    h=signed();uid=next(iter(signed.users));signed.users[uid]['email_confirmed_at']=None
    assert client.get('/api/me',headers=h).status_code==403
    signed.users[uid]['email_confirmed_at']='2026-01-01';p=client.get('/api/me',headers=h).json()
    with client.db_factory() as db: db.get(Profile,p['id']).status='disabled';db.commit()
    assert client.get('/api/me',headers=h).status_code==403

def test_logout_revokes_session(client,signed):
    h=signed();assert client.get('/api/me',headers=h).status_code==200
    assert client.post('/api/auth/logout',headers=h).status_code==200
    assert client.get('/api/me',headers=h).status_code==401
    assert client.post('/api/auth/logout',headers=h).status_code==200

def test_provider_outage_and_rejection(client,signed,monkeypatch):
    h=signed()
    def fail(*args,**kwargs): raise httpx.ConnectError('offline')
    monkeypatch.setattr(auth.httpx,'get',fail)
    assert client.get('/api/me',headers=h).status_code==503
    monkeypatch.setattr(auth.httpx,'get',lambda *a,**kw:httpx.Response(401))
    assert client.get('/api/me',headers=h).status_code==401

def test_terms_version_and_public_config(client,signed,monkeypatch):
    h=signed();assert client.get('/api/auth/config').json()['configured']
    assert client.post('/api/me/terms',headers=h,json={'version':'wrong','accepted':True}).status_code==422
    assert client.post('/api/me/terms',headers=h,json={'version':'test-v1','accepted':True}).json()['terms_accepted_at']
    monkeypatch.setenv('LEGAL_READY','false')
    assert client.post('/api/me/terms',headers=h,json={'version':'test-v1','accepted':True}).status_code==503

def test_database_failure_is_sanitized(client,signed,monkeypatch):
    from backend.app import repository
    from sqlalchemy.exc import OperationalError
    def fail(*args,**kwargs): raise OperationalError('secret password',{},Exception('secret'))
    monkeypatch.setattr(repository,'list_contents',fail)
    response=client.get('/api/contents');assert response.status_code==503
    assert 'secret' not in response.text

def test_server_never_exposes_secret_key(client,monkeypatch):
    monkeypatch.setenv('SUPABASE_PUBLISHABLE_KEY','sb_secret_do-not-expose')
    response=client.get('/api/auth/config')
    assert response.status_code==503
    assert 'do-not-expose' not in response.text

def test_missing_configuration(client,signed,monkeypatch):
    monkeypatch.setenv('SUPABASE_URL','')
    assert client.get('/api/me',headers=signed()).status_code==503

def test_algorithm_confusion(client,signed):
    import jwt
    headers=signed();claims=jwt.decode(headers['Authorization'][7:],options={'verify_signature':False})
    token=jwt.encode(claims,'attacker-secret-that-is-long-enough',algorithm='HS256')
    assert client.get('/api/me',headers={'Authorization':'Bearer '+token}).status_code==401

def test_moderator_cannot_manage_catalog(client,signed):
    headers=signed();p=client.get('/api/me',headers=headers).json()
    with client.db_factory() as db: db.get(Profile,p['id']).role='moderator';db.commit()
    assert client.get('/api/moderation/status',headers=headers).status_code==200
    assert client.get('/api/contents?include_pending=true',headers=headers).status_code==403
