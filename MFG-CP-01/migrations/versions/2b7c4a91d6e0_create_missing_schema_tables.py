
"""Create MFG-CP-01 schema tables when they are missing.

Revision ID: 2b7c4a91d6e0
Revises: 1883f1a67a7b
"""
from alembic import op
import models  # noqa: F401 - registers all project tables on db.metadata
from extensions import db

revision = "2b7c4a91d6e0"
down_revision = "1883f1a67a7b"
branch_labels = None
depends_on = None


def upgrade():
    db.metadata.create_all(bind=op.get_bind(), checkfirst=True)


def downgrade():
    # Keep existing database tables safe during migration rollback.
    pass
