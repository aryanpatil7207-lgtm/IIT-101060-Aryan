
from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from langchain.agents.middleware import wrap_model_call
from langchain.tools import tool
import os
from dotenv import load_dotenv

load_dotenv()


@wrap_model_call
def logging_llm_middleware(request, handler):
    print("Calling LLM...") 
    response = handler(request) 
    print("Called LLM...") 
    return response

@wrap_model_call
def context_limiting_middleware(request, handler):
    request["messages"] = request["messages"][-5:] 
    print(f"LLM responded - num of messages = {len(response["messsages"])}")
    response = handler(request) 
    return response

llm = init_chat_model(
        "groq:openai/gpt-oss-20b", 
        api_key = os.getenv("GROQ_API_KEY"),
        temperature = 0.0
    )

agent = create_agent(
            model=llm, 
            tools=[], 
            middleware=[
                logging_llm_middleware,
                context_limiting_middleware
            ],
            system_prompt="""
                You are helpful assistant.
                Answer the user question in short.
            """
        )
conversation = []
while True:
    question = input("\nAsk anything: ")
    if question == "exit":
        break
    conversation.append({"role": "human", "content": question})
    result = agent.invoke({
        "messages": conversation
    })
    answer = result["messages"][-1]
    print("Answer:", answer.content)
    conversation = result["messages"]