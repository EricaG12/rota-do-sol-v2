"""Atribuição local, com acesso ao banco; nunca exposto por endpoint público."""
import argparse
from uuid import UUID
from sqlalchemy import select
from backend.app.database import session
from backend.app.models import Profile
parser=argparse.ArgumentParser()
parser.add_argument('provider_user_id',type=UUID)
parser.add_argument('role',choices=['tourist','merchant','moderator','administrator'])
parser.add_argument('--confirm',action='store_true',required=True)
args=parser.parse_args()
with session() as db:
    p=db.scalar(select(Profile).where(Profile.provider_user_id==str(args.provider_user_id)))
    if not p: raise SystemExit('Perfil não encontrado: entre primeiro na aplicação.')
    previous=p.role;p.role=args.role;db.commit()
    print(f'Perfil {p.id}: {previous} -> {p.role}')
