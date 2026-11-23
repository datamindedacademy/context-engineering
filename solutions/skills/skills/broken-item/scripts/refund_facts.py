"""The facts and the sums for a broken item: exact work, so a script does it.

    python refund_facts.py 4417

The model is bad at counting days and adding amounts, and good at deciding
what they mean. This prints the numbers; the procedure and the policy decide.
"""

import sys
from datetime import date, datetime

from store import Store, StoreError

store = Store()
try:
    order = store.order(sys.argv[1])
    shipment = store.shipment(order["order_id"])
except (StoreError, IndexError) as e:
    sys.exit(f"Cannot compute: {e}")

delivered = next((e for e in shipment["events"] if e["status"] == "delivered"), None)
if not delivered:
    sys.exit(f"Order {order['order_id']} is not delivered yet (status: {shipment['status']}). Not a broken-item case.")

day = datetime.fromisoformat(delivered["at"]).date()
paid = sum(c["amount"] for c in store.charges_of(order_id=order["order_id"]) if c["status"] == "succeeded")
print(f"order: {order['order_id']}")
for item in order["items"]:
    print(f"item: {item['quantity']} x {item['name']} ({item['sku']}), {item['unit_price']:.2f} EUR each")
print(f"ordered: {date.fromisoformat(order['placed_at'][:10]):%d %B %Y}")
print(f"delivered: {day:%d %B %Y}")
print(f"days since delivery: {(store.today - day).days} (today is {store.today:%d %B %Y})")
print(f"shipping fee paid: {order['shipping_fee']:.2f} EUR")
print(f"refund amount if the whole order is refunded: {order['total']:.2f} EUR")
print(f"charged in total: {paid:.2f} EUR")
