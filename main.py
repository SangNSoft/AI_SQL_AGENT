import os
from dotenv import load_dotenv

from infrastructure.gemini_client import GeminiClient
from infrastructure.sql_generator import SQLGenerator
from infrastructure.db import Database
from domain.sql_validator import SQLValidator
from application.agent import SQLAgent

load_dotenv()

# AI
llm = GeminiClient(os.getenv("GEMINI_API_KEY"))

# SQL generator
sql_gen = SQLGenerator(llm)

# DB
db = Database(os.getenv("DB_CONN"))

# validator
validator = SQLValidator()

# agent
agent = SQLAgent(sql_gen, db, validator)

while True:
    q = input("\nAsk: ")

    if q.lower() in ["exit", "quit"]:
        break

    try:
        result = agent.run(q)

        print("\nSQL:\n", result["sql"])
        print("\nRESULT:\n", result["summary"])

    except Exception as e:
        print("ERROR:", e)