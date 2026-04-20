from sqlalchemy import create_engine
from app.models import metadata

DATABASE_URL = "postgresql://postgres:123456@localhost:5432/db1_db"

engine = create_engine(DATABASE_URL, echo=True)





