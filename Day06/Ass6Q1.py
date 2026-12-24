import streamlit as st
import requests
import os
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖",
    layout="wide"
)

if "messages" not in st.session_state:
    st.session_state.messages = []

st.sidebar.title("🤖 AI Chatbot Settings")

provider = st.sidebar.selectbox(
    "Select LLM Provider",
    ["Groq", "Ollama", "LM Studio"]
)

if provider == "Groq":

    LLM_URL = "https://api.groq.com/openai/v1/chat/completions"

    LLM_API_KEY = os.getenv("GROQ_API_KEY")

    LLM = st.sidebar.text_input(
        "Model Name",
        value="openai/gpt-oss-20b"
    )

elif provider == "Ollama":

    LLM_URL = "http://127.0.0.1:11434/v1/chat/completions"

    LLM_API_KEY = "ollama"

    LLM = st.sidebar.text_input(
        "Model Name",
        value="deepseek-r1:1.5b"
    )

else:

    LLM_URL = "http://127.0.0.1:1234/v1/chat/completions"

    LLM_API_KEY = "lm-studio"

    LLM = st.sidebar.text_input(
        "Model Name",
        value="local-model"
    )

st.sidebar.divider()

st.sidebar.subheader("📊 Chat History")

total_messages = len(st.session_state.messages)

total_questions = sum(
    1 for m in st.session_state.messages
    if m["role"] == "user"
)

total_responses = sum(
    1 for m in st.session_state.messages
    if m["role"] == "assistant"
)

st.sidebar.write(f"Total Messages: {total_messages}")
st.sidebar.write(f"Total Questions: {total_questions}")
st.sidebar.write(f"Total Responses: {total_responses}")

if st.sidebar.button("🗑️ Clear Chat", use_container_width=True):
    st.session_state.messages = []
    st.rerun()

st.sidebar.caption(
    "Chat history is maintained during this session."
)

st.title("🤖 AI Chatbot")

st.caption(f"Selected Provider: {provider}")

st.divider()

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

question = st.chat_input("Ask any question...")

if question:

    with st.chat_message("user"):
        st.markdown(question)

    req_body = {
        "model": LLM,
        "messages": st.session_state.messages + [
            {
                "role": "user",
                "content": question
            }
        ],
        "temperature": 0.7
    }

    req_headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {LLM_API_KEY}"
    }

    try:

        if provider == "Groq" and not LLM_API_KEY:
            raise ValueError(
                "GROQ_API_KEY not found. Check your .env file."
            )

        with st.chat_message("assistant"):

            with st.spinner("Generating response..."):

                response = requests.post(
                    LLM_URL,
                    json=req_body,
                    headers=req_headers,
                    timeout=120
                )

                response.raise_for_status()

                result = response.json()

                answer = result["choices"][0]["message"]["content"]

                if not answer:
                    raise ValueError("Empty response received.")

                st.markdown(answer)

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

    except requests.exceptions.ConnectionError:

        st.error(
            f"Cannot connect to {provider}. "
            "Please check whether the server is running."
        )

    except requests.exceptions.Timeout:

        st.error("Request timed out. Please try again.")

    except requests.exceptions.HTTPError:

        st.error(f"API Error: {response.status_code}")

        try:
            st.error(response.json())
        except Exception:
            st.error(response.text)

    except Exception as e:

        st.error(f"ERROR: {str(e)}")