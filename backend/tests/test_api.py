"""Contratos anteriores mantidos, agora com autenticação e SQLAlchemy."""
from sqlalchemy import select
from backend.app.models import Profile

def payload(): return dict(name='Teste',category='Praias',district='Itaúna',description='Conteúdo de teste',address='Saquarema',status='pending')
def admin(client,signed):
    headers=signed();p=client.get('/api/me',headers=headers).json()
    with client.db_factory() as db:
        db.get(Profile,p['id']).role='administrator';db.commit()
    return headers

def test_public_catalog_and_frontend(client):
    assert len(client.get('/api/contents').json())==6
    assert len(client.get('/api/contents?category=Praias').json())==2
    assert client.get('/').status_code==200
    assert client.get('/api/health').json()['status']=='ok'
    assert client.get('/api/health/ready').status_code==200

def test_management_is_protected(client):
    assert client.post('/api/contents',json=payload()).status_code==401
    assert client.get('/api/contents?include_pending=true').status_code==401
    assert client.post('/api/contents',json=payload(),headers={'X-Admin-Key':'old-key'}).status_code==401

def test_create_publish_update_delete(client,signed):
    headers=admin(client,signed)
    response=client.post('/api/contents',json=payload(),headers=headers)
    assert response.status_code==201
    cid=response.json()['id'];assert cid>6
    assert client.get(f'/api/contents/{cid}').status_code==404
    data=payload();data['status']='published'
    assert client.put(f'/api/contents/{cid}',json=data,headers=headers).status_code==200
    assert client.get(f'/api/contents/{cid}').json()['name']=='Teste'
    assert client.delete(f'/api/contents/{cid}',headers=headers).status_code==204
    assert client.get(f'/api/contents/{cid}').status_code==404

def test_invalid_data_and_missing_content(client,signed):
    headers=admin(client,signed);data=payload();data['name']=' '
    assert client.post('/api/contents',json=data,headers=headers).status_code==422
    assert client.put('/api/contents/999',json=payload(),headers=headers).status_code==404
