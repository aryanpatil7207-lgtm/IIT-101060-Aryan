
import os
from dotenv import load_dotenv
from langchain.embeddings import init_embeddings
from langchain.chat_models import init_chat_model
import chromadb
from dotenv import load_dotenv
load_dotenv()

load_dotenv()

llm = init_chat_model(
    model="google_genai:gemini-3.5-flash-lite",
    api_key=os.getenv("GEMINI_API_KEY")
)

emb_model = init_embeddings(
    model="google_genai:gemini-embedding-2",
    api_key=os.getenv("GEMINI_API_KEY")
)

VECDB_PATH = "./knowledge_base"

db = chromadb.PersistentClient(VECDB_PATH)

VECDB_COLLECTION = "resumes"

collection = db.get_or_create_collection(VECDB_COLLECTION)

while True:

    question = input("Enter your query/job description: ")

    if question.lower() == "exit":
        break

    question_emb_vector = emb_model.embed_query(question)

    results = collection.query(
        query_embeddings=[question_emb_vector],
        n_results=3
    )

    candidates = ""

    for i in range(len(results["ids"][0])):

        candidates += f"""
        Resume ID: {results["ids"][0][i]}
        Resume Details: {results["documents"][0][i]}
        """
    prompt = f"""
    You are an HR expert in Information Technology.

    Select the best candidates based on the given job description
    and available candidate resumes.

    Display:
    1. Resume ID or candidate name.
    2. Relevant technical skills.
    3. Relevant experience.
    4. Why the candidate is suitable.

    Use only the provided resume information.
    Do not invent candidate qualifications.

    Job Description:
    {question}

    Available Resumes:
    {candidates}
    """
    answer = llm.invoke(prompt)

    print("\nBest Candidates:")
    print(answer.content)
    print("-" * 50)
