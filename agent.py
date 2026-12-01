from langchain_huggingface import HuggingFaceEndpoint
from langchain_core.tools import tool
import os

@tool
def calculator(expression: str) -> str:
    """Evaluate a math expression. Example: 2 + 2 * 3"""
    try:
        return str(eval(expression))
    except:
        return "Invalid expression"

@tool
def search(query: str) -> str:
    """Search for information. Returns mock results for demo."""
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
    temperature=0.1,
    max_length=200
)

def run_agent(query):
    # Simple tool selection
    if any(op in query for op in ["+", "-", "*", "/", "calculate"]):
        return calculator.invoke(query)
    else:
        return search.invoke(query)

print("Agent ready (simple tool router). Ask:")
while True:
    q = input("\nYou: ")
    if q.lower() in ["exit", "quit"]:
        break
    result = run_agent(q)
    print(f"Agent: {result}")