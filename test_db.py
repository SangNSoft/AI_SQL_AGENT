from sqlalchemy import create_engine
import pandas as pd

class Database:
    def __init__(self):
        # UPDATE YOUR PASSWORD HERE
        self.engine = create_engine(
            "postgresql+psycopg2://postgres:123@localhost:5432/ai-test"
        )

    def run_query(self, sql: str):
        return pd.read_sql(sql, self.engine)