"""MCP exercise: the shipping server. One possible solution.

Copy it over exercises/2-mcp/servers/shipping.py to use it. The tool is
EX 3 to 5; the resources and the prompt at the bottom are the optional
exercise on resources and prompts.
"""

from datetime import datetime
from pathlib import Path

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from mcp.server.mcpserver.resources import TextResource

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


# Resources and prompts: one resource per policy, policy://returns, policy://late-delivery, ...
# Fixed URIs rather than a template ("policy://{name}"): a client lists fixed
# resources, so the app or the model can see which policies there are.
for doc in store.policies():
    name = Path(doc.path).stem
    mcp.add_resource(TextResource(uri=f"policy://{name}", name=name, title=doc.meta.get("title"),
                                  mime_type="text/markdown", text=doc.text))


@mcp.prompt()
def late_delivery(order_id: str) -> str:
    """Draft a reply to a customer whose parcel is late."""
    return (f"A customer asks where the parcel of order {order_id} is: it is late.\n"
            f"1. Look up the shipment of order {order_id}.\n"
            "2. Read the resource policy://late-delivery for what we offer.\n"
            "3. Draft a short reply: where the parcel is, when it should arrive, and what "
            "the policy offers. Say sorry once. Don't promise anything the policy doesn't.")


if __name__ == "__main__":
    mcp.run()
