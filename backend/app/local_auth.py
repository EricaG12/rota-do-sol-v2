"""Autenticação local real: scrypt, sessão opaca, cookie HttpOnly e limite de tentativas.
Não confirma propriedade de e-mail nem simula Google/SMTP.
"""
import hashlib
import hmac
import secrets
from datetime import datetime,timedelta,timezone
from uuid import uuid4
from fastapi import APIRouter,Request,Response,Depends,HTTPException
from pydantic import BaseModel,ConfigDict,Field,field_validator
from sqlalchemy import select,delete
from sqlalchemy.exc import IntegrityError
from .config import provider,value
from .database import get_db,session
from .models import LocalAccount,LocalSession,LoginThrottle,Profile
router=APIRouter(prefix='/api/auth/local')
COOKIE='rota_local_session'
def now(): return datetime.now(timezone.utc)
def aware(value): return value.replace(tzinfo=timezone.utc) if value.tzinfo is None else value
def digest(value): return hashlib.sha256(value.encode()).hexdigest()
def require_local():
    if provider()!='local': raise HTTPException(404,'Provedor local desativado.')
def check_origin(request):
    origin=request.headers.get('origin')
    expected=value('APP_URL','http://127.0.0.1:8000').rstrip('/')
    if origin and origin!=expected: raise HTTPException(403,'Origem não permitida.')
def hash_password(password,salt=None):
    salt=salt or secrets.token_hex(16)
    hashed=hashlib.scrypt(password.encode(),salt=bytes.fromhex(salt),n=32768,r=8,p=3,dklen=64,maxmem=64*1024*1024)
    return 'scrypt$32768$8$3$'+salt+'$'+hashed.hex()
def password_matches(password,encoded):
    try:
        algorithm,n,r,p,salt,hashed=encoded.split('$')
        if (algorithm,n,r,p)!=('scrypt','32768','8','3'): return False
        return hmac.compare_digest(hash_password(password,salt).split('$')[-1],hashed)
    except (ValueError,TypeError): return False
# Hash de comparação para reduzir diferença entre contas existentes e inexistentes.
DUMMY_HASH=hash_password('NotAUserPassword!123')
class Credentials(BaseModel):
    model_config=ConfigDict(extra='forbid')
    email:str=Field(min_length=3,max_length=320)
    password:str=Field(min_length=1,max_length=128)
    @field_validator('email')
    @classmethod
    def email_format(cls,v):
        import re
        v=v.strip().casefold()
        if not re.fullmatch(r'[^\s@]+@[^\s@]+\.[^\s@]+',v): raise ValueError('E-mail inválido.')
        return v
class Registration(Credentials):
    name:str=Field(min_length=2,max_length=100)
    password_confirmation:str=Field(max_length=128)
    development_ack:bool
    @field_validator('name',mode='before')
    @classmethod
    def name_trim(cls,v): return v.strip() if isinstance(v,str) else v

def throttle(db,scope):
    key=digest(scope);record=db.get(LoginThrottle,key);moment=now()
    if record is None:
        record=LoginThrottle(key=key,attempts=0,started_at=moment);db.add(record)
    elif moment-aware(record.started_at)>timedelta(minutes=15): record.attempts=0;record.started_at=moment
    if record.attempts>=10: raise HTTPException(429,'Muitas tentativas. Aguarde 15 minutos.',headers={'Retry-After':'900'})
    record.attempts+=1;db.commit()

def create_session(db,account_id,response):
    token=secrets.token_urlsafe(32)
    db.execute(delete(LocalSession).where(LocalSession.expires_at<now()))
    db.add(LocalSession(token_hash=digest(token),account_id=account_id,expires_at=now()+timedelta(hours=8)))
    db.commit()
    response.set_cookie(COOKIE,token,httponly=True,secure=value('APP_URL').startswith('https://'),samesite='strict',max_age=28800,path='/')

def authenticate(request):
    require_local()
    token=request.cookies.get(COOKIE,'')
    if not token or len(token)>200: raise HTTPException(401,'Entre na sua conta local.')
    with session() as db:
        saved=db.get(LocalSession,digest(token))
        if not saved or aware(saved.expires_at)<=now(): raise HTTPException(401,'Sessão inválida ou expirada.')
        account=db.get(LocalAccount,saved.account_id)
        if not account: raise HTTPException(401,'Conta inválida.')
        return {'id':account.id,'email':account.email,'_session_id':account.id,'_local':True,'email_verified':False}

@router.post('/register',status_code=201)
def register(data:Registration,request:Request,response:Response,db=Depends(get_db)):
    require_local();check_origin(request)
    throttle(db,'register:'+str(request.client.host if request.client else 'local'))
    password=data.password
    if not data.development_ack: raise HTTPException(422,'Confirme que esta conta é apenas para desenvolvimento local.')
    if password!=data.password_confirmation or len(password)<12 or not all((any(c.islower() for c in password),any(c.isupper() for c in password),any(c.isdigit() for c in password),any(not c.isalnum() for c in password))):
        raise HTTPException(422,'Use 12 caracteres, maiúscula, minúscula, número e símbolo e confirme a mesma senha.')
    account=LocalAccount(id=str(uuid4()),email=data.email,password_hash=hash_password(password))
    profile=Profile(provider_user_id=account.id,name=data.name,email=data.email,role='tourist')
    db.add_all([account,profile])
    try: db.commit()
    except IntegrityError:
        db.rollback();raise HTTPException(400,'Não foi possível criar a conta. Tente entrar ou use outro e-mail.')
    create_session(db,account.id,response)
    return {'created':True,'email_verified':False,'mode':'local','message':'Conta local criada. Verificação real de e-mail permanece pendente.'}

@router.post('/login')
def login(data:Credentials,request:Request,response:Response,db=Depends(get_db)):
    require_local();check_origin(request)
    throttle(db,'login-email:'+data.email)
    throttle(db,'login-ip:'+str(request.client.host if request.client else 'local'))
    account=db.scalar(select(LocalAccount).where(LocalAccount.email==data.email))
    valid=password_matches(data.password,account.password_hash if account else DUMMY_HASH)
    if not account or not valid: raise HTTPException(401,'E-mail ou senha inválidos.')
    profile=db.scalar(select(Profile).where(Profile.provider_user_id==account.id))
    if not profile or profile.status!='active': raise HTTPException(403,'Conta desativada ou sem perfil.')
    # Troca de sessão evita fixação de identificador.
    previous=request.cookies.get(COOKIE)
    if previous: db.execute(delete(LocalSession).where(LocalSession.token_hash==digest(previous)))
    create_session(db,account.id,response)
    return {'authenticated':True,'email_verified':False,'mode':'local'}

@router.post('/logout')
def logout(request:Request,response:Response,db=Depends(get_db)):
    require_local();check_origin(request)
    token=request.cookies.get(COOKIE)
    if token: db.execute(delete(LocalSession).where(LocalSession.token_hash==digest(token)));db.commit()
    response.delete_cookie(COOKIE,path='/',httponly=True,samesite='strict')
    return {'signed_out':True}
