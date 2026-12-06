"""tambah kolom semester

Revision ID: 5aa8868e9b43
Revises: 
Create Date: 2026-12-06 20:11:30.944420

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '5aa8868e9b43'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

def upgrade() -> None:
    op.add_column(
        "matkul",
        sa.Column("semester", sa.Integer(), nullable=True)
    )


def downgrade() -> None:
    op.drop_column("matkul", "semester")