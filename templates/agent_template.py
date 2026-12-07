"""Copy this file to app/agents/<name>.py, then register it in app/graph.py."""


def run(state: dict) -> dict:
    # 1. read state["message"] and state["plan"]
    # 2. call MCP tools / RAG as needed
    # 3. return partial state updates
    return {"response": "TODO", "tool_calls": []}
