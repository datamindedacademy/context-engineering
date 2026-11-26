"""The agent's tools: the store's back office. Provided.

In Agno a tool is a Python function. Agno turns its name, its type hints and
its docstring into the tool definition that the model reads at every call.
What the function returns is the tool result. Both enter the context.
"""

import json

from agno.tools import Toolkit

from support.store import StoreError, store


class BackOffice(Toolkit):
    """The store's back office.

    Three systems' raw records, the way their APIs return them, and two actions.
    Pick the tools an agent gets with include_tools:

        BackOffice()                                  every tool
        BackOffice(include_tools=["find_charges"])    only that one
    """

    def __init__(self, **kwargs):
        super().__init__(name="back_office", tools=[
            self.list_orders, self.read_orders, self.read_shipment, self.find_charges,
            self.refund, self.send_replacement,
        ], **kwargs)

    def list_orders(self, customer_id: str) -> str:
        """List a customer's orders, newest first, one short line per order: number,
        date, status, items and total. Use it to find which order the customer means.

        Args:
            customer_id: The customer's id, for example c-1042.
        """
        try:
            orders = sorted(store.orders_of(customer_id), key=lambda o: o["placed_at"], reverse=True)
        except StoreError as e:
            return f"Error: {e}"
        return "\n".join(
            f"{o['order_id']}  {o['placed_at'][:10]}  {o['status']:<9}  "
            + ", ".join(f"{i['quantity']} x {i['name']}" for i in o["items"])
            + f"  {o['total']:.2f} {o['currency']}"
            for o in orders)

    def read_orders(self, customer_id: str) -> str:
        """Read the orders of a customer: every order, oldest first, as raw records.

        Args:
            customer_id: The customer's id, for example c-1042.
        """
        try:
            return json.dumps(store.orders_of(customer_id), indent=2)
        except StoreError as e:
            return f"Error: {e}"

    def read_shipment(self, order_id: str) -> str:
        """Read the shipment of an order: carrier, promised date, tracking events and
        packing scans (what was scanned into the parcel), as a raw record.

        Args:
            order_id: The order number, for example 4417.
        """
        try:
            return json.dumps(store.shipment(order_id), indent=2)
        except StoreError as e:
            return f"Error: {e}"

    def find_charges(self, customer_id: str, order_id: str = "") -> str:
        """Read the card payments of a customer, oldest first, as raw records: every
        authorisation and every charge. Only a charge takes money.

        Args:
            customer_id: The customer's id, for example c-1042.
            order_id: Only the payments of this order. Leave empty for all of them.
        """
        try:
            store.customer(customer_id)
            rows = store.charges_of(customer_id=customer_id, order_id=order_id or None,
                                    authorizations=True)
            return json.dumps(rows, indent=2)
        except StoreError as e:
            return f"Error: {e}"

    def refund(self, order_id: str, amount: float, reason: str) -> str:
        """Refund money to the card the order was paid with. It happens at once.

        Args:
            order_id: The order number, for example 4417.
            amount: The amount in euro, for example 12.50.
            reason: Why, in a few words. The customer does not see it.
        """
        try:
            return json.dumps(store.refund(order_id, amount, reason))
        except StoreError as e:
            return f"Error: {e}"

    def send_replacement(self, order_id: str, sku: str, what: str) -> str:
        """Send an item or a part of an item to the customer, for free, from the warehouse.

        Args:
            order_id: The order it belongs to, for example 4417.
            sku: The product's SKU, from the order.
            what: What to send, for example "charger".
        """
        try:
            return json.dumps(store.send_replacement(order_id, sku, what))
        except StoreError as e:
            return f"Error: {e}"
