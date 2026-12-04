"""Carga inicial idempotente para a instância única de demonstração."""
import runpy
from sqlalchemy import select, func
from backend.app.database import session
from backend.app.models import Content

def main():
    with session() as db:
        empty = db.scalar(select(func.count()).select_from(Content)) == 0
    if empty:
        runpy.run_module('backend.scripts.seed', run_name='__main__')

if __name__ == '__main__':
    main()
