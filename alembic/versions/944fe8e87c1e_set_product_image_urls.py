"""set product image urls

Revision ID: 944fe8e87c1e
Revises: 059ebcb9a4c2
Create Date: 2026-12-28 05:28:56.558511

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '944fe8e87c1e'
down_revision: Union[str, Sequence[str], None] = '059ebcb9a4c2'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.execute("""
        UPDATE products
        SET image_url = '/images/product-' || id || '.jpg'
    """)


def downgrade() -> None:
    op.execute("""
        UPDATE products
        SET image_url = NULL
    """)