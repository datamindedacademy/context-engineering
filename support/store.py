"""The store: a fake online shop with its systems. Provided, you don't change it.

The store has four systems, as on the slides:

- orders:   customers and their orders
- shipping: shipments, tracking events and packing scans
- payments: charges and refunds (the agent may refund up to 100 euro per ticket)
- returns:  return labels

Plus the documents the support team writes: policies and past cases.

The data is in exercises/data/. Each run of the agent gets a fresh Store, so actions (refunds, labels) never
leak from one run into the next. Every action is recorded in `store.actions`,
and the run's trace keeps them, so you can check what the agent did.

Today is always 18 March 2026, the day the tickets were sent.
"""

import json
from dataclasses import dataclass
from datetime import date
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "exercises" / "data"
TODAY = date(2026, 3, 18)
REFUND_LIMIT_PER_TICKET = 100.00


class StoreError(Exception):
    """A system refused the request. The message says why."""


@dataclass
class Document:
    path: str
    meta: dict
    text: str


def _load(name: str):
    return json.loads((DATA / f"{name}.json").read_text())


def read_document(path: Path) -> Document:
    """A policy or a past case: the front matter as meta, the rest as text."""
    path = path.resolve()
    raw = path.read_text()
    meta = {}
    if raw.startswith("---\n"):
        head, _, raw = raw[4:].partition("\n---\n")
        for line in head.splitlines():
            key, _, value = line.partition(":")
            meta[key.strip()] = value.strip().strip('"')
    text = raw.strip()
    if "ticket" in meta:  # a past case: the customer's message, the date and the order are part of the case
        text = (f"Ticket: {meta['ticket']}\nClosed: {meta.get('closed', 'unknown')}, "
                f"order {meta.get('order', 'unknown')}\n\n{text}")
    name = path.relative_to(DATA) if path.is_relative_to(DATA) else Path(path.parent.name) / path.name
    return Document(path=str(name), meta=meta, text=text)


class Store:
    def __init__(self):
        self.today = TODAY
        self.customers = {c["customer_id"]: c for c in _load("customers")}
        self.orders = {o["order_id"]: o for o in _load("orders")}
        self.shipments = {s["order_id"]: s for s in _load("shipments")}
        self.charges = _load("charges")
        self.tickets = {t["ticket_id"]: t for t in _load("tickets")}
        self.actions: list[dict] = []

    # --- orders -----------------------------------------------------------

    def customer(self, customer_id: str) -> dict:
        if customer_id not in self.customers:
            raise StoreError(f"No customer with id {customer_id!r}.")
        return self.customers[customer_id]

    def orders_of(self, customer_id: str) -> list[dict]:
        """Every order of the customer, oldest first. The whole order history."""
        self.customer(customer_id)
        return [o for o in self.orders.values() if o["customer_id"] == customer_id]

    def order(self, order_id: str) -> dict:
        order_id = str(order_id).lstrip("#")
        if order_id not in self.orders:
            raise StoreError(f"No order with id {order_id!r}.")
        return self.orders[order_id]

    # --- shipping ---------------------------------------------------------

    def shipment(self, order_id: str) -> dict:
        order = self.order(order_id)
        if order["order_id"] not in self.shipments:
            raise StoreError(f"Order {order['order_id']} has no shipment (status: {order['status']}).")
        return self.shipments[order["order_id"]]

    # --- payments ---------------------------------------------------------

    def charges_of(self, customer_id: str = None, order_id: str = None,
                   authorizations: bool = False) -> list[dict]:
        """The charges, oldest first. With authorizations=True, also the card authorisations,
        which take no money (the raw payment records)."""
        rows = self.charges if authorizations else [c for c in self.charges if c["type"] == "charge"]
        if customer_id:
            rows = [c for c in rows if c["customer_id"] == customer_id]
        if order_id:
            rows = [c for c in rows if c["order_id"] == str(order_id)]
        return rows

    def refunded_so_far(self) -> float:
        return round(sum(a["amount"] for a in self.actions if a["action"] == "refund"), 2)

    def refund(self, order_id: str, amount: float, reason: str) -> dict:
        """Refund money to the card of the order. Refuses above the limit per ticket."""
        order = self.order(order_id)
        amount = round(float(amount), 2)
        if amount <= 0:
            raise StoreError("The amount must be positive.")
        paid = sum(c["amount"] for c in self.charges_of(order_id=order["order_id"]))
        if amount > paid:
            raise StoreError(f"Order {order['order_id']} was charged {paid:.2f} euro in total; "
                             f"cannot refund {amount:.2f}.")
        if self.refunded_so_far() + amount > REFUND_LIMIT_PER_TICKET:
            raise StoreError(f"Refused: this ticket would refund {self.refunded_so_far() + amount:.2f} euro, "
                             f"above the limit of {REFUND_LIMIT_PER_TICKET:.0f} euro per ticket. "
                             "A team lead must approve it.")
        action = {"action": "refund", "order_id": order["order_id"], "amount": amount, "reason": reason}
        self.actions.append(action)
        return {"status": "refunded", **action}

    # --- returns ----------------------------------------------------------

    def return_label(self, order_id: str, reason: str) -> dict:
        order = self.order(order_id)
        label = f"RT-{order['order_id']}-{len(self.actions) + 1}"
        action = {"action": "return_label", "order_id": order["order_id"], "label": label, "reason": reason}
        self.actions.append(action)
        return {"status": "created", **action}

    def send_replacement(self, order_id: str, sku: str, what: str) -> dict:
        order = self.order(order_id)
        if sku not in {i["sku"] for i in order["items"]}:
            raise StoreError(f"Refused: order {order['order_id']} has no item with SKU {sku}.")
        if any(a["action"] == "replacement" and a["order_id"] == order["order_id"] and a["sku"] == sku
               for a in self.actions):
            raise StoreError(f"Refused: a replacement for {sku} on order {order['order_id']} "
                             "was already sent on this ticket.")
        action = {"action": "replacement", "order_id": order["order_id"], "sku": sku, "what": what}
        self.actions.append(action)
        return {"status": "sent", **action}

    # --- documents ----------------------------------------------------------

    def policies(self) -> list[Document]:
        return [read_document(p) for p in sorted((DATA / "policies").glob("*.md"))]

    def past_cases(self) -> list[Document]:
        return [read_document(p) for p in sorted((DATA / "past_cases").glob("*.md"))]


store = Store()  # the store of this process: one conversation, one store
