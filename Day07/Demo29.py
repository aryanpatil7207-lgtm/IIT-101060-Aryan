from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from langchain.tools import tool
import os
from dotenv import load_dotenv

load_dotenv()

@tool
def calculator(expression: str) -> str:
    "This tool solve arithmetic expression with operators like +, -, *, /, etc"
    result:str = eval(expression)
    print(f"calculator: {expression} = {result}")
    return result

llm = init_chat_model(
        "groq:openai/gpt-oss-20b", 
        api_key = os.getenv("GROQ_API_KEY"),
        temperature = 0.0
    )
tools = [ calculator ]

agent = create_agent(
            model=llm, 
            tools=tools, 
            system_prompt="""
                You are helpful assistant.
                Answer the user question in short.
                If suitable, prefer using available tools to answer the question.
            """
        )

while True:
    question = input("Ask anything: ")
    if question == "exit":
        break
    result = agent.invoke({
        "messages": [
            {"role": "user", "content": question}
        ]
    })
    answer = result["messages"][-1]
    print("Answer:", answer.content)