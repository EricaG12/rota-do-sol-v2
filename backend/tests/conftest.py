"""SQLite para unidade; TEST_DATABASE_URL habilita PostgreSQL real isolado."""
import os
import uuid
import pytest
from sqlalchemy import create_engine,text
from sqlalchemy.orm import sessionmaker
from fastapi.testclient import TestClient
from backend.app.main import app
from backend.app.database import get_db
from backend.app import database,repository,auth
from backend.app.models import Base,Content
import json

@pytest.fixture
def client(tmp_path,monkeypatch):
    url=os.getenv('TEST_DATABASE_URL')
    if url:
        from backend.app.config import database_url
        url=database_url('TEST_DATABASE_URL')
        schema='test_'+uuid.uuid4().hex
        admin=create_engine(url)
        with admin.begin() as conn: conn.execute(text(f'CREATE SCHEMA "{schema}"'))
        engine=create_engine(url,connect_args={'options':f'-csearch_path={schema}'})
    else:
        engine=create_engine('sqlite:///'+str(tmp_path/'test.db'),connect_args={'check_same_thread':False})
    Base.metadata.create_all(engine)
    factory=sessionmaker(engine,expire_on_commit=False)
    with factory() as db:
        for row in json.loads((database.ROOT/'backend/seed.json').read_text()): db.add(Content(**row))
        db.commit()
        if url:
            db.execute(text("SELECT setval(pg_get_serial_sequence('contents','id'), (SELECT MAX(id) FROM contents))"));db.commit()
    def sessions():
        with factory() as db: yield db
    app.dependency_overrides[get_db]=sessions
    monkeypatch.setattr(repository,'session',factory)
    monkeypatch.setattr(database,'session',factory)
    from backend.app import local_auth
    monkeypatch.setattr(local_auth,'session',factory)
    monkeypatch.setenv('AUTH_PROVIDER','supabase')
    monkeypatch.setenv('SUPABASE_URL','https://example.supabase.co')
    monkeypatch.setenv('SUPABASE_PUBLISHABLE_KEY','public-test-key')
    monkeypatch.setenv('TERMS_VERSION','test-v1')
    monkeypatch.setenv('LEGAL_READY','true')
    with TestClient(app) as c:
        c.db_factory=factory
        yield c
    app.dependency_overrides.clear();engine.dispose()
    if url:
        with admin.begin() as conn: conn.execute(text(f'DROP SCHEMA "{schema}" CASCADE'))
        admin.dispose()

@pytest.fixture
def signed(monkeypatch):
    """Assinatura RSA real; apenas rede/JWKS externos substituídos por fixtures."""
    from cryptography.hazmat.primitives.asymmetric import rsa
    import jwt,time
    private=rsa.generate_private_key(public_exponent=65537,key_size=2048)
    class Keys:
        def get_signing_key_from_jwt(self,token):
            return type('Key',(),{'key':private.public_key()})()
    monkeypatch.setattr(auth,'jwks',lambda url:Keys())
    users={}
    def get(url,headers,timeout):
        token=headers['Authorization'].split(' ')[1]
        claims=jwt.decode(token,options={'verify_signature':False})
        user=users.get(claims['sub'])
        import httpx
        return httpx.Response(200,json=user)
    monkeypatch.setattr(auth.httpx,'get',get)
    def token(uid=None,**changes):
        uid=uid or str(uuid.uuid4());now=int(time.time())
        users.setdefault(uid,{'id':uid,'email':uid+'@example.org','email_confirmed_at':'2026-01-01','user_metadata':{'full_name':'Teste','role':'administrator'}})
        claims={'sub':uid,'session_id':str(uuid.uuid4()),'iat':now,'exp':now+300,'iss':'https://example.supabase.co/auth/v1','aud':'authenticated',**changes}
        return {'Authorization':'Bearer '+jwt.encode(claims,private,algorithm='RS256',headers={'kid':'test'})}
    token.users=users
    return token


def pytest_addoption(parser):
    parser.addoption('--run-historical',action='store_true',default=False)

def pytest_collection_modifyitems(config,items):
    for item in items:
        if item.path.name in {'test_auth.py','test_api.py','test_local_auth.py','test_sites_presentation.py'}:
            item.add_marker(pytest.mark.historical)
            if not config.getoption('--run-historical'):
                item.add_marker(pytest.mark.skip(reason='Contrato histórico anterior ao reset, preservado sem reativar APIs.'))
