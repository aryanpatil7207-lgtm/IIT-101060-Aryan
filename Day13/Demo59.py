import os
from pydantic import BaseModel, Field
from typing import Annotated
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages

class ResponsesState(BaseModel):
    question: str
    answer: Annotated[list[str], add_messages]= Field(default_factory=list)

    score: int = 0
    attempt: int = 0
    max_attempts: int = 3
    status: str = "IN_PROGRESS"