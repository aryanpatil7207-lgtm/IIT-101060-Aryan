import streamlit as st
import pandas as pd
import requests
import os
from dotenv import load_dotenv
from pandasql import sqldf

load_dotenv()

st.set_page_config(
    page_title="CSV Chat with AI",
    page_icon="📊",
    layout="wide"
)

st.title(" CSV Chat with AI")
st.write("Upload a CSV file and ask questions using natural language.")

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
MODEL = "openai/gpt-oss-20b"

def ask_groq(prompt):

    if not GROQ_API_KEY:
        raise ValueError("GROQ_API_KEY not found in .env file.")

    response = requests.post(
        GROQ_URL,
        headers={
            "Authorization": f"Bearer {GROQ_API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": MODEL,
            "messages": [
                {"role": "user", "content": prompt}
            ],
            "temperature": 0
        },
        timeout=120
    )

    response.raise_for_status()

    return response.json()["choices"][0]["message"]["content"]


uploaded_file = st.file_uploader(
    "Upload CSV File",
    type=["csv"]
)

if uploaded_file:

    df = pd.read_csv(uploaded_file)

    st.success("CSV uploaded successfully!")

    st.subheader("CSV Data")
    st.dataframe(df)

    st.subheader("CSV Schema")

    schema = pd.DataFrame({
        "Column Name": df.columns,
        "Data Type": df.dtypes.astype(str).values,
        "Null Values": df.isnull().sum().values
    })

    st.dataframe(schema)

    st.write("Total Rows:", len(df))
    st.write("Total Columns:", len(df.columns))

    st.divider()

    question = st.text_input(
        "Ask a question about your CSV data"
    )

    if st.button("Generate SQL and Execute"):

        if not question:
            st.warning("Please enter a question.")

        else:

            try:

                sql_prompt = f"""
You are an expert SQL developer.

Convert the user's question into a SQLite SELECT query.

The pandas DataFrame is named df.

Available columns:
{list(df.columns)}

Data types:
{df.dtypes.to_dict()}

User Question:
{question}

Rules:
1. Generate only a SELECT query.
2. Use df as the table name.
3. Use only available columns.
4. Do not generate INSERT, UPDATE, DELETE or DROP.
5. Return SQL query only.
"""

                with st.spinner("Generating SQL query..."):

                    sql_query = ask_groq(sql_prompt)

                sql_query = (
                    sql_query.replace("```sql", "")
                    .replace("```", "")
                    .strip()
                )

                st.subheader("Generated SQL Query")
                st.code(sql_query, language="sql")

                if not sql_query.lower().startswith("select"):
                    raise ValueError("Only SELECT queries are allowed.")

                with st.spinner("Executing SQL query..."):

                    result = sqldf(
                        sql_query,
                        {"df": df}
                    )

                st.subheader("SQL Query Result")
                st.dataframe(result)

                explanation_prompt = f"""
Explain the following SQL result in simple English.

User Question:
{question}

SQL Query:
{sql_query}

Result:
{result.to_string(index=False)}

Explain the answer clearly and briefly.
Do not invent any information.
"""

                with st.spinner("Explaining result..."):

                    explanation = ask_groq(explanation_prompt)

                st.subheader("AI Explanation")
                st.write(explanation)

            except Exception as e:

                st.error(f"Error: {str(e)}")

else:

    st.info("Please upload a CSV file to continue.")