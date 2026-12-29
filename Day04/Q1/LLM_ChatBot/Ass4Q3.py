
import os
import requests
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(
    page_title="LLM Chatbot",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 LLM Chatbot")
st.write("Chat with AI using Groq or Ollama.")

st.sidebar.title("Settings")

provider = st.sidebar.radio(
    "Select LLM Provider:",
    ["Groq", "Ollama"]
)

if provider == "Groq":
    model = "openai/gpt-oss-20b"
else:
    model = "llama3"

st.sidebar.write("Selected Provider:", provider)
st.sidebar.write("Selected Model:", model)

def get_groq_response(question):

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        return "Error: GROQ_API_KEY not found in .env file."

    url = "https://api.groq.com/openai/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    data = {
        "model": model,
        "messages": [
            {
                "role": "user",
                "content": question
            }
        ],
        "temperature": 0.7
    }

    try:
        response = requests.post(
            url,
            headers=headers,
            json=data,
            timeout=120
        )

        response.raise_for_status()

        result = response.json()

        return result["choices"][0]["message"]["content"]

    except requests.exceptions.RequestException as e:
        return f"Groq API Error: {e}"

def get_ollama_response(question):

    url = "http://localhost:11434/api/chat"

    data = {
        "model": "llama3",
        "messages": [
            {
                "role": "user",
                "content": question
            }
        ],
        "stream": False
    }

    try:
        response = requests.post(
            url,
            json=data,
            timeout=300
        )

        response.raise_for_status()

        result = response.json()

        return result["message"]["content"]

    except requests.exceptions.RequestException as e:
        return f"Ollama Error: {e}"

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

question = st.chat_input("Ask anything...")

if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner(f"Getting response from {provider}..."):

            if provider == "Groq":
                answer = get_groq_response(question)

            else:
                answer = get_ollama_response(question)

            st.markdown(answer)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

if st.sidebar.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()
