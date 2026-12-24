import os 
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv

load_dotenv() 

llm = init_chat_model(
        "groq:openai/gpt-oss-20b", 
        api_key = os.getenv("GROQ_API_KEY"),
        temperature = 0.0,
        max_tokens = 4096
)
while True:
    question = input ("Ask anything:")
    if question == "exit":
        break
    answer = llm.invoke(question)
    print("Answer :",answer.content)

    