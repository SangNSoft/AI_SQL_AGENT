class SQLAgent:
    def __init__(self, sql_generator, db, validator):
        self.sql_generator = sql_generator
        self.db = db
        self.validator = validator

    def run(self, question: str):
        # 1. Generate SQL
        sql = self.sql_generator.generate(question)

        # 2. Validate SQL (raises error if unsafe)
        self.validator.validate(sql)

        # 3. Run SQL
        result = self.db.run_query(sql)

        # 4. Create summary prompt
        summary_prompt = f"""
You are a business analyst.

Summarize the following SQL result in simple language:

Question: {question}

SQL Result:
{result.head(10).to_string(index=False)}
"""

        # 5. Generate summary using your LLM
        summary = self.sql_generator.llm.ask(summary_prompt)

        # 6. Return everything
        return {
            "sql": sql,
            "result": result.to_string(index=False),
            "summary": summary
        }