"""Base Fase 2 restaurada após limpeza do workspace, sem routers privados."""
import socket
import pytest
from fastapi.testclient import TestClient
from backend.app.main import app
from backend.app import database
from backend.app.config import database_url

@pytest.fixture(autouse=True)
def isolated_configuration(monkeypatch):
    monkeypatch.delenv('DATABASE_URL',raising=False)
    database.engine.cache_clear()
    yield
    database.engine.cache_clear()

def test_startup_health_and_docs_without_database():
    with TestClient(app) as client:
        assert client.get('/api/health').json()['status']=='ok'
        assert client.get('/docs').status_code==200
        assert '/api/health/ready' in client.get('/openapi.json').json()['paths']

def test_readiness_missing_configuration_has_no_secrets():
    with TestClient(app) as client:
        response=client.get('/api/health/ready')
        assert response.status_code==503
        assert response.json()=={'detail':'Serviço não configurado.'}
        assert response.headers['cache-control']=='no-store'

@pytest.mark.parametrize('url',['','sqlite:///test.db','postgresql+psycopg://user:SecretProbe@external.example/rota','postgresql+psycopg://user:SecretProbe@127.0.0.1/rota?host=external.example','postgresql+psycopg://user:SecretProbe@127.0.0.1/','not a url'])
def test_rejects_unsafe_url(monkeypatch,url):
    monkeypatch.setenv('DATABASE_URL',url)
    with pytest.raises(RuntimeError) as error:database_url()
    assert 'SecretProbe' not in str(error.value)

@pytest.mark.parametrize('host',['localhost','127.0.0.1','[::1]'])
def test_engine_configuration(monkeypatch,host):
    monkeypatch.setenv('DATABASE_URL',f'postgresql+psycopg://user@{host}/rota_dev')
    e=database.engine();assert e.dialect.name=='postgresql';assert e.hide_parameters;e.dispose()

def test_real_unavailable_database(monkeypatch):
    with socket.socket() as reserved:
        reserved.bind(('127.0.0.1',0));port=reserved.getsockname()[1]
        monkeypatch.setenv('DATABASE_URL',f'postgresql+psycopg://private_user:SecretProbe@127.0.0.1:{port}/rota_dev')
        with TestClient(app) as client:response=client.get('/api/health/ready')
        assert response.status_code==503
        assert response.json()=={'detail':'Banco de dados indisponível. Tente novamente.'}
        for value in ['SecretProbe','private_user',str(port),'Traceback']:assert value not in response.text

def test_database_separation(monkeypatch):
    monkeypatch.setenv('DATABASE_URL','postgresql+psycopg://user@localhost/rota_dev')
    for name in ['rota_dev','rota']:
        monkeypatch.setenv('TEST_DATABASE_URL','postgresql+psycopg://user@localhost/'+name)
        with pytest.raises(RuntimeError):database_url('TEST_DATABASE_URL')
    monkeypatch.setenv('TEST_DATABASE_URL','postgresql+psycopg://user@localhost/rota_test')
    assert database_url('TEST_DATABASE_URL').database=='rota_test'

@pytest.mark.postgresql
def test_real_postgresql_readiness(monkeypatch):
    import os
    if not os.getenv('TEST_DATABASE_URL'):pytest.skip('PostgreSQL local não configurado.')
    target=database_url('TEST_DATABASE_URL')
    monkeypatch.setenv('DATABASE_URL',target.render_as_string(hide_password=False))
    with TestClient(app) as client:response=client.get('/api/health/ready')
    assert response.status_code==200
    assert response.json()=={'database':'ok'}

@pytest.mark.parametrize('method,path',[('get','/api/me'),('get','/api/auth/config'),('post','/api/auth/local/login'),('post','/api/auth/register'),('post','/api/auth/login'),('get','/api/moderation/establishments'),('patch','/api/admin/users/x/role'),('post','/api/contents'),('get','/api/contents?include_pending=true')])
def test_legacy_private_operations_stay_blocked(method,path):
    with TestClient(app) as client:
        expected=503 if path in ('/api/me','/api/auth/register','/api/auth/login') else 410
        assert getattr(client,method)(path).status_code==expected
