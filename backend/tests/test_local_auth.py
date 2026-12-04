"""Fluxos reais via HTTP/TestClient e SQLite, sem identidade/provedor simulados."""
from datetime import datetime,timedelta,timezone
import pytest
from sqlalchemy import select
from backend.app.models import LocalAccount,LocalSession,Profile
from backend.app.local_auth import COOKIE,digest

@pytest.fixture
def local(client,monkeypatch):
    monkeypatch.setenv('AUTH_PROVIDER','local')
    monkeypatch.setenv('APP_URL','http://127.0.0.1:8000')
    return client

def registration(email='renan@example.org',**extra):
    return dict(name='Renan Souza',email=email,password='LocalSecure!123',password_confirmation='LocalSecure!123',development_ack=True,**extra)

def register(local,email='renan@example.org'):
    response=local.post('/api/auth/local/register',json=registration(email))
    assert response.status_code==201,response.text
    return response

def test_local_full_flow_and_hashes(local):
    config=local.get('/api/auth/config').json()
    assert config['provider']=='local' and config['configured'] and config['publishable_key']==''
    response=register(local)
    cookie=response.headers['set-cookie'];assert 'HttpOnly' in cookie and 'SameSite=strict' in cookie
    first_cookie=local.cookies.get(COOKIE)
    profile=local.get('/api/me').json()
    assert profile['role']=='tourist' and profile['email_verification']=='pending'
    with local.db_factory() as db:
        account=db.scalar(select(LocalAccount));saved=db.scalar(select(LocalSession))
        assert account.password_hash.startswith('scrypt$32768$8$3$')
        assert 'LocalSecure!123' not in account.password_hash
        assert saved.token_hash==digest(first_cookie) and saved.token_hash!=first_cookie
    assert local.patch('/api/me',json={'name':'Nome atualizado','phone':'+55 22 99999-9999'}).status_code==200
    # Nova requisição lê estado persistido, sem identidade de teste injetada.
    assert local.get('/api/me').json()['name']=='Nome atualizado'
    assert local.post('/api/auth/local/logout').status_code==200
    assert local.get('/api/me').status_code==401
    assert local.get('/api/me',headers={'Cookie':COOKIE+'='+first_cookie}).status_code==401
    response=local.post('/api/auth/local/login',json={'email':'RENAN@example.org','password':'LocalSecure!123'})
    assert response.status_code==200
    assert local.cookies.get(COOKIE)!=first_cookie
    assert local.get('/api/me').json()['id']==profile['id']

def test_local_wrong_and_missing_session(local):
    assert local.get('/api/me').status_code==401
    assert local.post('/api/auth/local/login',json={'email':'missing@example.org','password':'wrong'}).status_code==401
    register(local)
    local.post('/api/auth/local/logout')
    assert local.post('/api/auth/local/login',json={'email':'renan@example.org','password':'wrong'}).status_code==401
    assert local.get('/api/me').status_code==401

@pytest.mark.parametrize('changes',[{'password':'weak','password_confirmation':'weak'},{'password_confirmation':'other'},{'role':'administrator'},{'email':'invalid'},{'name':' '},{'development_ack':False}])
def test_registration_validation(local,changes):
    data=registration();data.update(changes)
    assert local.post('/api/auth/local/register',json=data).status_code==422
    with local.db_factory() as db: assert db.scalar(select(LocalAccount)) is None

def test_duplicate_and_persistence(local):
    register(local)
    response=local.post('/api/auth/local/register',json=registration('RENAN@example.org'))
    assert response.status_code==400
    with local.db_factory() as db:
        assert len(list(db.scalars(select(LocalAccount))))==1
        assert len(list(db.scalars(select(Profile))))==1

def test_local_permissions_and_isolation(local):
    register(local);first=local.get('/api/me').json()
    assert local.get('/api/contents?include_pending=true').status_code==403
    assert local.patch('/api/me',json={'role':'administrator'}).status_code==422
    local.post('/api/auth/local/logout');register(local,'other@example.org');second=local.get('/api/me').json()
    assert second['id']!=first['id']
    assert local.patch('/api/me/'+first['id'],json={'name':'Invader'}).status_code in (404,405)
    with local.db_factory() as db: assert db.get(Profile,first['id']).name=='Renan Souza'

def test_local_admin_uses_existing_catalog(local):
    register(local);profile=local.get('/api/me').json()
    with local.db_factory() as db: db.get(Profile,profile['id']).role='administrator';db.commit()
    assert local.get('/api/contents?include_pending=true').status_code==200
    data={'name':'Local','category':'Praias','district':'Itaúna','description':'Cadastro local','address':'Saquarema','status':'published'}
    response=local.post('/api/contents',json=data);assert response.status_code==201
    assert local.get('/api/contents/'+str(response.json()['id'])).json()['name']=='Local'

def test_local_expired_disabled_and_csrf(local):
    register(local)
    response=local.patch('/api/me',headers={'Origin':'https://attacker.invalid'},json={'name':'Ataque'})
    assert response.status_code==403
    with local.db_factory() as db:
        saved=db.scalar(select(LocalSession));saved.expires_at=datetime.now(timezone.utc)-timedelta(seconds=1);db.commit()
    assert local.get('/api/me').status_code==401
    assert local.post('/api/auth/local/login',json={'email':'renan@example.org','password':'LocalSecure!123'}).status_code==200
    profile=local.get('/api/me').json()
    with local.db_factory() as db: db.get(Profile,profile['id']).status='disabled';db.commit()
    assert local.get('/api/me').status_code==403

def test_local_rate_limit(local):
    for _ in range(10):
        assert local.post('/api/auth/local/login',json={'email':'missing@example.org','password':'wrong'}).status_code==401
    assert local.post('/api/auth/local/login',json={'email':'missing@example.org','password':'wrong'}).status_code==429

def test_local_mode_does_not_call_external_services(local,monkeypatch):
    from backend.app import auth
    def blocked(*args,**kwargs): raise AssertionError('Nenhuma conexão externa permitida')
    monkeypatch.setattr(auth.httpx,'get',blocked)
    register(local);assert local.get('/api/me').status_code==200
    assert local.post('/api/auth/local/logout').status_code==200

def test_local_routes_disabled_for_future_provider(client):
    assert client.post('/api/auth/local/login',json={'email':'user@example.org','password':'test'}).status_code==404
