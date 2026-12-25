"""Move settings saved on the Settings page to the system scope

Revision ID: 20261225_system_settings
Revises: 20261225_claude_models
Create Date: 2026-12-25

Keeps the value that an administrator saved last for each setting.
"""
from alembic import op


# revision identifiers, used by Alembic.
revision = '20261225_system_settings'
down_revision = '20261225_claude_models'
branch_labels = None
depends_on = None

KEYS = (
    "('enable_llm_enhancement', 'llm_max_tokens', "
    "'definition_extraction_confidence_threshold', "
    "'purge_provenance_on_delete', 'show_deleted_in_timeline', "
    "'concurrent_chunk_processing', 'max_concurrent_chunks')"
)


def upgrade():
    op.execute(
        "DELETE FROM app_settings AS setting USING ("
        "  SELECT DISTINCT ON (saved.setting_key) saved.id, saved.setting_key"
        "  FROM app_settings AS saved"
        "  JOIN users ON users.id = saved.user_id AND users.is_admin"
        f" WHERE saved.setting_key IN {KEYS}"
        "  ORDER BY saved.setting_key, saved.updated_at DESC, saved.id DESC"
        ") AS latest "
        "WHERE setting.setting_key = latest.setting_key "
        "AND setting.id != latest.id"
    )
    op.execute(
        "UPDATE app_settings SET user_id = NULL FROM users "
        "WHERE users.id = app_settings.user_id AND users.is_admin "
        f"AND setting_key IN {KEYS}"
    )
    op.execute(
        "DELETE FROM app_settings "
        f"WHERE user_id IS NOT NULL AND setting_key IN {KEYS}"
    )


def downgrade():
    pass
