"""The payments and returns server. Provided, you don't change it.

The actions a support agent can take, over MCP: read the charges of an
order, refund, create a return label, send a replacement. The store checks
every action and refuses what is not allowed (for example a refund above
the limit per ticket).

    python -m mcp_servers.actions

The server has its own store, and lives as long as one conversation: what
it refunded in one conversation does not count in the next.
"""

from datetime import datetime

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

from store import Store, StoreError

store = Store()
mcp = MCPServer("actions", log_level="WARNING")


@mcp.tool()
def read_charges(order_id: str) -> str:
    """List the payments taken for one order, one line per charge, with its status.

    Use it before a refund, and for any question about money. order_id is the
    number only, for example 4417.
    """
    try:
        order = store.order(order_id)
    except StoreError as e:
        raise ToolError(f"{e} Check the order number with the orders server.")
    charges = store.charges_of(order_id=order["order_id"])
    lines = [f"Order {order['order_id']}: {len(charges)} charge(s). Refunded in this ticket so far: "
             f"{store.refunded_so_far():.2f} EUR."]
    for c in charges:
        when = datetime.fromisoformat(c["created_at"]).strftime("%d %b %Y, %H:%M")
        lines.append(f"- {c['charge_id']}: {c['amount']:.2f} {c['currency']}, {c['status']}, {when}, {c['method']}")
    return "\n".join(lines)


@mcp.tool()
def refund(order_id: str, amount: float, reason: str) -> str:
    """Refund money to the card that paid an order. This moves real money and cannot be undone.

    amount is in euro. reason is one short line for the support team's
    records, for example "broken on arrival". The store refuses a refund that
    is more than the order was charged, or that brings the ticket above the
    limit for one agent.
    """
    try:
        done = store.refund(order_id, amount, reason)
    except StoreError as e:
        raise ToolError(f"{e} Do not try another amount: tell the customer what happens next.")
    return (f"Refunded {done['amount']:.2f} EUR on order {done['order_id']} ({done['reason']}). "
            f"Refunded in this ticket so far: {store.refunded_so_far():.2f} EUR.")


@mcp.tool()
def create_return_label(order_id: str, reason: str) -> str:
    """Create a free return label for an order. The customer gets it by email.

    reason is one short line, for example "return, wrong size".
    """
    try:
        done = store.return_label(order_id, reason)
    except StoreError as e:
        raise ToolError(f"{e} Check the order number with the orders server.")
    return f"Return label {done['label']} created for order {done['order_id']} and emailed to the customer."


@mcp.tool()
def send_replacement(order_id: str, sku: str, what: str) -> str:
    """Send a replacement item or part for an order, free of charge.

    sku is the item's code on the order, for example EL-TB-064. what says what
    is sent, for example "charger" or "whole item".
    """
    try:
        done = store.send_replacement(order_id, sku, what)
    except StoreError as e:
        raise ToolError(f"{e} Check the order number with the orders server.")
    return f"Replacement sent for order {done['order_id']}: {done['what']} ({done['sku']})."


if __name__ == "__main__":
    mcp.run()
