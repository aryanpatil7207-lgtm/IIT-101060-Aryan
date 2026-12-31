from pydantic import BaseModel, Field
from langgraph.graph import StateGraph, START, END

class ChatState(BaseModel):
    message: str = ""
    count: int = 0

def user(state: ChatState):
    print("user() called")
    return {"message": "Hi!", "count": state.count+1}

def assistant(state: ChatState):
    print("assistant() called")
    return {"message": "Bye!", "count": state.count+1}

def check_count(state: ChatState):
    if state.count < 10:
        return "user"
    else:
        return END      

builder = StateGraph(ChatState)
builder.add_node(user)
builder.add_node(assistant)
builder.add_edge(START, "user")
builder.add_edge("user", "assistant")
builder.add_conditional_edges("assistant", check_count)
graph = builder.compile()
graph.get_graph().draw_mermaid_png(output_file_path="demo58_v1.png")
result = graph.invoke(ChatState())
print("Result:", result)