import re
from app.mcp_servers.orders import get_order


def run(state):
    m = re.search(r"\d+", state["message"])
    if not m:
        return {"response": "Could you share your order number?"}
    o = get_order(m.group())
    return {"tool_calls": [{"tool": "get_order", "args": {"order_id": m.group()}}],
            "response": f"Order {o['id']} is {o['status']} (ETA {o['eta']})."}
