"""initial tables

Revision ID: 0001_initial
Revises: 
Create Date: 2026-02-02 20:31:27

"""
from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = "0001_initial"
down_revision = None
branch_labels = None
depends_on = None

def upgrade() -> None:
    op.create_table(
        "groups",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("name", sa.String(length=20), nullable=False, unique=True),
    )
    op.create_table(
        "teachers",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("fullname", sa.String(length=120), nullable=False),
    )
    op.create_index("ix_teachers_fullname", "teachers", ["fullname"])

    op.create_table(
        "subjects",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("name", sa.String(length=120), nullable=False, unique=True),
        sa.Column("teacher_id", sa.Integer(), sa.ForeignKey("teachers.id", ondelete="SET NULL"), nullable=True),
    )
    op.create_index("ix_subjects_name", "subjects", ["name"])

    op.create_table(
        "students",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("fullname", sa.String(length=120), nullable=False),
        sa.Column("group_id", sa.Integer(), sa.ForeignKey("groups.id", ondelete="CASCADE"), nullable=False),
    )
    op.create_index("ix_students_fullname", "students", ["fullname"])

    op.create_table(
        "grades",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("grade", sa.SmallInteger(), nullable=False),
        sa.Column("date_received", sa.Date(), nullable=False),
        sa.Column("student_id", sa.Integer(), sa.ForeignKey("students.id", ondelete="CASCADE"), nullable=False),
        sa.Column("subject_id", sa.Integer(), sa.ForeignKey("subjects.id", ondelete="CASCADE"), nullable=False),
    )

def downgrade() -> None:
    op.drop_table("grades")
    op.drop_index("ix_students_fullname", table_name="students")
    op.drop_table("students")
    op.drop_index("ix_subjects_name", table_name="subjects")
    op.drop_table("subjects")
    op.drop_index("ix_teachers_fullname", table_name="teachers")
    op.drop_table("teachers")
    op.drop_table("groups")
