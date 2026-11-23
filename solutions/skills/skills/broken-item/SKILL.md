---
name: broken-item
description: Handle a ticket about an item that arrived broken, damaged or defective, or that does not work out of the box (dead, no sound, does not turn on, cracked). Use it when the customer asks for a refund or a replacement for such an item, also when they never say "broken". Not for a missing part, a late parcel, or a return of an item that works.
---

# Broken item

1. Find the order. If the customer gave no order number, find it in their orders. If more than one order fits, ask which one, and stop.
2. Run the script `refund_facts.py` with the order number. It prints the delivery date, the days since delivery, the item price and the refund amount. Use its numbers: do not count days or add amounts yourself.
3. Search the policies for the rule on broken items. Take the three limits from it: the days after delivery, the item price from which the item must come back, and the refund limit for one agent.
4. Days since delivery past the limit: no refund. Tell the customer about the warranty, and stop.
5. The item must come back: ask for a photo, create a return label, do not refund. Say that a colleague will approve the refund when the parcel has arrived, and stop.
6. Refund amount above the refund limit: do not refund. Say that a colleague will approve it within one working day, and stop.
7. Refund the refund amount, with the reason "broken on arrival".

## The reply

Four sentences at most, in this order:

1. Sorry, with the name of the item.
2. What you did, with the amount.
3. What the customer must do with the item, or that they can keep it.
4. When the money arrives.

Sign with "The support team".
