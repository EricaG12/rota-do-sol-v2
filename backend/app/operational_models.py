"""Esquema operacional PostgreSQL equivalente ao domínio rota_* do Worker.
Sem rotas, autenticação ou execução automática de DDL.
"""
from sqlalchemy import (Column, Text, Integer, Boolean, DateTime, ForeignKey,
                        CheckConstraint, Index, Table, true)
from sqlalchemy.dialects.postgresql import JSONB
from .models import Base

def identifier(): return Column('id', Text, primary_key=True)
def timestamp(name, nullable=False): return Column(name, DateTime(timezone=True), nullable=nullable)
def reference(name, target, nullable=False):
    return Column(name, Text, ForeignKey(target, ondelete='RESTRICT'), nullable=nullable)
def positive(name): return CheckConstraint(f'{name} >= 1', name=f'positive_{name}')
def state(name):
    return CheckConstraint(f"{name} IN ('draft','pending','approved','rejected')", name=f'valid_{name}')
def role(name):
    return CheckConstraint(f"{name} IN ('tourist','moderator','admin')", name=f'valid_{name}')

class RegisteredUser(Base):
    __table__ = Table('rota_registered_users', Base.metadata,
        identifier(), Column('full_name',Text,nullable=False),
        Column('username',Text,nullable=False,unique=True),
        Column('email',Text,nullable=False,unique=True),
        Column('password_hash',Text,nullable=False),
        Column('role',Text,nullable=False,server_default='tourist'),
        Column('role_version',Integer,nullable=False,server_default='1'),
        timestamp('created_at'),timestamp('updated_at'),
        Column('terms_version',Text,nullable=False),timestamp('terms_accepted_at'),
        Column('merchant_request_id',Text,unique=True),Column('merchant_request_status',Text),
        timestamp('merchant_request_created_at',True),timestamp('merchant_request_updated_at',True),
        Column('merchant_request_version',Integer,nullable=False,server_default='1'),
        reference('merchant_request_reviewed_by','rota_registered_users.id',True),
        timestamp('merchant_request_reviewed_at',True),Column('merchant_request_review_note',Text),
        role('role'),positive('role_version'),positive('merchant_request_version'),
        CheckConstraint("username ~ '^[a-z0-9_]{3,32}$'",name='canonical_username'),
        CheckConstraint('email = lower(btrim(email)) AND length(email) BETWEEN 3 AND 254',name='canonical_email'),
        CheckConstraint('length(btrim(full_name)) BETWEEN 2 AND 120',name='full_name_length'),
        CheckConstraint("merchant_request_status IN ('pending','approved','rejected')",name='valid_request_status'),
        CheckConstraint('(merchant_request_id IS NULL) = (merchant_request_status IS NULL)',name='request_identity_status'))

class Session(Base):
    __table__ = Table('rota_sessions',Base.metadata,
        Column('token_hash',Text,primary_key=True),reference('user_id','rota_registered_users.id'),
        timestamp('created_at'),timestamp('expires_at'),timestamp('revoked_at',True),
        CheckConstraint("token_hash ~ '^[a-f0-9]{64}$'",name='session_hash_format'),
        CheckConstraint('expires_at > created_at',name='session_expiry'),
        Index('rota_sessions_user','user_id'),Index('rota_sessions_expiry','expires_at'))

def limit_table(name):
    return Table(name,Base.metadata,Column('key',Text,primary_key=True),
        Column('count',Integer,nullable=False),timestamp('expires_at'),
        CheckConstraint('count >= 0',name='nonnegative_count'))
class AuthLimit(Base): __table__=limit_table('rota_auth_limits')
class RegistrationLimit(Base): __table__=limit_table('rota_registration_limits')

class Establishment(Base):
    __table__=Table('rota_establishments',Base.metadata,
        identifier(),reference('owner_id','rota_registered_users.id'),
        *[Column(name,Text,nullable=False) for name in
          ('name','category','description','address','phone','opening_hours')],
        Column('status',Text,nullable=False,server_default='draft'),
        Column('version',Integer,nullable=False,server_default='1'),
        Column('approved_snapshot',JSONB(none_as_null=True)),Column('review_note',Text),
        reference('reviewed_by','rota_registered_users.id',True),timestamp('reviewed_at',True),
        timestamp('created_at'),timestamp('updated_at'),state('status'),positive('version'),
        CheckConstraint("category IN ('','restaurant','lodging','attraction','service')",name='valid_category'),
        CheckConstraint("approved_snapshot IS NULL OR (approved_snapshot <> 'null'::jsonb AND jsonb_typeof(approved_snapshot) = 'object')",name='snapshot_object'),
        Index('rota_est_owner','owner_id'),Index('rota_est_queue','status','updated_at'))

class EstablishmentImage(Base):
    __table__=Table('rota_establishment_images',Base.metadata,
        identifier(),reference('establishment_id','rota_establishments.id'),
        Column('object_key',Text,nullable=False,unique=True),
        Column('active',Boolean,nullable=False,server_default=true()),
        Column('content_type',Text,nullable=False),Column('size',Integer,nullable=False),
        Column('width',Integer,nullable=False),Column('height',Integer,nullable=False),timestamp('created_at'),
        CheckConstraint("content_type IN ('image/jpeg','image/png','image/webp')",name='image_type'),
        CheckConstraint('size BETWEEN 1 AND 5242880',name='image_size'),
        CheckConstraint('width BETWEEN 1 AND 4096 AND height BETWEEN 1 AND 4096',name='image_dimensions'),
        Index('rota_image_est','establishment_id'))

class EstablishmentEvent(Base):
    __table__=Table('rota_establishment_events',Base.metadata,
        identifier(),reference('establishment_id','rota_establishments.id'),
        reference('actor_id','rota_registered_users.id'),Column('action',Text,nullable=False),
        Column('from_status',Text),Column('to_status',Text,nullable=False),
        Column('version',Integer,nullable=False),timestamp('created_at'),
        state('from_status'),state('to_status'),positive('version'),
        Index('rota_est_event','establishment_id','created_at'))

class AdministrativeAudit(Base):
    __table__=Table('rota_administrative_audit',Base.metadata,
        identifier(),reference('actor_id','rota_registered_users.id'),
        reference('target_user_id','rota_registered_users.id'),Column('action',Text,nullable=False),
        Column('request_id',Text),Column('from_role',Text),Column('to_role',Text),
        Column('from_status',Text),Column('to_status',Text),
        Column('expected_version',Integer),Column('result_version',Integer),
        Column('reason',Text,nullable=False),timestamp('created_at'),
        role('from_role'),role('to_role'),positive('expected_version'),positive('result_version'),
        CheckConstraint('length(btrim(reason)) BETWEEN 1 AND 1000',name='audit_reason'),
        Index('rota_admin_audit_actor','actor_id','created_at'),
        Index('rota_admin_audit_target','target_user_id','created_at'))
