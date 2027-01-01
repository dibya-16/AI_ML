"""phone number column adding for our users table

Revision ID: d17710413fb2
Revises: 
Create Date: 2026-12-15 23:57:40.220156

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'd17710413fb2'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('users',sa.Column('phone_number',sa.String(20),nullable=True)) # string size 20 dewa.mysql ah diteh hoy. postgresql or sqlite thakle size likhte hoto nah


def downgrade() -> None:
    pass
#op.drop_column('users','phone_number') 
# # eta just likhe rakhsi bujhar jonno j eibhabe column delete korte hoy..ami delete korbo nah

