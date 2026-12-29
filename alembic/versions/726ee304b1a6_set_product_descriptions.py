"""set product descriptions

Revision ID: 726ee304b1a6
Revises: 41b14929b003
Create Date: 2026-12-29 06:20:26.115080

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '726ee304b1a6'
down_revision: Union[str, Sequence[str], None] = '41b14929b003'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.execute("""
        UPDATE products
        SET description = 'Tablet ligera con pantalla de alta resolución, ideal para leer, tomar notas y trabajar en movilidad.'
        WHERE name = 'iPad'
    """)

    op.execute("""
        UPDATE products
        SET description = 'Ratón inalámbrico ergonómico de precisión silenciosa, pensado para jornadas largas frente al ordenador.'
        WHERE name = 'Mouse'
    """)


def downgrade() -> None:
    op.execute("""
        UPDATE products
        SET description = NULL
        WHERE name IN ('iPad', 'Mouse')
    """)