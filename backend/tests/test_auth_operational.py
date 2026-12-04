"""Serviços HTTP reais com PostgreSQL isolado; nenhum provedor/identidade mockado."""
import os,json,uuid,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
from datetime import timedelta
from pathlib import Path
import pytest
import sqlalchemy as sa
from sqlalchemy.orm import sessionmaker
from alembic import command
from alembic.config import Config
from fastapi.testclient import TestClient
from backend.app.main import app
from backend.app.auth_routes import factory_dependency,require_permission
from backend.app import auth_security as sec,auth_service as service
from backend.app.auth_validation import TERMS_VERSION
from backend.app.operational_models import RegisteredUser,Session,AuthLimit,RegistrationLimit
from backend.app.config import database_url
ROOT=Path(__file__).resolve().parents[2]
U=RegisteredUser.__table__;S=Session.__table__
PASSWORD='Uma frase segura apenas em banco de teste!'
ORIGIN='https://rota.test'
def payload(name='turista_test',**changes):
    d=dict(full_name='Pessoa de Teste',username=name,email=name+'@example.invalid',password=PASSWORD,confirm_password=PASSWORD,accept_terms=True,terms_version=TERMS_VERSION);d.update(changes);return d
@pytest.fixture(scope='module')
def store():
    if not os.getenv('TEST_DATABASE_URL'):pytest.skip('PostgreSQL real necessário.')
    url=database_url('TEST_DATABASE_URL');schema='auth4_'+uuid.uuid4().hex
    root=sa.create_engine(url,hide_parameters=True)
    with root.begin() as c:c.exec_driver_sql(f'CREATE SCHEMA "{schema}"')
    engine=sa.create_engine(url,connect_args={'options':'-csearch_path='+schema},hide_parameters=True,pool_size=16,max_overflow=16)
    old=os.environ.get('DATABASE_URL');os.environ['DATABASE_URL']=url.render_as_string(hide_password=False)
    try:
        with engine.connect() as c:
            cfg=Config(str(ROOT/'alembic.ini'));cfg.attributes['connection']=c;command.upgrade(cfg,'head');c.commit()
        yield engine,sessionmaker(engine)
    finally:
        if old is None:os.environ.pop('DATABASE_URL',None)
        else:os.environ['DATABASE_URL']=old
        engine.dispose()
        with root.begin() as c:c.exec_driver_sql(f'DROP SCHEMA "{schema}" CASCADE')
        root.dispose()
@pytest.fixture
def auth(store,monkeypatch):
    engine,factory=store
    for k,v in {'AUTH_ENABLED':'1','REGISTRATION_ENABLED':'1','PRIVACY_READY':'1','PRIVACY_CONTROLLER':'Equipe de teste isolado','PRIVACY_CONTACT':'qa@example.invalid','SITES_DEV_PREVIEW':'0'}.items():monkeypatch.setenv(k,v)
    app.dependency_overrides[factory_dependency]=lambda:factory
    with TestClient(app,base_url=ORIGIN,headers={'origin':ORIGIN}) as client:yield client,engine,factory
    app.dependency_overrides.clear()
    with engine.begin() as c:
        for t in (S,U,AuthLimit.__table__,RegistrationLimit.__table__):c.execute(t.delete())
def register(auth,**changes):return auth[0].post('/api/auth/register',json=payload(**changes))
def login(auth,identifier='turista_test',password=PASSWORD,**kwargs):return auth[0].post('/api/auth/login',json={'identifier':identifier,'password':password},**kwargs)
def cookie(response):return response.headers['set-cookie'].split(';')[0]
def request_cookie(client,path,value,**kwargs):return client.get(path,headers={'cookie':value},**kwargs)
def test_registration_persistence_hash_terms_and_no_session(auth,caplog):
    import logging
    caplog.set_level(logging.INFO)
    r=register(auth,full_name=' Nome  Normalizado ',username=' TURISTA_TEST ',email=' TURISTA_TEST@EXAMPLE.INVALID ')
    assert r.status_code==201
    assert set(r.json())=={'message','user','login_url'} and r.json()['user']['role']=='tourist'
    assert 'set-cookie' not in r.headers
    with auth[1].connect() as c:row=c.execute(sa.select(U)).mappings().one()
    assert row['full_name']=='Nome Normalizado' and row['username']=='turista_test'
    assert row['terms_version']==TERMS_VERSION and row['created_at']==row['terms_accepted_at']
    assert row['password_hash'].startswith('$argon2id$v=19$m=19456,t=2,p=1$')
    assert sec.verify_password(PASSWORD,row['password_hash'])
    assert not any(k in r.text for k in ['password','hash','email',PASSWORD])
    assert auth[0].get('/api/auth/session').json()=={'enabled':True,'user':None}
    assert PASSWORD not in caplog.text and row['password_hash'] not in caplog.text
@pytest.mark.parametrize('changes,field',[
 ({'full_name':''},'full_name'),({'username':'x'},'username'),({'email':'a@'},'email'),
 ({'password':'short'},'password'),({'password':'x'*129},'password'),
 ({'confirm_password':'different'},'confirm_password'),({'accept_terms':False},'accept_terms'),
 ({'accept_terms':1},'accept_terms'),({'terms_version':'old'},'accept_terms'),
 ({'role':'admin'},'general'),({'id':'client-chosen'},'general')])
def test_registration_validation_backend(auth,changes,field):
    r=register(auth,**changes);assert r.status_code==422;assert field in r.json()['errors']
    with auth[1].connect() as c:assert c.execute(sa.select(sa.func.count()).select_from(U)).scalar()==0
@pytest.mark.parametrize('changes,field',[({'username':'TURISTA_TEST'},'username'),({'email':' TURISTA_TEST@EXAMPLE.INVALID '},'email')])
def test_duplicate_identifiers(auth,changes,field):
    assert register(auth).status_code==201
    r=register(auth,**changes);assert r.status_code==409;assert field in r.json()['errors']
def test_login_by_username_and_email_cookie_and_hash(auth):
    assert register(auth).status_code==201
    for identifier in [' TURISTA_TEST ',' TURISTA_TEST@EXAMPLE.INVALID ']:
        r=login(auth,identifier);assert r.status_code==200
        assert r.json()=={'message':'Acesso confirmado.','redirect_url':'/'}
        raw=r.headers['set-cookie']
        for flag in ['__Host-rota_session=','HttpOnly','Secure','SameSite=lax','Max-Age=604800','Path=/']:assert flag in raw
        token=cookie(r).split('=')[1]
        with auth[1].connect() as c:
            saved=c.execute(sa.select(S).where(S.c.token_hash==sec.digest(token))).mappings().one()
            assert saved['token_hash']!=token and (saved['expires_at']-saved['created_at']).total_seconds()==604800
        current=auth[0].get('/api/auth/session').json()
        assert current['csrf_token']==sec.digest('rota-csrf:'+token) and isinstance(current['expires_at'],int)
        assert not any(k in r.text for k in ['token','hash','password','email'])
def test_wrong_password_and_unknown_have_same_response(auth):
    register(auth);a=login(auth,password='incorreta');b=login(auth,'nonexistent')
    assert a.status_code==b.status_code==401 and a.json()==b.json()=={'message':'Usuário ou senha inválidos.'}
    assert 'set-cookie' not in a.headers
@pytest.mark.parametrize('data',[{},[],{'identifier':'','password':PASSWORD},{'identifier':'turista_test','password':''},{'identifier':'x'*255,'password':PASSWORD},{'identifier':'turista_test','password':PASSWORD,'role':'admin'}])
def test_invalid_login_body(auth,data):assert auth[0].post('/api/auth/login',json=data).status_code==401

def test_me_is_only_current_user_and_permissions(auth):
    r=register(auth);id=r.json()['user']['id'];login(auth)
    me=auth[0].get('/api/me?user_id=not_the_owner');assert me.status_code==200 and me.json()['user']['id']==id
    assert set(me.json()['user'])=={'id','full_name','username','role'}
    assert auth[0].get('/api/me/permissions').json()=={'permissions':sec.permissions_for({'role':'tourist'})}
    assert auth[0].patch('/api/me',json={'role':'admin'}).status_code==405
    assert auth[0].get('/api/me/not_the_owner').status_code==410
@pytest.mark.parametrize('kind',['expired','revoked','invalid','missing','duplicate'])
def test_bad_sessions(auth,kind):
    register(auth);r=login(auth);raw=cookie(r);token=raw.split('=')[1]
    with auth[1].begin() as c:
        if kind=='expired':c.execute(S.update().values(created_at=sec.moment()-timedelta(days=9),expires_at=sec.moment()-timedelta(days=1)))
        if kind=='revoked':c.execute(S.update().values(revoked_at=sec.moment()))
    if kind=='invalid':raw=sec.COOKIE+'='+'f'*64
    if kind=='missing':raw=''
    if kind=='duplicate':raw=raw+'; '+raw
    assert request_cookie(auth[0],'/api/me',raw).status_code==401
    assert request_cookie(auth[0],'/api/auth/session',raw).json()['user'] is None
@pytest.mark.parametrize('mode',['missing','invalid','other-session','origin','cross-site'])
def test_logout_csrf_failures(auth,mode):
    register(auth);r=login(auth);raw=cookie(r);current=auth[0].get('/api/auth/session').json()
    headers={'cookie':raw,'x-csrf-token':current['csrf_token']}
    if mode=='missing':headers.pop('x-csrf-token')
    if mode=='invalid':headers['x-csrf-token']='0'*64
    if mode=='other-session':
        auth[0].cookies.clear();login(auth);headers['x-csrf-token']=auth[0].get('/api/auth/session').json()['csrf_token']
    if mode=='origin':headers['origin']='https://evil.test'
    if mode=='cross-site':headers['sec-fetch-site']='cross-site'
    assert auth[0].post('/api/auth/logout',headers=headers).status_code==403
    assert request_cookie(auth[0],'/api/me',raw).status_code==200

def test_logout_revokes_in_database(auth):
    register(auth);r=login(auth);raw=cookie(r);csrf=auth[0].get('/api/auth/session').json()['csrf_token']
    r=auth[0].post('/api/auth/logout',headers={'x-csrf-token':csrf})
    assert r.json()=={'message':'Sessão encerrada.'} and 'Max-Age=0' in r.headers['set-cookie']
    assert request_cookie(auth[0],'/api/me',raw).status_code==401
    with auth[1].connect() as c:assert c.execute(sa.select(S.c.revoked_at)).scalar() is not None

def test_login_replaces_presented_session_and_survives_new_client(auth):
    register(auth);first=login(auth);old=cookie(first);second=login(auth);new=cookie(second)
    assert old!=new and request_cookie(auth[0],'/api/me',old).status_code==401
    auth[1].dispose()
    with TestClient(app,base_url=ORIGIN) as fresh:assert request_cookie(fresh,'/api/me',new).status_code==200

def test_identity_rate_limit_persistent_and_header_cannot_bypass(auth):
    for i in range(10):assert login(auth,'unknown_rate',headers={'cf-connecting-ip':f'192.0.2.{i}'}).status_code==401
    auth[1].dispose();r=login(auth,'unknown_rate');assert r.status_code==429 and int(r.headers['retry-after'])>0
    with auth[1].connect() as c:assert '192.0.2.' not in str(c.execute(sa.select(AuthLimit.__table__)).all())

def test_registration_ip_limit_cannot_be_spoofed(auth):
    for i in range(5):assert register(auth,email='same@example.invalid',username='name_'+str(i)).status_code in (201,409)
    r=auth[0].post('/api/auth/register',json=payload('name_other'),headers={'cf-connecting-ip':'203.0.113.1'})
    assert r.status_code==429
@pytest.mark.parametrize('kind',['registration','login'])
def test_rate_limits_under_concurrency(auth,kind):
    def work(i):
        with TestClient(app,base_url=ORIGIN,headers={'origin':ORIGIN}) as c:
            return c.post('/api/auth/register',json=payload('concurrent_'+str(i))).status_code if kind=='registration' else c.post('/api/auth/login',json={'identifier':'concurrent_rate','password':PASSWORD}).status_code
    size=8 if kind=='registration' else 14
    with ThreadPoolExecutor(max_workers=size) as pool:statuses=list(pool.map(work,range(size)))
    assert statuses.count(201 if kind=='registration' else 401)==(5 if kind=='registration' else 10)
    assert statuses.count(429)==(3 if kind=='registration' else 4)

def test_concurrent_duplicate_registration_has_one_account(auth):
    def work(_):
        with TestClient(app,base_url=ORIGIN,headers={'origin':ORIGIN}) as c:return c.post('/api/auth/register',json=payload()).status_code
    with ThreadPoolExecutor(max_workers=2) as pool:assert sorted(pool.map(work,range(2)))==[201,409]
    with auth[1].connect() as c:assert c.execute(sa.select(sa.func.count()).select_from(U)).scalar()==1
@pytest.mark.parametrize('endpoint',['/api/auth/register','/api/auth/login'])
def test_database_failure_sanitized(auth,endpoint):
    table='rota_registered_users'
    with auth[1].begin() as c:c.exec_driver_sql(f'ALTER TABLE {table} RENAME TO unavailable_users')
    try:
        r=auth[0].post(endpoint,json=payload() if endpoint.endswith('register') else {'identifier':'turista_test','password':PASSWORD})
        assert r.status_code==503 and 'set-cookie' not in r.headers
        assert not any(s in r.text for s in ['SQL','password','hash','unavailable_users','Traceback',PASSWORD])
    finally:
        with auth[1].begin() as c:c.exec_driver_sql(f'ALTER TABLE unavailable_users RENAME TO {table}')

def test_login_insert_failure_rolls_back_revocation(auth):
    register(auth);raw=cookie(login(auth))
    with auth[1].begin() as c:c.exec_driver_sql('ALTER TABLE rota_sessions ADD CONSTRAINT fail_new_session CHECK (revoked_at IS NOT NULL) NOT VALID')
    try:
        r=login(auth);assert r.status_code==503 and 'set-cookie' not in r.headers
        assert request_cookie(auth[0],'/api/me',raw).status_code==200
    finally:
        with auth[1].begin() as c:c.exec_driver_sql('ALTER TABLE rota_sessions DROP CONSTRAINT fail_new_session')
@pytest.mark.parametrize('key',['AUTH_ENABLED','REGISTRATION_ENABLED','PRIVACY_READY','PRIVACY_CONTROLLER','PRIVACY_CONTACT'])
def test_flags_fail_closed_and_are_independent(auth,monkeypatch,key):
    monkeypatch.setenv(key,'' if key.startswith('PRIVACY_') and key!='PRIVACY_READY' else '0')
    c=auth[0];reg=c.post('/api/auth/register',json=payload());logged=login(auth)
    assert reg.status_code==(201 if key=='AUTH_ENABLED' else 503)
    assert logged.status_code==(401 if key=='REGISTRATION_ENABLED' else 503)
    if key!='REGISTRATION_ENABLED':assert c.get('/api/auth/session').json()=={'enabled':False,'user':None}
@pytest.mark.parametrize('path,method',[('/api/auth/register','POST'),('/api/auth/login','POST'),('/api/auth/logout','POST'),('/api/me','GET'),('/api/auth/session','GET'),('/api/me/permissions','GET')])
def test_origins_cross_site_and_https(auth,path,method):
    r=auth[0].request(method,path,json=payload(),headers={'sec-fetch-site':'cross-site'});assert r.status_code==403
    with TestClient(app,base_url='http://rota.test',headers={'origin':'http://rota.test'}) as insecure:assert insecure.request(method,path,json=payload()).status_code==403
@pytest.mark.parametrize('role',['tourist','moderator','admin','merchant','administrator','unknown',None])
@pytest.mark.parametrize('commercial',[None,'pending','approved'])
def test_permission_matrix_no_admin_promotion(role,commercial):
    p=sec.permissions_for({'role':role,'merchant_request_status':commercial})
    assert p['roles_manage']==(role=='admin')
    assert p['establishments_review']==(role in ('moderator','admin'))
    assert p['commercial_access']==(role in sec.ROLES and commercial=='approved')
    if role not in sec.ROLES:assert not any(p.values())
    assert not sec.has_permission({'role':role},'unrecognized_permission')
def test_production_startup_does_not_import_legacy_auth():
    code="import sys; from backend.app.main import app; assert not any(x in sys.modules for x in ('backend.app.auth','backend.app.local_auth','backend.app.accounts'))"
    subprocess.run([sys.executable,'-c',code],cwd=ROOT,check=True)
@pytest.mark.parametrize('path,status',[('/api/auth/register',415),('/api/auth/login',401)])
def test_non_json_rejected(auth,path,status):assert auth[0].post(path,content='not json',headers={'content-type':'text/plain'}).status_code==status
@pytest.mark.parametrize('path,size,status',[('/api/auth/register',9000,413),('/api/auth/login',5000,401)])
def test_stream_limit_without_content_length(auth,path,size,status):
    def chunks():
        for _ in range(10):yield b'x'*(size//10)
    assert auth[0].post(path,content=chunks(),headers={'content-type':'application/json'}).status_code==status
@pytest.mark.parametrize('path,status',[('/api/auth/register',422),('/api/auth/login',401)])
def test_malformed_json(auth,path,status):assert auth[0].post(path,content='{',headers={'content-type':'application/json'}).status_code==status

def test_register_config_and_methods(auth):
    c=auth[0];assert c.get('/api/auth/register').json()=={'enabled':True,'terms_version':TERMS_VERSION}
    for path in ['/api/auth/login','/api/auth/logout']:assert c.get(path).status_code==405
    assert c.patch('/api/auth/register',json={}).json()=={'message':'Método não permitido.'}
    assert c.get('/api/auth/register').headers['cache-control'].startswith('no-store')

def test_guard_enforces_csrf_permissions_and_no_browser_roles(auth):
    from starlette.requests import Request
    register(auth);raw=cookie(login(auth));token=raw.split('=')[1]
    def request(method='GET',csrf=None):
        headers=[(b'host',b'rota.test'),(b'cookie',raw.encode()),(b'origin',ORIGIN.encode())]
        if csrf:headers.append((b'x-csrf-token',csrf.encode()))
        return Request({'type':'http','method':method,'scheme':'https','path':'/guard-internal-test','query_string':b'','server':('rota.test',443),'headers':headers})
    assert require_permission(request(),auth[2],'profile_read')['user']['role']=='tourist'
    for permission in ['roles_manage','establishments_review','commercial_access','unknown']:
        with pytest.raises(service.AuthFailure) as e:require_permission(request(),auth[2],permission)
        assert e.value.status==403
    with pytest.raises(service.AuthFailure):require_permission(request('POST'),auth[2],'profile_update',write=True)
    assert require_permission(request('POST',sec.csrf_for(token)),auth[2],'profile_update',write=True)

def test_unknown_database_role_cannot_authenticate_or_use_session(auth):
    register(auth);raw=cookie(login(auth))
    with auth[1].begin() as c:
        c.exec_driver_sql('ALTER TABLE rota_registered_users DROP CONSTRAINT valid_role');c.execute(U.update().values(role='unknown'))
    try:
        assert login(auth).status_code==401
        assert request_cookie(auth[0],'/api/me',raw).status_code==403
        assert request_cookie(auth[0],'/api/me/permissions',raw).status_code==403
    finally:
        with auth[1].begin() as c:
            c.execute(U.update().values(role='tourist'));c.exec_driver_sql("ALTER TABLE rota_registered_users ADD CONSTRAINT valid_role CHECK (role IN ('tourist','moderator','admin'))")

def test_concurrent_logout_stays_revoked(auth):
    register(auth);raw=cookie(login(auth));csrf=auth[0].get('/api/auth/session').json()['csrf_token']
    def work(_):
        with TestClient(app,base_url=ORIGIN,headers={'origin':ORIGIN}) as c:return c.post('/api/auth/logout',headers={'cookie':raw,'x-csrf-token':csrf}).status_code
    with ThreadPoolExecutor(max_workers=2) as pool:statuses=list(pool.map(work,range(2)))
    assert all(code in (200,401) for code in statuses) and 200 in statuses
    assert request_cookie(auth[0],'/api/me',raw).status_code==401

def test_development_flags_only_work_on_actual_loopback(auth,monkeypatch):
    for key,value in {'AUTH_ENABLED':'development','REGISTRATION_ENABLED':'development','SITES_DEV_PREVIEW':'1','PRIVACY_READY':'0'}.items():monkeypatch.setenv(key,value)
    assert auth[0].get('/api/auth/session').json()['enabled'] is False
    with TestClient(app,base_url='http://127.0.0.1',client=('203.0.113.1',5000)) as remote:assert remote.get('/api/auth/session').json()['enabled'] is False
    with TestClient(app,base_url='http://127.0.0.1',client=('127.0.0.1',5000),headers={'origin':'http://127.0.0.1'}) as local:
        assert local.get('/api/auth/session').json()=={'enabled':True,'user':None}
        assert local.post('/api/auth/register',json=payload()).status_code==201

def test_openapi_lists_only_supported_auth_methods():
    with TestClient(app) as c:paths=c.get('/openapi.json').json()['paths']
    assert set(paths['/api/auth/register'])=={'get','post'}
    assert set(paths['/api/auth/session'])=={'get'}
    assert set(paths['/api/auth/login'])=={'post'}
@pytest.mark.parametrize('actual',[None,'é'*64,'0'*63,'0'*65,'G'*64,123])
def test_invalid_csrf_never_raises(actual):assert not sec.same_csrf(actual,'f'*64)

def test_enabled_session_without_database_configuration_fails_closed(monkeypatch):
    for key,value in {'AUTH_ENABLED':'1','PRIVACY_READY':'1','PRIVACY_CONTROLLER':'Equipe de teste','PRIVACY_CONTACT':'qa@example.invalid'}.items():monkeypatch.setenv(key,value)
    monkeypatch.delenv('DATABASE_URL',raising=False)
    from backend.app import database
    database.engine.cache_clear()
    with TestClient(app,base_url=ORIGIN) as client:
        r=client.get('/api/auth/session');assert r.status_code==503 and r.json()=={'message':'Serviço temporariamente indisponível. Tente novamente.'}
    database.engine.cache_clear()

def test_registration_insert_failure_is_atomic(auth):
    with auth[1].begin() as c:c.exec_driver_sql("ALTER TABLE rota_registered_users ADD CONSTRAINT fail_registration CHECK (username <> 'turista_test') NOT VALID")
    try:
        r=register(auth);assert r.status_code==503
        with auth[1].connect() as c:
            assert c.execute(sa.select(sa.func.count()).select_from(U)).scalar()==0
            assert c.execute(sa.select(sa.func.count()).select_from(RegistrationLimit.__table__)).scalar()==2
    finally:
        with auth[1].begin() as c:c.exec_driver_sql('ALTER TABLE rota_registered_users DROP CONSTRAINT fail_registration')

def test_session_survives_new_python_process(auth):
    register(auth);raw=cookie(login(auth))
    with auth[1].connect() as c:schema=c.execute(sa.text('SELECT current_schema()')).scalar()
    env=os.environ.copy();env['DATABASE_URL']=auth[1].url.render_as_string(hide_password=False);env['PGOPTIONS']='-csearch_path='+schema
    code="""import json,sys
from fastapi.testclient import TestClient
from backend.app.main import app
cookie=json.load(sys.stdin)['cookie']
with TestClient(app,base_url='https://rota.test') as client:
 r=client.get('/api/me',headers={'cookie':cookie})
 print(json.dumps({'status':r.status_code,'role':r.json().get('user',{}).get('role')}))
"""
    result=subprocess.run([sys.executable,'-c',code],cwd=ROOT,env=env,input=json.dumps({'cookie':raw}),text=True,capture_output=True,check=True)
    assert json.loads(result.stdout)=={'status':200,'role':'tourist'}
