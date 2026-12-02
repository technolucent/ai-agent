from fastapi import FastAPI
from pydantic import BaseModel
from langchain_huggingface import HuggingFaceEndpoint
from langchain_core.tools import tool
import os
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="AI Agent API")

@tool
def calculator(expression: str) -> str:
    """Evaluate a math expression."""
    try:
        return str(eval(expression))
    except Exception as e:
        return f"Error: {e}"

@tool
def search(query: str) -> str:
    """Search mock knowledge base."""
    mock = {
        "langchain": "LangChain is a framework for LLM apps.",
        "rag": "RAG combines retrieval with generation.",
        "python": "Python is popular for AI."
    }
    for k, v in mock.items():
        if k in query.lower():
            return v
    return "No results found."

tools = {"calculator": calculator, "search": search}

llm = HuggingFaceEndpoint(
    repo_id="google/flan-t5-large",
    temperature=0.1
)

class Query(BaseModel):
    question: str

def route(query: str):
    if any(op in query for op in ["+", "-", "*", "/", "calculate", "math"]):
        return "calculator", calculator.invoke(query)
    return "search", search.invoke(query)

@app.post("/agent")
def run(q: Query):
    logger.info(f"Query: {q.question}")
    tool_name, result = route(q.question)
    return {"question": q.question, "tool": tool_name, "answer": result}

@app.get("/")
def root():
    return {"status": "Agent API running"}