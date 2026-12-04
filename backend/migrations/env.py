from alembic import context
from sqlalchemy import create_engine, pool
from backend.app.models import Base
from backend.app import operational_models  # registra somente metadados
from backend.app.config import database_url
url=database_url()
if context.is_offline_mode():
    context.configure(url=url,target_metadata=Base.metadata,literal_binds=True)
    with context.begin_transaction(): context.run_migrations()
else:
    supplied=context.config.attributes.get('connection')
    def migrate(conn):
        context.configure(connection=conn,target_metadata=Base.metadata)
        with context.begin_transaction(): context.run_migrations()
    if supplied is not None:
        migrate(supplied)
    else:
        engine=create_engine(url,poolclass=pool.NullPool,connect_args={'connect_timeout':3},hide_parameters=True)
        with engine.connect() as conn: migrate(conn)
