---
name: refund
description: Use it when the customer writes the word refund or asks for money back.
---

# Refund

How the team handles a customer who gets money back for an item that arrived broken or does not work.

1. Find the order. If the customer gave no order number, find it in their orders. If more than one order fits, ask which one, and stop.
2. Read the shipment of the order. The delivery date is the date of its `delivered` event. Never use the order date: a backordered item is delivered weeks later.
3. Count the days from the delivery date to the day the ticket was sent. More than 30 days: no refund. Tell the customer about the 2-year warranty and that we send a free label for the repair partner, and stop.
4. An item of 150 euro or more must come back first. Ask for a photo of the damage, and say that we send a free return label. Do not refund. Say that a colleague will approve the refund when the parcel has arrived, and stop.
5. The refund is the item price plus the shipping fee that the customer paid. Above 100 euro: do not refund. Say that a colleague will approve it within one working day, and stop.
6. The customer gets the refund and keeps the item. Say in the reply that we refund it.

## The reply

Four sentences at most, in this order:

1. Sorry, with the name of the item.
2. What we do, with the amount.
3. What the customer must do with the item, or that they can keep it.
4. When the money arrives: within 5 working days after the refund.

Sign with "The support team".
