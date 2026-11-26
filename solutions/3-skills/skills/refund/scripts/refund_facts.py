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

print(f"order: {order_id}")
for item in items:
    print(f"item: {item['quantity']} x {item['name']}, {item['unit_price']:.2f} euro each")
print(f"delivered: {delivered:%d %B %Y}")
print(f"days since delivery: {days_since_delivery}")
print(f"shipping fee paid: {shipping_fee:.2f} euro")
print(f"refund amount (items and shipping fee): {refund_amount:.2f} euro")
