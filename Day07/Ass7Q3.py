

from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from langchain.tools import tool
from langchain.agents.middleware import wrap_model_call
from dotenv import load_dotenv
import os

load_dotenv()
books = {
    "python programming": {
        "title": "Python Programming",
        "author": "Mark Lutz",
        "available": 3
    },
    "artificial intelligence": {
        "title": "Artificial Intelligence",
        "author": "Stuart Russell",
        "available": 2
    },
    "database management system": {
        "title": "Database Management System",
        "author": "Raghu Ramakrishnan",
        "available": 0
    },
    "computer networks": {
        "title": "Computer Networks",
        "author": "Andrew S. Tanenbaum",
        "available": 4
    }
}
issued_books = {}

@tool
def search_book(title: str) -> str:
    """Search a book using its title."""

    print(f"search_book: {title}")

    book = books.get(title.lower())

    if book is None:
        return "Book not found."

    return (
        f"Title: {book['title']}, "
        f"Author: {book['author']}, "
        f"Available Copies: {book['available']}"
    )

@tool
def check_availability(title: str) -> str:
    """Check whether a book is available in the library."""

    print(f"check_availability: {title}")

    book = books.get(title.lower())

    if book is None:
        return "Book not found."

    if book["available"] > 0:
        return f"Book is available. Copies: {book['available']}"

    return "Book is currently not available."

@tool
def issue_book(title: str, roll_number: str) -> str:
    """Issue an available book to a student using roll number."""

    print(f"issue_book: {title}, {roll_number}")

    book = books.get(title.lower())

    if book is None:
        return "Book not found."

    if not roll_number.strip():
        return "Valid roll number is required."

    if book["available"] <= 0:
        return "Cannot issue. Book is not available."
    
    if roll_number not in issued_books:
        issued_books[roll_number] = []

    for issued in issued_books[roll_number]:
        if issued == title.lower():
            return "This student has already issued this book."

    book["available"] -= 1

    issued_books[roll_number].append(title.lower())

    return (
        f"Book '{book['title']}' issued successfully "
        f"to student {roll_number}."
    )

@tool
def return_book(title: str, roll_number: str) -> str:
    """Return an issued book using book title and student roll number."""

    print(f"return_book: {title}, {roll_number}")

    book = books.get(title.lower())

    if book is None:
        return "Book not found."

    if roll_number not in issued_books:
        return "No issued books found for this student."

    if title.lower() not in issued_books[roll_number]:
        return "This student has not issued this book."

    issued_books[roll_number].remove(title.lower())

    book["available"] += 1

    return (
        f"Book '{book['title']}' returned successfully "
        f"by student {roll_number}."
    )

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
    search_book,
    check_availability,
    issue_book,
    return_book
]
agent = create_agent(
    model=llm,
    tools=tools,
    middleware=[logging_middleware],
    system_prompt="""
    You are a Library Assistant Agent.

    Help students with library operations.

    Use the available tools to search books,
    check availability, issue books and return books.

    Always ask for roll number when issuing
    or returning a book.

    Never issue an unavailable book.

    Never claim that a book was issued or returned
    unless the corresponding tool confirms it.

    Never invent book information.
    Give short and clear answers.
    """
)
conversation = []

while True:

    question = input("\nAsk Library Assistant: ")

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
