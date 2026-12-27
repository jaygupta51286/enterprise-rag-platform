"""create tenant and collection tables"""

from alembic import op
import sqlalchemy as sa

revision = "0001_tenants_collections"
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "tenants",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("name", sa.String(160), nullable=False),
    )
    op.create_table(
        "collections",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("tenant_id", sa.String(36), sa.ForeignKey("tenants.id"), nullable=False),
        sa.Column("name", sa.String(160), nullable=False),
        sa.Column("description", sa.Text(), nullable=False, server_default=""),
    )
    op.create_index("ix_collections_tenant_id", "collections", ["tenant_id"])


def downgrade():
    op.drop_index("ix_collections_tenant_id", table_name="collections")
    op.drop_table("collections")
    op.drop_table("tenants")
