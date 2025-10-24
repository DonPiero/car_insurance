from alembic import op

# --- Alembic identifiers ---
revision = "0002"
down_revision = "0001"
branch_labels = None
depends_on = None

def upgrade():
    op.execute("CREATE EXTENSION IF NOT EXISTS btree_gist;")
    op.execute("""
        ALTER TABLE policy
        ADD CONSTRAINT policy_no_overlap
        EXCLUDE USING gist (
            car_id WITH =,
            daterange(start_date, end_date, '[]') WITH &&
        )
    """)

def downgrade():
    op.execute("ALTER TABLE policy DROP CONSTRAINT IF EXISTS policy_no_overlap;")
