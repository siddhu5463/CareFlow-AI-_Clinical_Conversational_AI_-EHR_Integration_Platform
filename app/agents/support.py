from app.rag.pipeline import retrieve
from app.llm import generate


def run(state):
    ctx = retrieve(state["message"])
    return {"context": ctx, "response": generate(state["message"], ctx),
            "retries": state.get("retries", 0) + 1}
