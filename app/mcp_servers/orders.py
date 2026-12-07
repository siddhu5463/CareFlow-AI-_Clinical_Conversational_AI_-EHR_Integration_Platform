"""MCP server exposing order-management tools. Run: python -m app.mcp_servers.orders"""
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("orders")


@mcp.tool()
def get_order(order_id: str) -> dict:
    """Fetch order status by id."""
    return {"id": order_id, "status": "shipped", "eta": "2 days", "total": 49.99}


@mcp.tool()
def create_refund(order_id: str, amount: float) -> dict:
    """Create a refund for an order."""
    return {"refund_id": f"R-{order_id}", "amount": amount, "status": "pending"}


if __name__ == "__main__":
    mcp.run()
