"""Sessões SQLAlchemy. O esquema é criado exclusivamente pelo Alembic."""
from pathlib import Path
from functools import lru_cache
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from .config import database_url
ROOT = Path(__file__).resolve().parents[2]
@lru_cache
def engine():
    return create_engine(database_url(),pool_pre_ping=True,connect_args={'connect_timeout':3},hide_parameters=True)

def session(): return sessionmaker(engine(),expire_on_commit=False)()
def get_db():
    with session() as db: yield db
