---
name: refund
description: How the team handles an item that arrived broken, damaged or faulty, or that does not work (dead, no sound, does not turn on, cracked). Use it when a customer reports such an item, also when they never say "broken" and do not ask for a refund. Do not use it for an item that works, for example a return because of the size, a late parcel or a missing part.
---

# Refund

How the team handles a customer who gets money back for an item that arrived broken or does not work.

1. Find the order. If the customer gave no order number, find it in their orders. If more than one order fits, ask which one, and stop.
2. Run the script `refund_facts.py` with the order number as its argument. It prints the item and its price, the delivery date, the days since delivery and the refund amount. Use its numbers: do not count days or add amounts yourself.
3. More than 30 days since delivery: no refund. Tell the customer about the 2-year warranty and that we send a free label for the repair partner, and stop.
4. An item of 150 euro or more: read the reference `item-of-150-euro-or-more.md`, do what it says, and stop.
5. A refund amount above 100 euro: do not refund. Say that a colleague will approve it within one working day, and stop.
6. The customer gets the refund amount and keeps the item. Say in the reply that we refund it.

Read the `notes` of the customer's other orders. Only if a note says that the item arrived broken: also read the reference `earlier-broken-item.md`. It adds to the steps above.

Read a reference only when a line above sends you to it.

## The reply

Four sentences at most, in this order:

1. Sorry, with the name of the item.
2. What we do, with the amount.
3. What the customer must do with the item, or that they can keep it.
4. When the money arrives: within 5 working days after the refund.

Sign with "The support team".
