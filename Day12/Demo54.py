
import os
from langchain.chat_models import init_chat_model
from pydantic import BaseModel, Field
from typing import Optional
from dotenv import load_dotenv
load_dotenv()

class Movie(BaseModel):
    title: str
    director: str
    lead_starcast: list[str]
    rating:Optional[float]
    releaseYear:Optional[int]
    short_description: str

llm = init_chat_model(
            "groq:qwen/qwen3.8-27b",
            api_key = os.getenv("GROQ_API_KEY")
        )

structured_llm = llm.with_structured_output(Movie)

while True:
    question = input("Ask about some movie: ")
    if question == "exit":
        break
    result = structured_llm.invoke(question)
    print("Movie:", result)