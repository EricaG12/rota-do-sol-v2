"""Configuração somente no servidor; nunca expõe credenciais do banco."""
import os
from dotenv import load_dotenv
load_dotenv()
def value(name, default=''):
    return os.getenv(name, default).strip()
def auth_url():
    return value('SUPABASE_URL').rstrip('/')

def public_key():
    key=value('SUPABASE_PUBLISHABLE_KEY')
    if key.startswith('sb_secret_'): raise RuntimeError('Use apenas chave pública publishable/anon.')
    if key.count('.')==2:
        import jwt
        try:
            role=jwt.decode(key,options={'verify_signature':False}).get('role')
        except jwt.PyJWTError: raise RuntimeError('Chave pública inválida.')
        if role!='anon': raise RuntimeError('Use somente chave anon pública.')
    return key

def provider():
    selected=value('AUTH_PROVIDER','local')
    if selected not in ('local','supabase'): raise RuntimeError('AUTH_PROVIDER inválido.')
    if selected=='local':
        from urllib.parse import urlparse
        if urlparse(value('APP_URL','http://127.0.0.1:8000')).hostname not in ('localhost','127.0.0.1','::1'):
            raise RuntimeError('Autenticação local restrita ao desenvolvimento em loopback.')
    return selected


def database_url(variable='DATABASE_URL'):
    """Configuração PostgreSQL local explícita, sem fallback hospedado."""
    from sqlalchemy.engine import make_url
    try:
        url=make_url(value(variable))
        if url.drivername!='postgresql+psycopg' or url.host not in ('localhost','127.0.0.1','::1') or not url.database or not url.username or url.query:
            raise ValueError()
        if variable=='TEST_DATABASE_URL':
            if not url.database.endswith('_test'): raise ValueError()
            if value('DATABASE_URL') and make_url(value('DATABASE_URL')).database==url.database: raise ValueError()
        return url
    except Exception:
        raise RuntimeError('Configure PostgreSQL local; testes exigem banco separado com sufixo _test.') from None
