"""Transações de autenticação PostgreSQL; nenhuma regra de identidade legada."""
from datetime import timedelta
from uuid import uuid4
from math import ceil
from sqlalchemy import select,update,delete,or_
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.exc import IntegrityError
from .operational_models import RegisteredUser,Session,AuthLimit,RegistrationLimit
from . import auth_security as security
from .auth_validation import TERMS_VERSION
USERS=RegisteredUser.__table__;SESSIONS=Session.__table__

class AuthFailure(Exception):
    def __init__(self,status,message,**extra):self.status=status;self.body={'message':message,**extra}

def rate_limit(factory,origin,ip,identifier=None):
    now=security.moment();window=int(now.timestamp())//900
    expires=now.replace(microsecond=0)+timedelta(seconds=(window+1)*900-int(now.timestamp()))
    pseudonym=security.digest(f'{origin}|{window}|{ip}')
    if identifier is None:
        table=RegistrationLimit.__table__;keys=[(f'registration:global:{window}',100),(f'registration:ip:{pseudonym}',5)]
    else:
        table=AuthLimit.__table__;keys=[(f'global:{window}',300),(f'ip:{pseudonym}',20),(f'identity:{security.digest(f"{origin}|{window}|{identifier}")}',10)]
    retry=0
    # Commit independente da autenticação: falhas de senha/cadastro não apagam tentativas.
    with factory() as db,db.begin():
        db.execute(delete(table).where(table.c.expires_at<now))
        for key,maximum in keys:
            count=db.execute(insert(table).values(key=key,count=1,expires_at=expires).on_conflict_do_update(index_elements=[table.c.key],set_={'count':table.c.count+1,'expires_at':expires}).returning(table.c.count)).scalar_one()
            if count>maximum:
                retry=max(1,ceil((expires-now).total_seconds()));break
    return retry

def conflicts(db,value):
    rows=db.execute(select(USERS.c.username,USERS.c.email).where(or_(USERS.c.username==value['username'],USERS.c.email==value['email']))).mappings().all()
    errors={}
    if any(r['username']==value['username'] for r in rows):errors['username']='Este nome de usuário já está em uso.'
    if any(r['email']==value['email'] for r in rows):errors['email']='Este e-mail já está cadastrado.'
    return errors

def register(factory,value):
    with factory() as db:
        errors=conflicts(db,value)
        if errors:raise AuthFailure(409,'Confira os dados informados.',errors=errors)
    encoded=security.hash_password(value['password']);id=str(uuid4());now=security.moment()
    try:
        with factory() as db,db.begin():
            db.execute(insert(USERS).values(id=id,full_name=value['full_name'],username=value['username'],email=value['email'],password_hash=encoded,role='tourist',created_at=now,updated_at=now,terms_version=TERMS_VERSION,terms_accepted_at=now))
    except IntegrityError:
        # Nova transação após rollback: UNIQUE resolve a corrida.
        with factory() as db:errors=conflicts(db,value)
        if errors:raise AuthFailure(409,'Confira os dados informados.',errors=errors)
        raise
    return id

def login(factory,identifier,password,old_token):
    field=USERS.c.email if '@' in identifier else USERS.c.username
    with factory() as db:row=db.execute(select(USERS.c.id,USERS.c.password_hash,USERS.c.role).where(field==identifier)).mappings().first()
    valid=security.verify_password(password,row['password_hash'] if row else security.DUMMY_HASH)
    if not row or not valid or row['role'] not in security.ROLES:raise AuthFailure(401,'Usuário ou senha inválidos.')
    token=security.new_token();now=security.moment()
    with factory() as db,db.begin():
        # Revalidar conta após o hash e serializar com futuras mudanças de papel/senha.
        fresh=db.execute(select(USERS.c.role,USERS.c.password_hash).where(USERS.c.id==row['id']).with_for_update()).mappings().first()
        if not fresh or fresh['role'] not in security.ROLES or fresh['password_hash']!=row['password_hash']:raise AuthFailure(401,'Usuário ou senha inválidos.')
        db.execute(delete(SESSIONS).where(SESSIONS.c.expires_at<=now))
        if old_token:db.execute(update(SESSIONS).where(SESSIONS.c.token_hash==security.digest(old_token)).values(revoked_at=now))
        db.execute(insert(SESSIONS).values(token_hash=security.digest(token),user_id=row['id'],created_at=now,expires_at=now+timedelta(seconds=security.LIFETIME_SECONDS)))
    return token

def identity(factory,token):
    with factory() as db:
        if not token:return None
        row=db.execute(select(USERS.c.id,USERS.c.full_name,USERS.c.username,USERS.c.role,USERS.c.merchant_request_status,SESSIONS.c.expires_at).join(SESSIONS,SESSIONS.c.user_id==USERS.c.id).where(SESSIONS.c.token_hash==security.digest(token),SESSIONS.c.revoked_at.is_(None),SESSIONS.c.expires_at>security.moment())).mappings().first()
    if not row:return None
    return {'user':{k:row[k] for k in ('id','full_name','username','role')},'expires_at':security.milliseconds(row['expires_at']),'csrf_token':security.csrf_for(token),'account':dict(row)}

def logout(factory,token):
    with factory() as db,db.begin():db.execute(update(SESSIONS).where(SESSIONS.c.token_hash==security.digest(token),SESSIONS.c.revoked_at.is_(None)).values(revoked_at=security.moment()))
