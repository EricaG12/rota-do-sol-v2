"""Credenciais e sessões reais para desenvolvimento local, sem provedor externo."""
from alembic import op
import sqlalchemy as sa
revision='0003'
down_revision='0002'
branch_labels=None
depends_on=None
def upgrade():
    op.create_table('local_accounts',sa.Column('id',sa.String(36),primary_key=True),sa.Column('email',sa.String(320),nullable=False),sa.Column('password_hash',sa.String(300),nullable=False),sa.Column('created_at',sa.DateTime(timezone=True),nullable=False))
    op.create_index('ix_local_accounts_email','local_accounts',['email'],unique=True)
    op.create_table('local_sessions',sa.Column('token_hash',sa.String(64),primary_key=True),sa.Column('account_id',sa.String(36),sa.ForeignKey('local_accounts.id',ondelete='CASCADE'),nullable=False),sa.Column('expires_at',sa.DateTime(timezone=True),nullable=False))
    op.create_index('ix_local_sessions_account_id','local_sessions',['account_id'])
    op.create_table('login_throttles',sa.Column('key',sa.String(64),primary_key=True),sa.Column('attempts',sa.Integer,nullable=False),sa.Column('started_at',sa.DateTime(timezone=True),nullable=False))
    if op.get_context().dialect.name=='postgresql':
        for table in ('local_accounts','local_sessions','login_throttles'):
            op.execute(f'ALTER TABLE {table} ENABLE ROW LEVEL SECURITY')
def downgrade():
    op.drop_table('login_throttles');op.drop_table('local_sessions');op.drop_table('local_accounts')
