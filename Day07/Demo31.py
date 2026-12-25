from langchain.chat_models import init_chat_model
from langchain.tools import tool
from langchain.agents import create_agent
import os
from dotenv import load_dotenv

load_dotenv()

llm = init_chat_model(
        "groq:openai/gpt-oss-20b",
        api_key = os.getenv("GROQ_API_KEY"),
        temperature = 0.0
)
agent = create_agent(
            model=llm,
            tools =[],
            system_prompt ="""
                You are helpful assistant.
                Answer the user question in short.
            """ 
)
conversation = []
while True:
    question = input("Ask Anything : ")
    if question == "exit":
        break

    conversation.append({"role": "human","content":question })
    result = agent.nvoke({
        "messages": conversation 
    })
    answer = result["messages"][-1]
    print("Answer:",answer.content)
    conversation = result["messages"]
    
