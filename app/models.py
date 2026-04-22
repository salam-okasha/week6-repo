from sqlalchemy import MetaData, Table, Column, Integer, String, Float, Text, Boolean, DateTime, ForeignKey
from datetime import datetime

metadata = MetaData()


users = Table(
    "users",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("username", String(100), unique=True, nullable=False),
    Column("email", String(120), unique=True, nullable=False),
    Column("password_hash", String(255), nullable=False),
    Column("created_at", DateTime, default=datetime.utcnow),
    Column("last_login", DateTime),
)


analysis_history = Table(
    "analysis_history",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("user_id", Integer, ForeignKey("users.id")),
    Column("input_text", Text, nullable=False),
    Column("sentiment_label", String(20)),
    Column("confidence_score", Float),
    Column("analysis_timestamp", DateTime, default=datetime.utcnow),
)



model_performance = Table(
    "model_performance",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("model_version", String(50)),
    Column("accuracy", Float),
    Column("f1_score", Float),
    Column("training_date", DateTime),
    Column("is_active", Boolean, default=False),
)

