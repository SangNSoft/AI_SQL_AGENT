class SQLGenerator:
    def __init__(self, llm):
        self.llm = llm

    def generate(self, question: str) -> str:

        prompt = f"""
You are a PostgreSQL expert.

Convert the user request into ONLY ONE SQL query.

STRICT RULES:
- You MUST ONLY use columns from the schema below
- DO NOT guess, assume, or invent any column names
- If unsure, return an empty query
- Output ONLY SQL
- No explanations
- No markdown
- No comments
- Only SELECT queries
 
SCHEMA:
Table: sales_data
Columns:
- customer_id (integer)
- revenue (numeric)

User request:
{question}
"""

        sql = self.llm.ask(prompt)

        # cleanup (important for Gemini extra text cases)
        sql = sql.replace("```sql", "").replace("```", "")
        return sql.strip()