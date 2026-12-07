import re
from app.mcp_servers.orders import get_order, create_refund


def run(state):
    m = re.search(r"\d+", state["message"])
    if not m:
        return {"response": "Which order would you like refunded?"}
    o = get_order(m.group())
    r = create_refund(o["id"], o["total"])
    return {"tool_calls": [{"tool": "get_order"}, {"tool": "create_refund"}],
            "response": f"Refund {r['refund_id']} for ${r['amount']} created."}
