from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

DATABASE_URL = "postgresql+psycopg2://postgres:vanto@localhost:5432/intern_management"

engine = create_engine(DATABASE_URL, echo=True)

session_local = sessionmaker(bind=engine)


class Base(DeclarativeBase):
    pass

def get_db():
    db = session_local()

    try:
        yield db
    finally:
        db.close()