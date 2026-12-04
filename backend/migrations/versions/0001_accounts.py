"""Esquema inicial de conteúdo e perfis; sem senhas."""
from alembic import op
import sqlalchemy as sa
revision='0001'
down_revision=None
branch_labels=None
depends_on=None
def upgrade():
    op.create_table('revoked_sessions',sa.Column('session_id',sa.String(36),primary_key=True),sa.Column('revoked_at',sa.DateTime(timezone=True),nullable=False))
    op.create_table('contents',sa.Column('id',sa.Integer,primary_key=True),*[sa.Column(n,sa.String(size),nullable=False) for n,size in [('name',100),('category',40),('district',80),('description',2000),('address',200),('status',20)]])
    op.create_table('profiles',sa.Column('id',sa.String(36),primary_key=True),sa.Column('provider_user_id',sa.String(36),nullable=False),sa.Column('name',sa.String(100),nullable=False),sa.Column('email',sa.String(320),nullable=False),sa.Column('phone',sa.String(30)),sa.Column('role',sa.String(20),nullable=False),sa.Column('status',sa.String(20),nullable=False),sa.Column('terms_version',sa.String(60)),sa.Column('terms_accepted_at',sa.DateTime(timezone=True)),sa.Column('created_at',sa.DateTime(timezone=True),nullable=False),sa.Column('updated_at',sa.DateTime(timezone=True),nullable=False),sa.CheckConstraint("role IN ('tourist','merchant','moderator','administrator')",name='profile_role'),sa.CheckConstraint("status IN ('active','disabled')",name='profile_status'))
    op.create_index('ix_profiles_provider_user_id','profiles',['provider_user_id'],unique=True)
def downgrade():
    op.drop_table('profiles');op.drop_table('contents');op.drop_table('revoked_sessions')
