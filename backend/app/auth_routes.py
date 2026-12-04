"""Contratos HTTP operacionais da Fase 4; nenhuma ativação de UI ou router antigo."""
import json
from fastapi import APIRouter,Request,Depends
from fastapi.responses import JSONResponse
from starlette.concurrency import run_in_threadpool
from sqlalchemy.exc import SQLAlchemyError
from argon2.exceptions import Argon2Error
from . import database,auth_security as sec,auth_service as service
from .auth_validation import validate_registration,TERMS_VERSION,trim,length
router=APIRouter()
PATHS=('/api/auth/register','/api/auth/login','/api/auth/logout','/api/auth/session','/api/me','/api/me/permissions')
HEADERS={'Cache-Control':'no-store, private','X-Content-Type-Options':'nosniff','Referrer-Policy':'no-referrer','Vary':'Cookie'}
def factory_dependency():return database.session

def reply(body,status=200,*,token=None,clear=False,headers=None):
    response=JSONResponse(body,status_code=status,headers={**HEADERS,**(headers or {})})
    if token is not None or clear:
        response.set_cookie(sec.COOKIE,token or '',max_age=sec.LIFETIME_SECONDS if token else 0,path='/',httponly=True,secure=True,samesite='lax')
    return response

class BodyFailure(Exception):
    def __init__(self,large=False):self.large=large
async def body(request,maximum):
    try:
        declared=request.headers.get('content-length')
        if declared and int(declared)>maximum:raise BodyFailure(True)
        chunks=[];size=0
        async for chunk in request.stream():
            size+=len(chunk)
            if size>maximum:raise BodyFailure(True)
            chunks.append(chunk)
        data=json.loads(b''.join(chunks).decode('utf-8'),parse_constant=lambda _: (_ for _ in ()).throw(ValueError()))
        return data
    except BodyFailure:raise
    except Exception:raise BodyFailure() from None

def require_session(request,factory,write=False):
    if not sec.enabled(request,'AUTH_ENABLED'):raise service.AuthFailure(503,'Área pessoal indisponível até a conclusão das definições de privacidade.')
    if not sec.secure(request):raise service.AuthFailure(403,'Utilize uma conexão segura.')
    if request.headers.get('sec-fetch-site')=='cross-site' or write and not sec.safe_origin(request):raise service.AuthFailure(403,'Solicitação não permitida.')
    token=sec.session_token(request);who=service.identity(factory,token)
    if not who:raise service.AuthFailure(401,'Entre na sua conta.')
    if who['user']['role'] not in sec.ROLES:raise service.AuthFailure(403,'Acesso não autorizado.')
    if write and not sec.same_csrf(request.headers.get('x-csrf-token'),who['csrf_token']):raise service.AuthFailure(403,'Solicitação não permitida.')
    return who

def require_permission(request,factory,permission,write=False):
    who=require_session(request,factory,write=write)
    if not sec.has_permission(who['account'],permission):raise service.AuthFailure(403,'Acesso não autorizado.')
    return who

def operate(request,factory,data):
    path=request.url.path;register=path=='/api/auth/register';login=path=='/api/auth/login';logout=path=='/api/auth/logout';session=path=='/api/auth/session';permissions=path=='/api/me/permissions'
    token=sec.session_token(request)
    try:
        if permissions:
            who=require_session(request,factory)
            return reply({'permissions':sec.permissions_for(who['account'])})
        if register:
            errors,value=validate_registration(data)
            if errors:return reply({'message':'Confira os dados informados.','errors':errors},422)
            retry=service.rate_limit(factory,sec.origin(request),request.client.host if request.client else 'unknown')
            if retry:return reply({'message':'Muitas tentativas. Aguarde alguns minutos.'},429,headers={'Retry-After':str(retry)})
            id=service.register(factory,value)
            message='Conta criada. Você já pode entrar com sua conta.' if sec.enabled(request,'AUTH_ENABLED') else 'Conta criada. O login ainda não está disponível nesta etapa.'
            return reply({'message':message,'user':{'id':id,'role':'tourist'},'login_url':'/account'},201)
        if login:
            if not isinstance(data,dict) or set(data)-{'identifier','password'} or not isinstance(data.get('identifier'),str) or not isinstance(data.get('password'),str) or not trim(data['identifier']) or length(data['identifier'])>254 or not data['password'] or length(data['password'])>128:return reply({'message':'Usuário ou senha inválidos.'},401)
            identifier=trim(data['identifier']).lower()
            retry=service.rate_limit(factory,sec.origin(request),request.client.host if request.client else 'unknown',identifier)
            if retry:return reply({'message':'Muitas tentativas. Aguarde alguns minutos.'},429,headers={'Retry-After':str(retry)})
            next_token=service.login(factory,identifier,data['password'],token)
            return reply({'message':'Acesso confirmado.','redirect_url':'/'},token=next_token)
        who=service.identity(factory,token)
        if not who:
            return reply({'enabled':True,'user':None},clear=bool(token)) if session else reply({'message':'Entre na sua conta.'},401,clear=True)
        if who['user']['role'] not in sec.ROLES:return reply({'message':'Acesso não autorizado.'},403,clear=True)
        if logout:
            if not sec.same_csrf(request.headers.get('x-csrf-token'),who['csrf_token']):return reply({'message':'Solicitação não permitida.'},403)
            service.logout(factory,token)
            return reply({'message':'Sessão encerrada.'},clear=True)
        return reply({k:who[k] for k in ('user','csrf_token','expires_at')}|{'enabled':True}) if session else reply({'user':who['user']})
    except service.AuthFailure as e:return reply(e.body,e.status,clear=e.status==401 and not login and not register)
    except (SQLAlchemyError,RuntimeError,ValueError,UnicodeError,Argon2Error):
        return reply({'message':'Não foi possível cadastrar agora. Tente novamente mais tarde.' if register else 'Serviço temporariamente indisponível. Tente novamente.'},503)

async def endpoint(request:Request,factory=Depends(factory_dependency)):
    path=request.url.path;registration=path=='/api/auth/register';session=path=='/api/auth/session';permissions=path=='/api/me/permissions'
    expected=['GET','POST'] if registration else ['POST'] if path in ('/api/auth/login','/api/auth/logout') else ['GET']
    if request.method not in expected:return reply({'message':'Método não permitido.'},405,headers={'Allow':'POST' if registration else expected[0]})
    if registration and request.method=='GET':return reply({'enabled':sec.enabled(request,'REGISTRATION_ENABLED'),'terms_version':TERMS_VERSION})
    if not sec.enabled(request,'REGISTRATION_ENABLED' if registration else 'AUTH_ENABLED'):
        if session:return reply({'enabled':False,'user':None})
        message='Cadastro indisponível até a conclusão das definições de privacidade.' if registration else 'Área pessoal indisponível até a conclusão das definições de privacidade.' if permissions else 'Acesso de contas indisponível até a conclusão das definições de privacidade.'
        return reply({'message':message},503)
    if registration and (request.headers.get('origin')!=sec.origin(request) or request.headers.get('sec-fetch-site')=='cross-site'):return reply({'message':'Origem não permitida.'},403)
    if not sec.secure(request):return reply({'message':'Utilize uma conexão segura.'},403)
    if request.method=='POST' and not registration and not sec.safe_origin(request):return reply({'message':'Solicitação não permitida.'},403)
    if request.method=='GET' and request.headers.get('sec-fetch-site')=='cross-site':return reply({'message':'Solicitação não permitida.'},403)
    data=None
    if registration or path=='/api/auth/login':
        is_json=request.headers.get('content-type','').lower().startswith('application/json')
        if not is_json:return reply({'message':'Envie JSON.' if registration else 'Usuário ou senha inválidos.'},415 if registration else 401)
        try:data=await body(request,8192 if registration else 4096)
        except BodyFailure as e:
            return reply({'message':('Solicitação muito grande.' if e.large else 'Confira os dados informados.') if registration else 'Usuário ou senha inválidos.'},(413 if e.large else 422) if registration else 401)
    return await run_in_threadpool(operate,request,factory,data)

for path in PATHS:
    documented={'GET','POST'} if path=='/api/auth/register' else {'POST'} if path in ('/api/auth/login','/api/auth/logout') else {'GET'}
    for method in ('GET','POST','PATCH','PUT','DELETE','HEAD','OPTIONS'):
        router.add_api_route(path,endpoint,methods=[method],include_in_schema=method in documented,name=path.strip('/').replace('/','_')+'_'+method.lower())
