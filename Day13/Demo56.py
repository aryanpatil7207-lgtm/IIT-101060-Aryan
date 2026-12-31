from langgraph.graph import StateGraph, START, END
from pydantic import BaseModel, Field

class StudentState(BaseModel):
    roll: int
    maths: int | float
    science: int | float
    english: int | float
    name: str = ""             
    total: int | float = 0 
    percentage: float = 0.0   
    grade: str | None = None    

def get_student_name(state: StudentState):
    if state.roll == 1:
        return {"name": "Aryan"}
    if state.roll == 2:
        return {"name": "Pratik"}
    if state.roll == 3:
        return {"name": "Siddhant"}
    return {"name": "Unknown"}

def calculate_result(state: StudentState):
    total = state.maths + state.english + state.science
    percentage = 100 * total / 300
    return {"total": total, "percentage": percentage}

def generate_grade(state: StudentState):
    if state.percentage >= 80:
        return {"grade": "A"}
    if state.percentage >= 70:
        return {"grade": "B"}
    if state.percentage >= 60:
        return {"grade": "C"}
    if state.percentage >= 50:
        return {"grade": "D"}
    return {"grade": "F"}

builder = StateGraph(StudentState)
builder.add_node(get_student_name)
builder.add_node(calculate_result)
builder.add_node(generate_grade)
builder.add_edge(START, "get_student_name")
builder.add_edge("get_student_name", "calculate_result")
builder.add_edge("calculate_result", "generate_grade")
builder.add_edge("generate_grade", END)
graph = builder.compile()

roll = int(input("Enter student roll: "))
eng = int(input("Enter English marks: "))
maths = int(input("Enter Maths marks: "))
science = int(input("Enter Science marks: "))

result = graph.invoke(StudentState(roll=roll, english=eng, maths=maths, science=science))
print("Total Marks:", result["total"])
print("Percentage:", result["percentage"])
print("Grade:", result["grade"])