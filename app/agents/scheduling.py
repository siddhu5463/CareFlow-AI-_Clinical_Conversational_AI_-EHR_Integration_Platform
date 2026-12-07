from app.mcp_servers.crm import available_slots, book_slot


def run(state):
    slot = available_slots()[0]
    b = book_slot(slot)
    return {"tool_calls": [{"tool": "available_slots"}, {"tool": "book_slot"}],
            "response": f"Booked your appointment for {b['slot']}."}
