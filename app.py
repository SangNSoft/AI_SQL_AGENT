import streamlit as st
from google import genai
from test_db import Database
import os
from dotenv import load_dotenv
load_dotenv()
# AI
apikey =os.getenv("GEMINI_API_KEY")
# ---------- SETUP ----------
client = genai.Client(api_key=apikey)
db = Database()


def clean_sql(text: str):
    return text.replace("```sql", "").replace("```", "").strip()


def ask_ai(question):
    prompt = f"""
You are a PostgreSQL expert.

IMPORTANT SCHEMA:
Table: sales_data
Columns:
- customer_id (integer)
- revenue (numeric)

RULES:
- Only SELECT queries
- No explanation
- No markdown
- Limit to 10 rows

Question:
{question}
"""

    response = client.models.generate_content(
        model="models/gemini-2.5-flash",
        contents=prompt
    )

    return clean_sql(response.text)


# ---------- STREAMLIT UI ----------
st.title("🧠 AI SQL Agent (PostgreSQL)")

question = st.text_input("Ask your data question")

if st.button("Run AI Query"):

    if question:

        # 1. Generate SQL
        sql = ask_ai(question)

        st.subheader("🧾 Generated SQL")
        st.code(sql, language="sql")

        try:
            # 2. Run SQL
            result = db.run_query(sql)

            st.subheader("📊 Result Table")
            st.dataframe(result)

            # 3. AI Summary
            summary_prompt = f"""
Summarize this for business users:

{result.head(10).to_string(index=False)}
"""

            summary = client.models.generate_content(
                model="models/gemini-2.5-flash",
                contents=summary_prompt
            )

            st.subheader("🧠 AI Summary")
            st.write(summary.text)

        except Exception as e:
            st.error(f"DB Error: {e}")

    else:
        st.warning("Please enter a question")