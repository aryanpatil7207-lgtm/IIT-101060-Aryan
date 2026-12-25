from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from langchain.tools import tool
from langchain.agents.middleware import wrap_model_call
from dotenv import load_dotenv
import os

load_dotenv()

accounts = {
    "101": {
        "name":"Aryan",
        "balance":50000.0,
        "transcation":[]
    },
    "102": {
        "name":"Pratik",
        "balance":40000.0,
        "transcation":[]
    },
    "103": {
        "name":"Siddhant",
        "balance":30000.0,
        "transcation":[]
    },
}

@tool
def check_balance(account_number:str)-> str:
    """Check the current balance of bank account"""
    print(f"check_Balance: {account_number}")
    account=accounts.get(account_number)

    if account is None:
        return "Account Not Found"
    
    return(
        f"Account holder:{account['name']},"
        f"Available balance: Rs. {account['balance']:.2f}"
    )
@tool
def deposit_money(account_number:str ,amount:float) -> str:
    """Deposit Money into Bank Account."""
    print(f"deposit_money:{account_number} Rs. {amount}")
    account = accounts.get(account_number)

    if account is None:
        return "Account Not Found"
    if account <=0:
        return "Deposit amount must be greater than zero"

    account["balance"] += amount

    account["transaction"].append(
        f"Deposited Rs.{account:.2f}"
        )
    return (
        f"Deposit Successful. "
        f"New Balance : Rs.{account['balance']:.2f}"
           )

@tool
def withdraw_money(account_number: str, amount: float) -> str:
    """Withdraw money from a bank account."""

    print(f"withdraw_money: {account_number}, Rs. {amount}")

    account = accounts.get(account_number)

    if account is None:
        return "Account not found."

    if amount <= 0:
        return "Withdrawal amount must be greater than zero."

    if amount > account["balance"]:
        return "Insufficient balance."

    account["balance"] -= amount

    account["transactions"].append(
        f"Withdrawn Rs. {amount:.2f}"
    )

    return (
        f"Withdrawal successful. "
        f"Remaining Balance: Rs. {account['balance']:.2f}"
    )

@tool
def transaction_history(account_number:str, amount: float)->str:
    """Display the recent transaction history of an account """

    print(f"transaction_history:{account_number}")

    account = accounts.get(account_number)

    if account is None:
        return "Account Not Found."

    history = account["transaction"][-5]

    if not history:
        return "No transaction available"
    return "/n".join(history)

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
    check_balance,
    deposit_money,
    withdraw_money,
    transaction_history
]

agent = create_agent(
    model=llm,
    tools=tools,
    middleware=[logging_middleware],
    system_prompt="""
    You are a Banking Assistant Agent.

    Help users with banking operations.

    Use the available tools for checking balances,
    depositing money, withdrawing money and
    viewing transaction history.

    Always ask for account number if it is missing.

    Never invent account details or transaction results.
    Never claim that a transaction succeeded unless
    the corresponding tool confirms it.

    Give short and clear answers.
    """
)

conversation =[]

while True:

    question = input("\nAsk Banking Assistant: ")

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
