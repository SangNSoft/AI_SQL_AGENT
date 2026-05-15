class SQLGenerator:
    def __init__(self, llm):
        self.llm = llm

    def generate(self, question: str) -> str:

        prompt = f"""
You are a PostgreSQL expert.

Convert the user request into ONLY ONE SQL query.

STRICT RULES:
- Output ONLY SQL
- No explanations
- No markdown
- No comments
- Only SELECT queries
- Limit results to 10 rows
- Table name: sales_data

User request:
{question}
"""

        sql = self.llm.ask(prompt)

        # cleanup (important for Gemini extra text cases)
        sql = sql.replace("```sql", "").replace("```", "")
        return sql.strip()