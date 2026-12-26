"""Add human readable MRP run number

Revision ID: e419729ba5fd
Revises: 3a039256f7ad
Create Date: 2026-12-26 20:57:43.293343

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'e419729ba5fd'
down_revision = '3a039256f7ad'
branch_labels = None
depends_on = None


def upgrade():
    with op.batch_alter_table('mrp_run', schema=None) as batch_op:
        batch_op.add_column(
            sa.Column('run_number', sa.String(length=20), nullable=True)
        )

        batch_op.create_unique_constraint(
            'uq_mrp_run_run_number',
            ['run_number']
        )


def downgrade():
    with op.batch_alter_table('mrp_run', schema=None) as batch_op:
        batch_op.drop_constraint(
            'uq_mrp_run_run_number',
            type_='unique'
        )

        batch_op.drop_column('run_number')
