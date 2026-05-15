from google import genai
from test_db import Database
import os
from dotenv import load_dotenv
load_dotenv()
# AI
apikey =os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=apikey)
db = Database()

# ---------- CLEAN SQL ----------
def clean_sql(text: str):
    return text.replace("```sql", "").replace("```", "").strip()


# ---------- AI SQL GENERATOR ----------
def ask_ai(question):
    prompt = f"""
You are a PostgreSQL expert.

IMPORTANT SCHEMA:
Table: sales_data
Columns:
- customer_id (integer)
- revenue (numeric)

RULES:
- Use ONLY these columns
- Never invent column names
- Only SELECT queries
- No explanation
- No markdown

Question:
{question}
"""

    response = client.models.generate_content(
        model="models/gemini-2.5-flash",
        contents=prompt
    )

    return clean_sql(response.text)


# ---------- MAIN LOOP ----------
while True:
    q = input("\nAsk: ")

    if q.lower() in ["exit", "quit"]:
        break

    # 1. Generate SQL
    sql = ask_ai(q)

    print("\nSQL:\n", sql)

    try:
   # 2. Run SQL
        result = db.run_query(sql)
        print("\n📊 RESULT TABLE:\n")
        print(result.to_string(index=False))

 # 3. AI Summary
        summary_prompt = f"""
        Summarize this SQL result for a business user:

        {result.head(10).to_string(index=False)}
        """

        summary = client.models.generate_content(
            model="models/gemini-2.5-flash",
            contents=summary_prompt
        )

        print("\n🧠 SUMMARY:\n", summary.text)

    except Exception as e:
        print("DB ERROR:", e)