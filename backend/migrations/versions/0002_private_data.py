"""Bloqueia acesso direto via Data API; a aplicação acessa pelo backend."""
from alembic import op
revision = '0002'
down_revision = '0001'
branch_labels = None
depends_on = None

def upgrade():
    if op.get_context().dialect.name == 'postgresql':
        for name in ('contents', 'profiles', 'revoked_sessions'):
            op.execute(f'ALTER TABLE {name} ENABLE ROW LEVEL SECURITY')

def downgrade():
    if op.get_context().dialect.name == 'postgresql':
        for name in ('contents', 'profiles', 'revoked_sessions'):
            op.execute(f'ALTER TABLE {name} DISABLE ROW LEVEL SECURITY')
