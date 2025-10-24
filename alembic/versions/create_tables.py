from alembic import op
import sqlalchemy as sa

revision = "0001"
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    op.create_table(
        "owner",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("name", sa.String(100), nullable=False),
        sa.Column("email", sa.String(255)),
    )

    op.create_table(
        "car",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("vin", sa.String(50), nullable=False, unique=True),
        sa.Column("make", sa.String(50)),
        sa.Column("model", sa.String(50)),
        sa.Column("year_of_manufacture", sa.Integer),
        sa.Column("owner_id", sa.Integer, sa.ForeignKey("owner.id", ondelete="CASCADE"), nullable=False),
    )
    op.create_index("idx_car_vin", "car", ["vin"], unique=True)

    op.create_table(
        "policy",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("car_id", sa.Integer, sa.ForeignKey("car.id", ondelete="CASCADE"), nullable=False),
        sa.Column("provider", sa.String(100)),
        sa.Column("start_date", sa.Date, nullable=False),
        sa.Column("end_date", sa.Date, nullable=False),
        sa.Column("logged_expiry_at", sa.DateTime(timezone=True)),
    )
    op.create_index("idx_policy_car_dates", "policy", ["car_id", "start_date", "end_date"])

    op.create_table(
        "claim",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("car_id", sa.Integer, sa.ForeignKey("car.id", ondelete="CASCADE"), nullable=False),
        sa.Column("claim_date", sa.Date, nullable=False),
        sa.Column("description", sa.Text, nullable=False),
        sa.Column("amount", sa.Numeric(12, 2), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=False),
    )
    op.create_index("idx_claim_car_date", "claim", ["car_id", "claim_date"])

def downgrade():
    op.drop_index("idx_claim_car_date", table_name="claim")
    op.drop_table("claim")
    op.drop_index("idx_policy_car_dates", table_name="policy")
    op.drop_table("policy")
    op.drop_index("idx_car_vin", table_name="car")
    op.drop_table("car")
    op.drop_table("owner")
