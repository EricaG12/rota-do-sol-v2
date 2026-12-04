"""Política operacional portada do Worker; não importa autenticação legada."""
import hashlib,hmac,re,secrets,threading
from datetime import datetime,timezone
from argon2 import PasswordHasher,Type
from argon2.exceptions import VerificationError,InvalidHashError
from .config import value

ROLES=('tourist','moderator','admin')
COOKIE='__Host-rota_session'
LIFETIME_SECONDS=604800
HASHER=PasswordHasher(time_cost=2,memory_cost=19456,parallelism=1,hash_len=32,salt_len=16,type=Type.ID)
HASH_LOCK=threading.Semaphore(1)
def utf8(text):
    # Equivalente ao TextEncoder JS, inclusive substituição de surrogates isolados.
    return text.encode('utf-16-le','surrogatepass').decode('utf-16-le','replace').encode('utf-8')
def digest(text):return hashlib.sha256(utf8(text)).hexdigest()
def hash_password(password):
    with HASH_LOCK:return HASHER.hash(utf8(password))
def verify_password(password,encoded):
    if not isinstance(encoded,str) or not encoded.startswith('$argon2id$'):return False
    try:
        with HASH_LOCK:return HASHER.verify(encoded,utf8(password))
    except (VerificationError,InvalidHashError,ValueError):return False
DUMMY_HASH=hash_password('Apenas comparação sem conta de usuário 123!')
def moment():return datetime.now(timezone.utc)
def milliseconds(dt):return int(dt.timestamp()*1000)
def permissions_for(account):
    valid=account.get('role') in ROLES
    review=valid and account['role'] in ('moderator','admin')
    return dict(profile_read=valid,profile_update=valid,commercial_request=valid,
        commercial_access=valid and account.get('merchant_request_status')=='approved',
        commercial_requests_review=review,establishments_review=review,
        roles_manage=valid and account['role']=='admin',administrative_audit_read=valid and account['role']=='admin')
def has_permission(account,permission):return permissions_for(account).get(permission) is True

def development(request):
    # O atalho do Worker recebe restrição adicional a loopback no Python.
    return value('SITES_DEV_PREVIEW')=='1' and request.url.hostname in ('localhost','127.0.0.1','::1') and request.client is not None and request.client.host in ('localhost','127.0.0.1','::1')
def enabled(request,key):
    return (development(request) and value(key)=='development') or (value(key)=='1' and value('PRIVACY_READY')=='1' and bool(value('PRIVACY_CONTROLLER')) and bool(value('PRIVACY_CONTACT')))
def secure(request):return request.url.scheme=='https' or development(request)
def origin(request):return str(request.base_url).rstrip('/')
def safe_origin(request):return request.headers.get('origin')==origin(request) and request.headers.get('sec-fetch-site')!='cross-site' and secure(request)
def session_token(request):
    values=[s.strip().split('=',1)[1] for s in request.headers.get('cookie','').split(';') if s.strip().startswith(COOKIE+'=')]
    return values[0] if len(values)==1 and re.fullmatch('[a-f0-9]{64}',values[0]) else None
def csrf_for(token):return digest('rota-csrf:'+token)
def same_csrf(actual,expected):return isinstance(actual,str) and bool(re.fullmatch('[a-f0-9]{64}',actual)) and hmac.compare_digest(actual,expected)
def new_token():return secrets.token_hex(32)
