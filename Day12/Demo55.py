
from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class CustomerState(TypedDict):
    id: int
    name: str = ""
    greeting: str = ""

def get_customer(state: CustomerState):
    print(f"get_customer() called:", state['id'])
    if state['id'] == 1:
        return { "name": "Aryan" }
    if state['id'] == 2:
        return { "name": "Pratik" }
    if state['id'] == 3:
        return { "name": "Siddhant" }
    return { "name": "Unknown" }

def greet_customer(state: CustomerState):
    print(f"greet_customer() called:", state['id'])
    message = f"Hello, {state['name']}"
    return { "greeting": message }

builder = StateGraph(CustomerState)

builder.add_node(get_customer)
builder.add_node(greet_customer)

builder.add_edge(START, "get_customer")
builder.add_edge("get_customer", "greet_customer")
builder.add_edge("greet_customer", END)

graph = builder.compile()
cust_id = int(input("Enter customer id: "))
result = graph.invoke({"id": cust_id})
print("Result:\n", result)