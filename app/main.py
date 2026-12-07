from fastapi import FastAPI
from pydantic import BaseModel

from app.graph import graph
from app.tracing import trace

app = FastAPI(title="CX Agent Studio")


class ChatRequest(BaseModel):
    message: str
    customer_id: str | None = None


@app.post("/chat")
def chat(req: ChatRequest):
    out = graph.invoke({"message": req.message, "customer_id": req.customer_id})
    trace("chat", req.model_dump(), out)
    return {"intent": out["intent"], "response": out["response"],
            "tool_calls": out.get("tool_calls", []), "escalated": out.get("escalated", False)}


@app.get("/health")
def health():
    return {"status": "ok"}
