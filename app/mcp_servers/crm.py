"""MCP server for CRM and customer profiles."""
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("crm")


@mcp.tool()
def get_customer_profile(customer_id: str) -> dict:
    return {"id": customer_id, "tier": "gold", "name": "Demo Customer"}


@mcp.tool()
def available_slots() -> list[str]:
    return ["2026-12-10 10:00", "2026-12-10 14:00"]


@mcp.tool()
def book_slot(slot: str) -> dict:
    return {"slot": slot, "confirmed": True}


if __name__ == "__main__":
    mcp.run()
