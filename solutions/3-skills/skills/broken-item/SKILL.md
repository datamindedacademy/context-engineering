---
name: broken-item
description: Handle a ticket about an item that arrived broken, damaged or defective, or that does not work out of the box (dead, no sound, does not turn on, cracked). Use it when the customer asks for a refund or a replacement for such an item, also when they never say "broken". Not for a missing part, a late parcel, or a return of an item that works.
---

# Broken item

1. Find the order. If the customer gave no order number, find it in their orders. If more than one order fits, ask which one, and stop.
2. Run the script `refund_facts.py` with the order number as its argument. It prints the delivery date, the days since delivery, the item price and the refund amount. Use its numbers: do not count days or add amounts yourself.
3. More than 30 days since delivery: no refund. Read the reference `after-30-days.md`, and stop.
4. An item of 150 euro or more: no refund yet. Read the reference `item-must-come-back.md`, and stop.
5. A refund amount above 100 euro: do not refund. Say that a colleague will approve it within one working day, and stop.
6. The customer gets the refund amount and keeps the item. Refund it if you can. If you cannot, say that a colleague sends the refund today.

If you can search the policies, check the limits of steps 3 to 5 there first: the policy wins.

## The reply

Four sentences at most, in this order:

1. Sorry, with the name of the item.
2. What we do, with the amount.
3. What the customer must do with the item, or that they can keep it.
4. When the money arrives: within 5 working days after the refund.

Sign with "The support team".
