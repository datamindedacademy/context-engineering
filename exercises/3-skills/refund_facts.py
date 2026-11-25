#!/usr/bin/env python3
"""The facts and the sums for a broken item. Yours to write (Skills exercises, EX 4).

    uv run python 3-skills/skills/broken-item/scripts/refund_facts.py 4417

The model is bad at counting days and adding amounts, and good at deciding
what they mean. This script prints the numbers; the skill decides what to do.

The first line of this file matters: the agent runs the file as a program.
"""

import sys
from datetime import datetime  # noqa: F401  (for TODO 1)

from support.store import store

order = store.order(sys.argv[1])
shipment = store.shipment(order["order_id"])

# What the store gives you:
#
#   order["items"]         [{"name", "quantity", "unit_price", ...}, ...]
#   order["shipping_fee"]  what the customer paid for shipping
#   order["total"]         the items and the shipping fee together
#   shipment["events"]     [{"at": "2026-03-03T14:00:00", "status": "delivered", ...}, ...]
#   store.today            today's date (18 March 2026)
#
# Print them to see them:
print(order)
print(shipment)

# TODO 1: find the day the parcel was delivered: the event with the status "delivered".
#   datetime.fromisoformat(event["at"]).date() turns its "at" into a date.
#
# TODO 2: print the delivery date and the days since delivery, one fact per line.
#
# TODO 3: print each item with its price, the shipping fee paid, and the refund amount.
#
# Then delete the two print lines above: the agent needs the facts, not the whole records.
