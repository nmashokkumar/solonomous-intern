import os 
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
import psycopg2

load_dotenv()


database_url = os.getenv("DATABASE_URL")

engine = create_engine(database_url)

if __name__ == "__main__":
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))
        print(result.scalar())