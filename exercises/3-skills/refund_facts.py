#!/usr/bin/env python3
"""Prints the facts for a refund. The agent reads only what this script prints."""

import sys
from datetime import datetime

from support.store import store

order = store.order(sys.argv[1])  # the order number is the first argument
shipment = store.shipment(order["order_id"])
delivery = next(event for event in shipment["events"] if event["status"] == "delivered")

# The facts, ready to print.
order_id = order["order_id"]
items = order["items"]  # each one has "name", "quantity", "unit_price"
ordered = datetime.fromisoformat(order["placed_at"]).date()
delivered = datetime.fromisoformat(delivery["at"]).date()
days_since_delivery = (store.today - delivered).days
shipping_fee = order["shipping_fee"]
refund_amount = order["total"]  # the items and the shipping fee together

print(f"delivered: {delivered:%d %B %Y}")  # an example

# TODO (EX 5): print the other facts that the procedure needs, one per line.
