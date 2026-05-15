from sqlalchemy import create_engine
import pandas as pd

class Database:
    def __init__(self, conn_str: str):
        self.engine = create_engine(conn_str)

    def run_query(self, sql: str):
        return pd.read_sql(sql, self.engine)