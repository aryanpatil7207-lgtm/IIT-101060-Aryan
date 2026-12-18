
import requests
import os
import time
from dotenv import load_dotenv

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(BASE_DIR, ".env"))

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = "openai/gpt-oss-20b"

OLLAMA_URL = "http://localhost:11434/api/chat"
OLLAMA_MODEL = "llama3.2:3b"

prompt = input("Enter your prompt: ")

if not GROQ_API_KEY:
    print("ERROR: Groq API key not found in .env file")
    exit()

groq_answer = None
groq_time = None

print("\nConnecting to Groq...")

groq_body = {
    "model": GROQ_MODEL,
    "messages": [
        {
            "role": "user",
            "content": prompt
        }
    ]
}

groq_headers = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {GROQ_API_KEY}"
}

try:
    start_time = time.perf_counter()

    groq_response = requests.post(
        GROQ_URL,
        json=groq_body,
        headers=groq_headers,
        timeout=120
    )

    groq_response.raise_for_status()

    groq_result = groq_response.json()

    groq_answer = groq_result["choices"][0]["message"]["content"]

    groq_time = time.perf_counter() - start_time

    print("\n========== GROQ RESPONSE ==========")
    print(groq_answer)
    print("Groq Time:", round(groq_time, 3), "seconds")

except requests.exceptions.RequestException as err:
    print("GROQ ERROR:", err)

ollama_answer = None
ollama_time = None

print("\nConnecting to Ollama...")

ollama_body = {
    "model": OLLAMA_MODEL,
    "messages": [
        {
            "role": "user",
            "content": prompt
        }
    ],
    "stream": False
}

try:
    start_time = time.perf_counter()

    ollama_response = requests.post(
        OLLAMA_URL,
        json=ollama_body,
        timeout=300
    )

    ollama_response.raise_for_status()

    ollama_result = ollama_response.json()

    ollama_answer = ollama_result["message"]["content"]

    ollama_time = time.perf_counter() - start_time

    print("\n========== OLLAMA RESPONSE ==========")
    print(ollama_answer)
    print("Ollama Time:", round(ollama_time, 3), "seconds")

except requests.exceptions.ConnectionError:
    print("OLLAMA ERROR: Is Ollama running on your Mac?")

except requests.exceptions.RequestException as err:
    print("OLLAMA ERROR:", err)

print("\n========== PERFORMANCE COMPARISON ==========")

if groq_time is not None:
    print("Groq Response Time:", round(groq_time, 3), "seconds")
else:
    print("Groq Response Time: Failed")

if ollama_time is not None:
    print("Ollama Response Time:", round(ollama_time, 3), "seconds")
else:
    print("Ollama Response Time: Failed")

if groq_time is not None and ollama_time is not None:

    print("\n========== FINAL RESULT ==========")

    if groq_time < ollama_time:
        print("Groq is faster by",
              round(ollama_time - groq_time, 3), "seconds")

    elif ollama_time < groq_time:
        print("Ollama is faster by",
              round(groq_time - ollama_time, 3), "seconds")

    else:
        print("Both have almost the same response time.")

print("\nComparison completed!")
