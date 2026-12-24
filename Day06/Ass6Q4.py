
import streamlit as st
import requests
import os
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(
    page_title="Text File AI Assistant",
    page_icon="📄",
    layout="centered"
)

st.title("📄 Text File Question Answering")

st.write(
    "Upload a text file and ask questions based "
    "only on its information."
)

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"

MODEL = "openai/gpt-oss-20b"

def ask_groq(prompt):

    if not GROQ_API_KEY:
        raise ValueError("GROQ_API_KEY not found in .env")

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
    "Upload Text File",
    type=["txt"]
)

if uploaded_file:

    if uploaded_file.size >= 4096:

        st.error("File size must be below 4 KB.")

    else:
        context = uploaded_file.read().decode("utf-8")

        st.success("Text file uploaded successfully!")

        with st.expander("View Uploaded Text"):

            st.write(context)

        st.write("File Size:", uploaded_file.size, "bytes")

        st.divider()

        question = st.text_input(
            "Ask a question about the text"
        )

        if st.button("Get Answer"):

            if not question.strip():

                st.warning("Please enter your question.")

            else:

                prompt = f"""
You are a question-answering assistant.

Answer the user's question using ONLY the
provided context.

CONTEXT:
{context}

USER QUESTION:
{question}

STRICT RULES:
1. Use only the information in the context.
2. Do not use your external knowledge.
3. Do not make up any information.
4. If the answer is not available in the context,
   reply exactly:
   "The answer is not available in the provided text."
5. Give the answer in simple English.
"""

                try:

                    with st.spinner("Finding the answer..."):

                        answer = ask_groq(prompt)

                    st.subheader("🤖 Answer")

                    st.success(answer)

                except Exception as e:

                    st.error(f"Error: {str(e)}")

else:

    st.info("Please upload a text file to continue.")