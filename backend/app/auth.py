"""Identidade do Supabase; permissões vêm exclusivamente do banco local."""
from functools import lru_cache
from uuid import UUID
import httpx
import jwt
from fastapi import Depends, HTTPException, Request
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from .config import auth_url, value, public_key, provider
from .database import get_db
from .models import Profile, RevokedSession
bearer=HTTPBearer(auto_error=False)
@lru_cache
def jwks(url): return jwt.PyJWKClient(url,cache_jwk_set=True,lifespan=300,timeout=5)
def verify_token(token):
    url=auth_url();key=public_key()
    if not url or not key: raise HTTPException(503,'Autenticação não configurada.')
    try:
        signing=jwks(url+'/auth/v1/.well-known/jwks.json').get_signing_key_from_jwt(token)
        claims=jwt.decode(token,signing.key,algorithms=['RS256','ES256'],issuer=url+'/auth/v1',audience=value('SUPABASE_AUDIENCE','authenticated'),options={'require':['exp','iat','sub','iss','aud']})
        UUID(claims['sub'])
        UUID(claims['session_id'])
    except jwt.PyJWKClientConnectionError:
        raise HTTPException(503,'Serviço de identidade indisponível.')
    except (jwt.PyJWTError,ValueError,TypeError,KeyError):
        raise HTTPException(401,'Token inválido ou expirado.',headers={'WWW-Authenticate':'Bearer'})
    # Verifica revogação/estado no provedor além da assinatura local.
    try:
        response=httpx.get(url+'/auth/v1/user',headers={'apikey':key,'Authorization':'Bearer '+token},timeout=8)
        if response.status_code in (401,403): raise HTTPException(401,'Sessão encerrada ou inválida.')
        if response.status_code!=200: raise HTTPException(503,'Serviço de identidade indisponível.')
        user=response.json()
        if not isinstance(user,dict): raise HTTPException(503,'Resposta inválida do serviço de identidade.')
        if user.get('id')!=claims['sub'] or user.get('is_anonymous'): raise HTTPException(401,'Identidade inválida.')
        if not user.get('email_confirmed_at'): raise HTTPException(403,'Confirme seu e-mail antes de continuar.')
        if not user.get('email'): raise HTTPException(403,'E-mail necessário.')
        user['_session_id']=claims['session_id']
        return user
    except (httpx.HTTPError,ValueError): raise HTTPException(503,'Não foi possível verificar a sessão.')
def identity(request:Request, credentials: HTTPAuthorizationCredentials | None=Depends(bearer)):
    if provider()=='local':
        from .local_auth import authenticate
        return authenticate(request)
    if credentials is None: raise HTTPException(401,'Entre na sua conta.',headers={'WWW-Authenticate':'Bearer'})
    return verify_token(credentials.credentials)
def current_profile(user=Depends(identity),db=Depends(get_db)):
    if not user.get('_local') and db.get(RevokedSession,user['_session_id']): raise HTTPException(401,'Sessão encerrada.')
    profile=db.scalar(select(Profile).where(Profile.provider_user_id==user['id']))
    if profile is None:
        metadata=user.get('user_metadata') or {}
        name=metadata.get('full_name') or metadata.get('name') or 'Usuário'
        profile=Profile(provider_user_id=user['id'],name=str(name)[:100],email=user['email'],role='tourist')
        db.add(profile)
        try: db.commit()
        except IntegrityError:
            db.rollback();profile=db.scalar(select(Profile).where(Profile.provider_user_id==user['id']))
    if profile.status!='active': raise HTTPException(403,'Conta desativada.')
    if profile.email!=user['email']: profile.email=user['email'];db.commit()
    return profile
import json
from pathlib import Path
PERMISSIONS=json.loads((Path(__file__).resolve().parents[2]/'contracts/permissions.json').read_text())
def require_permission(permission):
    def dependency(profile=Depends(current_profile)):
        if permission not in PERMISSIONS[profile.role]: raise HTTPException(403,'Você não tem permissão para esta ação.')
        return profile
    return dependency
