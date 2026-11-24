"""MCP exercise, medium: the shipping server. One possible solution.

Copy it over exercises/2-mcp/servers/shipping.py to use it.
"""

from datetime import datetime

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

from support.store import Store, StoreError

store = Store()
mcp = MCPServer("shipping")


def _when(timestamp: str) -> str:
    return datetime.fromisoformat(timestamp).strftime("%d %b %Y, %H:%M")


@mcp.tool()
def shipment(order_id: str) -> str:
    """Where the parcel of an order is, or when it was delivered.

    Use it before you answer anything about a delivery: the order itself has
    no delivery date. order_id is the number only, for example 4417.
    """
    try:
        s = store.shipment(order_id)
    except StoreError as e:
        raise ToolError(f"{e} Check the order number with the orders server.")
    last = s["events"][-1]
    lines = [f"Order {s['order_id']}, {s['carrier']} {s['tracking_number']}: {last['status']} "
             f"on {_when(last['at'])} at {last['location']}."]
    shipped = next((e for e in s["events"] if e["status"] == "picked_up"), None)
    if shipped:
        lines.append(f"Shipped {_when(shipped['at'])}. Promised by {s['promised_by']}.")
    return "\n".join(lines)


if __name__ == "__main__":
    mcp.run()
