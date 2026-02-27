"""Create User Table

Revision ID: 0b0b4d0fef6b
Revises: 
Create Date: 2026-02-27 11:41:34.988115

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '0b0b4d0fef6b'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "Employees",
        sa.column("id", sa.Integer, primary_key=True),
        sa.column("name", sa.String(50), nullable=False),
        sa.column("current", sa.Boolean, default=False)
    )

def downgrade() -> None:
    op.drop_table("Employees")
