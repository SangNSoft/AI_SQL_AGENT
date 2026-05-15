from sqlalchemy import create_engine
import pandas as pd
import os
from dotenv import load_dotenv

load_dotenv()

db = os.getenv("DB_CONN")
if not db:
    raise ValueError("DB_CONN environment variable is not set")


class Database:
    def __init__(self):
        self.engine = create_engine(db, pool_pre_ping=True)

    def run_query(self, sql: str):
        try:
            return pd.read_sql(sql, self.engine)
        except Exception as e:
            raise RuntimeError(f"Query failed: {e}")