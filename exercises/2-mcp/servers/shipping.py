"""The shipping server. Yours to write.

The store's shipping system is in-house: no vendor ships an MCP server for
it, so you write one. The agent needs it for any ticket about a delivery:
when a parcel arrived, where it is now, what was packed in it.

Test it without an agent, in the MCP Inspector (from the exercises/ folder):

    mcp-inspector uv run python 2-mcp/servers/shipping.py

Then connect it to the agent, as you did with the orders server.
"""

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError  # noqa: F401  (for TODO 3)

from support.store import Store, StoreError  # noqa: F401  (for TODO 3)

store = Store()
mcp = MCPServer("shipping")


# What the store gives you:
#
#   store.shipment("4417") -> the full shipment record of order 4417:
#       carrier, tracking number, promised_by, status,
#       events:        [{at, location, status}, ...]  (label_created ... delivered)
#       packing_scans: [{sku, component, scanned}, ...]
#   It raises StoreError when the order doesn't exist or has no shipment yet.
#
# Print one to see it:  uv run python -c "from support.store import Store; print(Store().shipment('4417'))"


# TODO 1: write a tool with @mcp.tool(). The model sees three things of it:
#   - the function name      -> the tool name
#   - the type hints         -> the inputs
#   - the docstring          -> the description: what it does, and when to use it
#


@mcp.tool()
def shipment_status(order_number: str) -> str:
    """Get the shipment status of an order.

    Args:
        order_number: The order number to check.

    Returns:
        A string describing the shipment status, including carrier, tracking number,
        promised delivery date, current status, and any relevant events.
    """
    try:
        shipment = store.shipment(order_number)
    except StoreError as e:
        raise ToolError(f"Error fetching shipment status for order {order_number}: {e}")
    except Exception as e:
        raise ToolError(f"Unexpected error: {e}")
    return f"Carrier: {shipment['carrier']}, Tracking Number: {shipment['tracking_number']}, Promised By: {shipment['promised_by']}, Status: {shipment['status']}, Events: {shipment['events']}"


# TODO 2: return what the agent needs to answer the customer, as text.
#
# TODO 3: when the store raises StoreError, raise ToolError with a message that
#   tells the model what to do next. Any other exception reaches the model as
#   "Error executing tool ..." and nothing more.


if __name__ == "__main__":
    mcp.run()
