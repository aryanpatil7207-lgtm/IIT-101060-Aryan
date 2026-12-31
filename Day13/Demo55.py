
from langgraph.graph import StateGraph, START, END
from pydantic import BaseModel

class CustomerState(BaseModel):
    id: int
    name: str = None
    category: str = None
    greet: str = None

def get_customer(state: CustomerState):
    if state.id == 50:
        return { "name": "Aryan" }
    if state.id == 150:
        return { "name": "Pratik" }
    if state.id == 1:
        return { "name": "Siddhant" }
    return { "name": "Unknown" }

def get_category(state: CustomerState):
    if state.id < 100:
        return {"category": "premium"}
    return {"category": "regular"}

def greet_customer(state: CustomerState):
    return {"greet": f"Hello, {state.category} customer - {state.name}"}

builder = StateGraph(CustomerState)
builder.add_node(get_customer)
builder.add_node(get_category)
builder.add_node(greet_customer)

builder.add_edge(START, "get_customer")
builder.add_edge("get_customer", "get_category")
builder.add_edge("get_category", "greet_customer")
builder.add_edge("greet_customer", END)
graph = builder.compile()


cust_id = int(input("enter customer id: "))
result = graph.invoke(CustomerState(id=cust_id))
print("RESULT:", result)