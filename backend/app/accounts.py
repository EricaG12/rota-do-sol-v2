"""Contratos restritos do próprio perfil; nunca aceita papel pelo navegador."""
from datetime import datetime, timezone
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, ConfigDict, Field, field_validator
from sqlalchemy import text
from .auth import current_profile, identity, PERMISSIONS, require_permission
from .config import value, auth_url, public_key, provider
from .database import get_db
router=APIRouter()
class ProfilePatch(BaseModel):
    model_config=ConfigDict(extra='forbid')
    name: str | None=Field(default=None,min_length=2,max_length=100)
    phone: str | None=Field(default=None,max_length=30,pattern=r'^[+0-9 ()-]*$')
    @field_validator('name',mode='before')
    @classmethod
    def clean_name(cls,v):
        if v is None: raise ValueError('Nome não pode ser nulo.')
        return v.strip()
class Acceptance(BaseModel):
    model_config=ConfigDict(extra='forbid')
    version: str
    accepted: bool

def public_profile(p):
    return {k:getattr(p,k) for k in ('id','name','email','phone','role','status','terms_version','terms_accepted_at','created_at','updated_at')}
@router.get('/api/auth/config')
def config():
    local=provider()=='local'
    return {'provider':provider(),'app_url':value('APP_URL','http://127.0.0.1:8000').rstrip('/'),'url':'' if local else auth_url(),'publishable_key':'' if local else public_key(),'terms_version':value('TERMS_VERSION','draft'),'legal_ready':value('LEGAL_READY')=='true','configured':local or bool(auth_url() and public_key()),'email_verification':'pending' if local else 'provider','google_available':not local}
@router.get('/api/me')
def me(p=Depends(current_profile)):
    return {**public_profile(p),'auth_provider':provider(),'email_verification':'pending' if provider()=='local' else 'confirmed'}
@router.patch('/api/me')
def update(data:ProfilePatch,p=Depends(current_profile),db=Depends(get_db)):
    for k,v in data.model_dump(exclude_unset=True).items(): setattr(p,k,v)
    db.commit();db.refresh(p);return public_profile(p)
@router.post('/api/me/terms')
def accept(data:Acceptance,p=Depends(current_profile),db=Depends(get_db)):
    if value('LEGAL_READY')!='true': raise HTTPException(503,'Textos legais aguardam aprovação.')
    if not data.accepted or data.version!=value('TERMS_VERSION','draft'): raise HTTPException(422,'Confirme a versão atual dos termos.')
    p.terms_version=data.version;p.terms_accepted_at=datetime.now(timezone.utc);db.commit();return public_profile(p)
@router.get('/api/me/permissions')
def permissions(p=Depends(current_profile)): return {'role':p.role,'permissions':PERMISSIONS[p.role]}
@router.get('/api/moderation/status')
def moderation(p=Depends(require_permission('moderation:read'))): return {'authorized':True}
@router.get('/api/health/ready')
def ready(db=Depends(get_db)):
    db.execute(text('SELECT 1'));db.execute(text('SELECT id FROM profiles LIMIT 1'));return {'database':'ok'}

@router.post('/api/auth/logout')
def logout(user=Depends(identity),db=Depends(get_db)):
    from .models import RevokedSession
    from sqlalchemy.exc import IntegrityError
    if provider()=='local': raise HTTPException(409,'Use /api/auth/local/logout para encerrar a sessão local.')
    if not db.get(RevokedSession,user['_session_id']):
        db.add(RevokedSession(session_id=user['_session_id']))
        try: db.commit()
        except IntegrityError: db.rollback()
    return {'signed_out':True}
