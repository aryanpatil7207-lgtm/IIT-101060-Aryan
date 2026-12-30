
from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from langchain.tools import tool
from langchain.agents.middleware import wrap_model_call
import os
from dotenv import load_dotenv

load_dotenv()

students = {
    "101": {
        "name": "Aryan",
        "department": "CSE",
        "year": "TY",
        "marks": {
            "Python": 85,
            "DBMS": 78,
            "Java": 90,
            "CN": 65,
            "AI": 88
        }
    },
    "102": {
        "name": "pratik",
        "department": "CSE",
        "year": "TY",
        "marks": {
            "Python": 30,
            "DBMS": 45,
            "Java": 60,
            "CN": 25,
            "AI": 50
        }
    },
    "103": {
        "name": "Teerth",
        "department": "IT",
        "year": "TY",
        "marks": {
            "Python": 70,
            "DBMS": 75,
            "Java": 80,
            "CN": 72,
            "AI": 85
        }
    }
}

@tool
def search_student(roll_number: str) -> str:
    """Search student details using roll number."""

    print(f"search_student: {roll_number}")

    student = students.get(roll_number)

    if student is None:
        return "Student not found."

    return (
        f"Roll Number: {roll_number}, "
        f"Name: {student['name']}, "
        f"Department: {student['department']}, "
        f"Year: {student['year']}"
    )

@tool
def check_marks(roll_number: str) -> str:
    """Get subject-wise marks of a student using roll number."""

    print(f"check_marks: {roll_number}")

    student = students.get(roll_number)

    if student is None:
        return "Student not found."

    return str(student["marks"])

@tool
def calculate_percentage(roll_number: str) -> str:
    """Calculate student percentage based on marks."""

    print(f"calculate_percentage: {roll_number}")

    student = students.get(roll_number)

    if student is None:
        return "Student not found."

    marks = student["marks"]
    total = sum(marks.values())
    maximum = len(marks) * 100

    percentage = (total / maximum) * 100

    return (
        f"Total Marks: {total}/{maximum}, "
        f"Percentage: {percentage:.2f}%"
    )

@tool
def check_result(roll_number: str) -> str:
    """Check whether student is Pass or Fail.
    Passing marks are 35 in each subject.
    """

    print(f"check_result: {roll_number}")

    student = students.get(roll_number)

    if student is None:
        return "Student not found."

    marks = student["marks"]

    if all(mark >= 35 for mark in marks.values()):
        return "PASS"
    else:
        failed_subjects = [
            subject for subject, mark in marks.items()
            if mark < 35
        ]
        return f"FAIL. Failed subjects: {failed_subjects}"

@wrap_model_call
def logging_middleware(request, handler):

    print("\n========== LLM LOG ==========")
    print("Calling LLM...")
    print("Messages received:", len(request.messages))

    response = handler(request)

    print("LLM response received.")
    print("=============================\n")

    return response

llm = init_chat_model(
    "groq:openai/gpt-oss-20b",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0.0,
    max_tokens=4096
)

tools = [
    search_student,
    check_marks,
    calculate_percentage,
    check_result
]

agent = create_agent(
    model=llm,
    tools=tools,
    middleware=[logging_middleware],
    system_prompt="""
    You are a Student Assistant Agent.

    Help students with their academic information.

    Use the available tools whenever required.
    Always use the roll number to search student information.

    Never invent student details or marks.
    If a student is not found, inform the user.

    Passing marks are 35 in every subject.
    Give clear and short answers.
    """
)
conversation = []

while True:

    question = input("\nAsk Student Assistant: ")

    if question.lower() == "exit":
        break

    conversation.append({
        "role": "user",
        "content": question
    })

    result = agent.invoke({
        "messages": conversation
    })

    answer = result["messages"][-1]
    print("\nAnswer:", answer.content)

    print("\n====== MESSAGE HISTORY ======")

    for msg in result["messages"]:

        print("\nMessage Type:", type(msg).__name__)
        print("Content:", msg.content)

        if getattr(msg, "tool_calls", None):
            print("Tool Calls:", msg.tool_calls)

        if getattr(msg, "name", None):
            print("Tool Name:", msg.name)

    print("=============================")

    conversation = result["messages"]
    
