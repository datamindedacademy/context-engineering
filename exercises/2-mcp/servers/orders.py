"""The orders server. Provided, you don't change it.

The store's customers and orders over MCP: two tools, written for the model,
with short results.

An agent starts it as a process and talks to it over stdin/stdout:

    python 2-mcp/servers/orders.py

Run by hand it waits for messages and prints nothing: stop it with Ctrl+C.
"""

from datetime import datetime

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

from support.store import Store, StoreError

store = Store()
mcp = MCPServer("orders", log_level="WARNING")


def _day(timestamp: str) -> str:
    return datetime.fromisoformat(timestamp).strftime("%d %b %Y")


def _items(order: dict) -> str:
    return ", ".join(f"{i['quantity']} x {i['name']}" for i in order["items"])


@mcp.tool()
def find_orders(customer_id: str, limit: int = 10) -> str:
    """List a customer's orders, newest first, one line per order.

    Use it to find the order a ticket is about when the customer gives no
    order number. customer_id looks like c-1042. limit is the number of
    orders to return (default 10).
    """
    try:
        customer = store.customer(customer_id)
    except StoreError as e:
        raise ToolError(f"{e} Customer ids look like c-1042.")
    orders = sorted(store.orders_of(customer_id), key=lambda o: o["placed_at"], reverse=True)
    lines = [f"{customer['name']} ({customer_id}) has {len(orders)} orders. Newest first:"]
    for o in orders[:limit]:
        lines.append(f"- order {o['order_id']}, placed {_day(o['placed_at'])}, {o['status']}: "
                     f"{_items(o)}, {o['total']:.2f} {o['currency']}")
    if len(orders) > limit:
        lines.append(f"({len(orders) - limit} older orders not shown: raise limit to see them.)")
    return "\n".join(lines)


@mcp.tool()
def read_order(order_id: str) -> str:
    """Read one order: its items and prices, its status and the notes on it.

    order_id is the number only, for example 4417.
    """
    try:
        o = store.order(order_id)
    except StoreError as e:
        raise ToolError(f"{e} Use find_orders to list the customer's orders.")
    lines = [
        f"Order {o['order_id']} of customer {o['customer_id']}",
        f"placed: {_day(o['placed_at'])}",
        f"status: {o['status']}",
        "items:",
        *[f"- {i['quantity']} x {i['name']} ({i['sku']}), {i['unit_price']:.2f} each" for i in o["items"]],
        f"subtotal {o['subtotal']:.2f}, shipping {o['shipping_fee']:.2f}, total {o['total']:.2f} {o['currency']}",
        f"paid by: {o['payment_method']}",
    ]
    if o.get("notes"):
        lines.append(f"notes: {o['notes']}")
    return "\n".join(lines)


if __name__ == "__main__":
    mcp.run()
