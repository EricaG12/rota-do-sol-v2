"""Modelos compartilhados pelo PostgreSQL e pelas migrações."""
import uuid
from datetime import datetime, timezone
from sqlalchemy import String, DateTime, CheckConstraint, ForeignKey
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

def now(): return datetime.now(timezone.utc)
class Base(DeclarativeBase): pass
class Content(Base):
    __tablename__ = 'contents'
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    category: Mapped[str] = mapped_column(String(40))
    district: Mapped[str] = mapped_column(String(80))
    description: Mapped[str] = mapped_column(String(2000))
    address: Mapped[str] = mapped_column(String(200))
    status: Mapped[str] = mapped_column(String(20))
class Profile(Base):
    __tablename__ = 'profiles'
    __table_args__ = (CheckConstraint("role IN ('tourist','merchant','moderator','administrator')",name='profile_role'),CheckConstraint("status IN ('active','disabled')",name='profile_status'))
    id: Mapped[str] = mapped_column(String(36),primary_key=True,default=lambda:str(uuid.uuid4()))
    provider_user_id: Mapped[str] = mapped_column(String(36),unique=True,index=True)
    name: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(320))
    phone: Mapped[str | None] = mapped_column(String(30),nullable=True)
    role: Mapped[str] = mapped_column(String(20),default='tourist')
    status: Mapped[str] = mapped_column(String(20),default='active')
    terms_version: Mapped[str | None] = mapped_column(String(60),nullable=True)
    terms_accepted_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True),nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True),default=now)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True),default=now,onupdate=now)

class RevokedSession(Base):
    __tablename__='revoked_sessions'
    session_id: Mapped[str] = mapped_column(String(36),primary_key=True)
    revoked_at: Mapped[datetime] = mapped_column(DateTime(timezone=True),default=now)

class LocalAccount(Base):
    __tablename__='local_accounts'
    id: Mapped[str] = mapped_column(String(36),primary_key=True,default=lambda:str(uuid.uuid4()))
    email: Mapped[str] = mapped_column(String(320),unique=True,index=True)
    password_hash: Mapped[str] = mapped_column(String(300))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True),default=now)
class LocalSession(Base):
    __tablename__='local_sessions'
    token_hash: Mapped[str] = mapped_column(String(64),primary_key=True)
    account_id: Mapped[str] = mapped_column(String(36),ForeignKey('local_accounts.id',ondelete='CASCADE'),index=True)
    expires_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
class LoginThrottle(Base):
    __tablename__='login_throttles'
    key: Mapped[str] = mapped_column(String(64),primary_key=True)
    attempts: Mapped[int] = mapped_column(default=0)
    started_at: Mapped[datetime] = mapped_column(DateTime(timezone=True),default=now)
