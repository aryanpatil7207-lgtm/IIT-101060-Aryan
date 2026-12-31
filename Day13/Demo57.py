from pydantic import BaseModel, Field
from langgraph.graph import StateGraph, START, END

class LoanState(BaseModel):
    name: str
    amount: int|float
    credit_score: int|float
    decision: str | None = None
    remarks: str | None = None 

def approve_loan(state: LoanState):
    return {"decision": "approved", "remarks": "aiya aapka intezaar tha"}

def reject_loan(state: LoanState):
    return {"decision": "rejected", "remarks": "pehli fursat me nikal"}

def manual_review(state: LoanState):
    return {"decision": "review", "remarks": "ruko jara sabar karo"}

def route_loan_appln(state: LoanState):
    if state.credit_score >= 750:
        return "approve"
    if state.credit_score >= 650:
        return "review"
    return "reject"

builder = StateGraph(LoanState)

builder.add_node(approve_loan)
builder.add_node(manual_review)
builder.add_node(reject_loan)

builder.add_edge("approve_loan", END)
builder.add_edge("manual_review", END)
builder.add_edge("reject_loan", END)
builder.add_conditional_edges(START, route_loan_appln, {
    "approve": "approve_loan",
    "review": "manual_review",
    "reject": "reject_loan"
})
graph = builder.compile()

name = input("enter name: ")
loan_amt = float(input("enter loan amount: "))
credit = float(input("enter credit score: "))
result = graph.invoke(LoanState(name=name, amount=loan_amt, credit_score=credit))
print("Loan status:", result["decision"])
print("Remark:", result["remarks"])