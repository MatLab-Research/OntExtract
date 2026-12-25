"""Remove stored settings that name a retired Claude model

Revision ID: 20261225_claude_models
Revises: 20251207_cleaned
Create Date: 2026-12-25

The default model applies when no llm_model setting is stored.
"""
from alembic import op


# revision identifiers, used by Alembic.
revision = '20261225_claude_models'
down_revision = '20251207_cleaned'
branch_labels = None
depends_on = None


def upgrade():
    op.execute(
        "DELETE FROM app_settings WHERE setting_key = 'llm_model' "
        "AND setting_value #>> '{}' IN "
        "('claude-sonnet-4-20250514', 'claude-sonnet-4-5-20250929', 'claude-sonnet-4-5')"
    )


def downgrade():
    pass
