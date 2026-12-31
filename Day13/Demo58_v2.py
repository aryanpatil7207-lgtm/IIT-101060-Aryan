import operator
from typing import Annotated
from pydantic import BaseModel, Field
from langgraph.graph import StateGraph, START, END

class ChatState(BaseModel):
    messages: Annotated[list[str], operator.add] = []
    count: int = 0

def user(state: ChatState):
    print("user() called")
    return {"messages": ["Hi!"], "count": state.count+1}

def assistant(state: ChatState):
    print("assistant() called")
    return {"messages": ["Bye!"], "count": state.count+1}

def check_count(state: ChatState):
    if state.count < 10:
        return "continue"   
    else:
        return "stop"    

builder = StateGraph(ChatState)
builder.add_node(user)
builder.add_node(assistant)
builder.add_edge(START, "user")
builder.add_edge("user", "assistant")
builder.add_conditional_edges("assistant", check_count, {
    "continue": "user",
    "stop": END
})
graph = builder.compile()

result = graph.invoke(ChatState())
print("Result:", result)