import os
from langchain.embeddings import init_embeddings
from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from langchain.tools import tool
import chromadb
from dotenv import load_dotenv
import json

load_dotenv()

# llm = init_chat_model(
#     model="google_genai:gemini-3.5-flash",
#     api_key=os.getenv("GEMINI_API_KEY"),
#     temperature=0
# )
llm = init_chat_model(
    model="groq:qwen/qwen3.8-27b",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0
)

emb_model = init_embeddings(
    model="google_genai:gemini-embedding-2",
    api_key=os.getenv("GEMINI_API_KEY")
)

VECDB_PATH = "./knowledge_base"
db = chromadb.PersistentClient(VECDB_PATH)
VECDB_COLLECTION = "resumes"
collection = db.get_or_create_collection(VECDB_COLLECTION)

@tool
def retrieve_resumes(question: str, n_records: int = 3) -> str:
    """
    This tool retrieves resumes matching the given question or job description.
    By default it returns top 3 matching resumes in JSON format.
    """
    print(f"retrieve_resumes() called with question {question}")
    question_emb_vector = emb_model.embed_query(question)
    results = collection.query(query_embeddings=[question_emb_vector], n_results=n_records)
    resumes = zip(results["ids"][0], results["metadatas"][0], results["documents"][0])
    retrieved_resumes = [ {"doc_id": resume_id, "doc_metadata": resume_info, "doc_text": resume_text} 
     for resume_id, resume_info, resume_text in resumes]
    print(retrieved_resumes)
    return json.dumps(retrieved_resumes)

agent = create_agent(llm, tools=[retrieve_resumes], system_prompt="""
        You are experienced HR professional in IT company.
        Choose best resume from the list of available resumes for the given job description or user question.
        To retrieve list of resumes always use tool 'retrieve_resumes'.
        Tell me name of the selected candidate with his/her resume id and reason why you chose the candiate.
    """)

question = input("Enter job description: ")
result = agent.invoke({
    "messages": [{
        "role": "user",
        "content": question
    }]
})
answer = result["messages"][-1].content
print(f"Answer: {answer}")