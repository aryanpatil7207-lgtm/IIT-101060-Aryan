# Agent with Tools
import os
from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from langchain.tools import tool
from datetime import datetime
from langchain_tavily import TavilySearch
from dotenv import load_dotenv
from langchain.agents.middleware import wrap_tool_call

load_dotenv()

@wrap_tool_call
def log_tool_usage(req, handler):
    tool_name = req.tool_call["name"]
    tool_args = req.tool_call["args"]
    print(f"\n--- calling tool '{tool_name}' with args {tool_args}")
    res = handler(req)
    print(f"--- tool '{tool_name}' result: {res.content}")
    return res

@tool
def current_date_time() -> str:
    """
    This tool returns current date time in "dd-MM-yyyy hh:mm:ss" format.
    """
    return datetime.now().strftime("%d-%m-%Y %H:%M:%S")

# TavilySearch class is inherited from BaseTool class,
#   so its object is by default a tool (no need of @tool)
web_search = TavilySearch(max_results=5, topic="general")

llm = init_chat_model("groq:qwen/qwen3.8-27b", 
                      api_key = os.getenv("GROQ_API_KEY"),
                      temperature=0.0)
agent = create_agent(llm,
             tools=[current_date_time, web_search],
             middleware=[log_tool_usage],
             system_prompt="""
                You are an intelligent web search assistant.
                Use appropriate tool from the available tools to answer the user question.

                1. Use 'current_date_time' tool to find the current date and time.
                2. Use 'web_search' tool to search the internet.
                3. Summarize retrieved information.
                4. Include the source URLs in your answer, if available.
                5. Do not use your internal knowledge to answer the user question.
                6. If you can't find the answer, just say 'I dont know'.
            """)
while True:
    question = input("\nAsk Anything: ")
    if question == "exit":
        break
    result = agent.invoke({
        "messages": {
            "role": "user",
            "content": question
        }
    })
    answer = result["messages"][-1].content
    print(f"Answer: {answer}")