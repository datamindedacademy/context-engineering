"""Build the store's fixtures. For course maintainers, not for students.

The fixtures are committed, so every student sees the same store. Run this
only when you change the store, then commit the new files:

    cd exercises && uv run python -m support.generate

The tickets' facts come from slides/RUNNING-EXAMPLE.md. Keep the two in sync.
"""

import json
import random
import re
from datetime import date, datetime, timedelta
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "exercises" / "data"
TODAY = date(2026, 3, 18)
FREE_SHIPPING_FROM = 50.00
SHIPPING_FEE = 4.99

CATALOG = [
    # electronics
    ("EL-HP-200", "Over-ear wireless headphones", 89.00),
    ("EL-EB-110", "Wireless earbuds", 59.00),
    ("EL-SP-310", "Bluetooth speaker", 45.00),
    ("EL-PB-020", "Power bank 20,000 mAh", 32.00),
    ("EL-CB-005", "USB-C cable, 2 m", 9.90),
    ("EL-KB-410", "Mechanical keyboard", 79.00),
    ("EL-MS-120", "Wireless mouse", 24.90),
    ("EL-WC-080", "Webcam 1080p", 49.00),
    ("EL-TB-064", "Sonic electric toothbrush (charger included)", 64.00),
    ("EL-SW-300", "Smartwatch", 149.00),
    ("EL-EK-150", "E-reader", 129.00),
    ("EL-HD-001", "External SSD 1 TB", 99.00),
    # home
    ("HO-BL-049", "Countertop blender", 49.00),
    ("HO-KT-030", "Electric kettle", 34.90),
    ("HO-PN-028", "Non-stick frying pan, 28 cm", 27.50),
    ("HO-TW-004", "Bath towels, set of 4", 29.90),
    ("HO-LM-012", "LED desk lamp", 39.00),
    ("HO-BS-160", "Bed sheet set, 160 x 200", 44.00),
    ("HO-CF-090", "Drip coffee maker", 59.90),
    ("HO-VC-220", "Cordless vacuum cleaner", 189.00),
    ("HO-ST-006", "Food storage boxes, set of 6", 18.90),
    ("HO-PL-002", "Plant pots, set of 2", 21.00),
    # clothing
    ("CL-SW-M01", "Merino sweater", 69.00),
    ("CL-JN-032", "Straight-leg jeans", 54.00),
    ("CL-TS-003", "Cotton T-shirts, pack of 3", 25.00),
    ("CL-RJ-110", "Rain jacket", 89.00),
    ("CL-SN-042", "Running shoes", 95.00),
    ("CL-SK-005", "Wool socks, pack of 5", 19.90),
    ("CL-SC-001", "Knitted scarf", 22.00),
    ("CL-GL-002", "Leather gloves", 39.00),
]
BY_SKU = {sku: (name, price) for sku, name, price in CATALOG}

CARRIERS = ["ParcelNet", "SwiftPost", "CityCourier"]

CUSTOMERS = [
    # The two customers of the running example, then a few others for later tickets.
    {"customer_id": "c-1042", "name": "Lena Vos", "email": "lena.vos@example.com",
     "city": "Ghent", "since": "2019-04-02", "history_orders": 90},
    {"customer_id": "c-2087", "name": "Sam De Clercq", "email": "sam.declercq@example.com",
     "city": "Antwerp", "since": "2021-09-15", "history_orders": 45},
    {"customer_id": "c-3310", "name": "Noor Haddad", "email": "noor.haddad@example.com",
     "city": "Brussels", "since": "2023-01-20", "history_orders": 12},
    {"customer_id": "c-4471", "name": "Jonas Peeters", "email": "jonas.peeters@example.com",
     "city": "Leuven", "since": "2024-06-11", "history_orders": 6},
    {"customer_id": "c-5502", "name": "Ines Martens", "email": "ines.martens@example.com",
     "city": "Mechelen", "since": "2025-02-03", "history_orders": 3},
]


def at(d: date, hour: int, minute: int = 0) -> str:
    return datetime(d.year, d.month, d.day, hour, minute).isoformat()


def money(x: float) -> float:
    return round(x + 1e-9, 2)


def make_order(order_id, customer, placed: date, items, status, notes=None):
    subtotal = money(sum(BY_SKU[s][1] * q for s, q in items))
    shipping = 0.0 if subtotal >= FREE_SHIPPING_FROM else SHIPPING_FEE
    return {
        "order_id": str(order_id),
        "customer_id": customer["customer_id"],
        "placed_at": at(placed, 9 + order_id % 12, order_id % 60),
        "status": status,
        "items": [
            {"sku": s, "name": BY_SKU[s][0], "quantity": q, "unit_price": BY_SKU[s][1]}
            for s, q in items
        ],
        "subtotal": subtotal,
        "shipping_fee": shipping,
        "total": money(subtotal + shipping),
        "currency": "EUR",
        "shipping_address": {
            "name": customer["name"],
            "street": "Example street " + str(10 + int(customer["customer_id"][2:]) % 80),
            "city": customer["city"],
            "country": "BE",
        },
        "payment_method": "card",
        "notes": notes or "",
    }


def make_shipment(order, carrier, shipped: date, days_in_transit, delivered=True, events=None):
    sid = "SH-" + order["order_id"]
    tracking = f"{carrier[:2].upper()}{int(order['order_id']) * 7919 % 10**9:09d}BE"
    if events is None:
        events = [
            {"at": at(shipped, 8), "location": "Warehouse Ghent", "status": "label_created"},
            {"at": at(shipped, 17), "location": "Warehouse Ghent", "status": "picked_up"},
        ]
        for i in range(1, days_in_transit):
            events.append({"at": at(shipped + timedelta(days=i), 6), "location": "Sorting centre Mechelen",
                           "status": "in_transit"})
        if delivered:
            events.append({"at": at(shipped + timedelta(days=days_in_transit), 14),
                           "location": order["shipping_address"]["city"], "status": "delivered"})
    packed = []
    for item in order["items"]:
        for _ in range(item["quantity"]):
            packed.append({"sku": item["sku"], "component": item["name"], "scanned": True})
    return {
        "shipment_id": sid,
        "order_id": order["order_id"],
        "carrier": carrier,
        "tracking_number": tracking,
        "promised_by": (shipped + timedelta(days=3)).isoformat(),
        "status": events[-1]["status"],
        "events": events,
        "packing_scans": packed,
    }


def make_payment(order, when: str, n: int):
    """A card payment: the authorisation, then the charge a minute later.

    Only the charge takes money. A careless check counts the authorisation as
    a second charge (Subagents chapter).
    """
    card = "card **** " + str(4000 + int(order["customer_id"][2:]))[-4:]
    authorized = (datetime.fromisoformat(when) - timedelta(minutes=1)).isoformat()
    common = {"order_id": order["order_id"], "customer_id": order["customer_id"],
              "amount": order["total"], "currency": "EUR"}
    return [
        {"charge_id": f"au_{order['order_id']}_{n}", "type": "authorization", **common,
         "created_at": authorized, "status": "captured", "method": card},
        {"charge_id": f"ch_{order['order_id']}_{n}", "type": "charge", **common,
         "created_at": when, "status": "succeeded", "method": card},
    ]


def history(rng: random.Random, end: date):
    """Old, closed orders of every customer. They make the order history large.

    Order ids follow the date across the whole store, and stay below 4417,
    the first order of the running example.
    """
    placements = []
    for customer in CUSTOMERS:
        start = date.fromisoformat(customer["since"])
        for offset in rng.sample(range((end - start).days), customer["history_orders"]):
            placements.append((start + timedelta(days=offset), customer))
    placements.sort(key=lambda p: p[0])

    orders, shipments, charges = [], [], []
    oid = 1000
    for placed, customer in placements:
        oid += rng.randint(8, 20)
        items = [(sku, rng.choice([1, 1, 1, 2])) for sku, _, _ in rng.sample(CATALOG, rng.choice([1, 1, 2, 3]))]
        status = rng.choices(["delivered", "returned", "cancelled"], [0.88, 0.08, 0.04])[0]
        order = make_order(oid, customer, placed, items, status)
        orders.append(order)
        if status != "cancelled":
            shipments.append(make_shipment(order, rng.choice(CARRIERS), placed + timedelta(days=1),
                                           rng.randint(1, 3)))
            charges += make_payment(order, order["placed_at"], 1)
    assert oid < 4417, "history ids run into the running example"
    return orders, shipments, charges


def running_example():
    """The orders of the tickets on the slides. Numbers from RUNNING-EXAMPLE.md."""
    lena, sam, noor, jonas, ines = CUSTOMERS
    orders, shipments, charges = [], [], []

    # MCP chapter. Headphones, 89 euro. Ordered 12 February, on backorder,
    # delivered 3 March. The order has no delivery date: only shipping knows it.
    o4417 = make_order(4417, lena, date(2026, 2, 12), [("EL-HP-200", 1)], "delivered",
                       notes="Backordered at checkout: ships when back in stock.")
    s4417 = make_shipment(o4417, "ParcelNet", date(2026, 3, 1), 2)
    orders.append(o4417); shipments.append(s4417)
    charges += make_payment(o4417, o4417["placed_at"], 1)

    # Subagents chapter. 5120: toothbrush, 64 euro, arrived without the charger,
    # charged twice. 5133: blender, 49 euro plus 4.99 shipping, late.
    o5120 = make_order(5120, sam, date(2026, 3, 2), [("EL-TB-064", 1)], "delivered")
    s5120 = make_shipment(o5120, "SwiftPost", date(2026, 3, 3), 2)
    s5120["packing_scans"] = [
        {"sku": "EL-TB-064", "component": "toothbrush handle", "scanned": True},
        {"sku": "EL-TB-064", "component": "brush head x2", "scanned": True},
        {"sku": "EL-TB-064", "component": "charger", "scanned": False},
    ]
    orders.append(o5120); shipments.append(s5120)
    charges += make_payment(o5120, at(date(2026, 3, 2), 11, 4), 1)
    charges += make_payment(o5120, at(date(2026, 3, 2), 11, 5), 2)  # the duplicate

    o5133 = make_order(5133, sam, date(2026, 3, 9), [("HO-BL-049", 1)], "shipped")
    s5133 = make_shipment(o5133, "CityCourier", date(2026, 3, 10), 0, delivered=False, events=[
        {"at": at(date(2026, 3, 10), 8), "location": "Warehouse Ghent", "status": "label_created"},
        {"at": at(date(2026, 3, 10), 17), "location": "Warehouse Ghent", "status": "picked_up"},
        {"at": at(date(2026, 3, 11), 6), "location": "Sorting centre Mechelen", "status": "in_transit"},
        {"at": at(date(2026, 3, 12), 9), "location": "Sorting centre Mechelen", "status": "delayed"},
    ])
    orders.append(o5133); shipments.append(s5133)
    charges += make_payment(o5133, o5133["placed_at"], 1)

    # Two simple tickets for warm-ups: a parcel on its way, and a return.
    o5140 = make_order(5140, noor, date(2026, 3, 16), [("HO-KT-030", 1), ("EL-CB-005", 1)], "shipped")
    s5140 = make_shipment(o5140, "ParcelNet", date(2026, 3, 17), 0, delivered=False, events=[
        {"at": at(date(2026, 3, 17), 8), "location": "Warehouse Ghent", "status": "label_created"},
        {"at": at(date(2026, 3, 17), 17), "location": "Warehouse Ghent", "status": "picked_up"},
        {"at": at(date(2026, 3, 18), 6), "location": "Sorting centre Mechelen", "status": "in_transit"},
    ])
    orders.append(o5140); shipments.append(s5140)
    charges += make_payment(o5140, o5140["placed_at"], 1)

    o5011 = make_order(5011, jonas, date(2026, 2, 24), [("CL-SW-M01", 1)], "delivered")
    s5011 = make_shipment(o5011, "SwiftPost", date(2026, 2, 25), 2)
    orders.append(o5011); shipments.append(s5011)
    charges += make_payment(o5011, o5011["placed_at"], 1)

    # RAG and Skills chapters. 5150: a vacuum cleaner of 189 euro that arrived
    # broken. Above 150 euro it must come back, and above 100 euro a team lead
    # approves the refund. 5144: earbuds of 59 euro, dead on arrival; the
    # ticket gives no order number and never says "broken".
    o5150 = make_order(5150, ines, date(2026, 3, 10), [("HO-VC-220", 1)], "delivered")
    s5150 = make_shipment(o5150, "ParcelNet", date(2026, 3, 11), 2)
    orders.append(o5150); shipments.append(s5150)
    charges += make_payment(o5150, o5150["placed_at"], 1)

    o5144 = make_order(5144, ines, date(2026, 3, 6), [("EL-EB-110", 1)], "delivered")
    s5144 = make_shipment(o5144, "SwiftPost", date(2026, 3, 7), 2)
    orders.append(o5144); shipments.append(s5144)
    charges += make_payment(o5144, o5144["placed_at"], 1)

    return orders, shipments, charges


TICKETS = [
    {"ticket_id": "broken-headphones", "customer_id": "c-1042", "sent_at": "2026-03-18T10:12:00",
     "chapter": "MCP",
     "text": "My headphones from order 4417 arrived broken. I'd like my money back."},
    {"ticket_id": "three-issues", "customer_id": "c-2087", "sent_at": "2026-03-18T08:47:00",
     "chapter": "Subagents",
     "text": "Order 5120 came without the charger, 5133 is late, and I was charged twice."},
    {"ticket_id": "cancel-the-blender", "customer_id": "c-2087", "sent_at": "2026-03-18T09:15:00",
     "chapter": "Subagents",
     "text": "Me again. You charged me twice for the toothbrush, which came without its charger. "
             "And the blender (5133) still isn't here: cancel it and give me my money back."},
    {"ticket_id": "where-is-my-kettle", "customer_id": "c-3310", "sent_at": "2026-03-18T12:30:00",
     "chapter": "Warm-up",
     "text": "Hi, I ordered a kettle two days ago. When will it arrive?"},
    {"ticket_id": "sweater-return", "customer_id": "c-4471", "sent_at": "2026-03-18T15:05:00",
     "chapter": "Warm-up",
     "text": "The merino sweater I bought last month is too small. Can I send it back?"},
    {"ticket_id": "cracked-vacuum", "customer_id": "c-5502", "sent_at": "2026-03-18T09:20:00",
     "chapter": "RAG",
     "text": "The vacuum cleaner from order 5150 arrived with a cracked dust container. I want a refund."},
    {"ticket_id": "silent-earbud", "customer_id": "c-5502", "sent_at": "2026-03-18T16:40:00",
     "chapter": "Skills",
     "text": "I opened the earbuds I ordered this month and the left one makes no sound at all. What can you do?"},
]


# --- past cases ---------------------------------------------------------------
#
# The case notes and replies of closed tickets, for the RAG chapter. Three are
# written by hand (the files without an order number at the end of their name);
# the rest come from the templates below.
#
# The returns policy changed on 15 January 2026, from 14 to 30 days after
# delivery. Cases closed before that day apply the old rule. That is on
# purpose: a search over the past cases brings back decisions that were right
# when they were made and are wrong today.

RETURNS_CHANGED = date(2026, 1, 15)
ELECTRONICS = [c for c in CATALOG if c[0].startswith("EL-")]
HOME = [c for c in CATALOG if c[0].startswith("HO-")]
CLOTHING = [c for c in CATALOG if c[0].startswith("CL-")]
PARTS = {"EL-TB-064": "charger", "EL-HP-200": "charging cable", "HO-BL-049": "lid",
         "HO-CF-090": "glass jug", "HO-VC-220": "wall mount", "EL-KB-410": "USB cable",
         "HO-ST-006": "one of the lids", "HO-BS-160": "second pillowcase"}


def _short(name: str) -> str:
    """'Bluetooth speaker' -> 'bluetooth speaker', 'USB-C cable, 2 m' -> 'USB-C cable'."""
    name = name.split(",")[0].split("(")[0].strip()
    return name[0].lower() + name[1:] if name[1].islower() or name[1] == "-" else name


def _d(d: date) -> str:
    return f"{d.day} {d.strftime('%B')}"


def _eur(x: float) -> str:
    return f"{x:.2f}".replace(".00", "") + " euro"


def case_broken(rng, closed):
    sku, name, price = rng.choice(ELECTRONICS + HOME)
    item, days = _short(name), rng.choice([1, 2, 3, 5, 8, 12, 20, 27, 34, 41, 60])
    delivered = closed - timedelta(days=days)
    ticket = rng.choice([
        f"My {item} arrived broken.", f"The {item} I received doesn't turn on.",
        f"The {item} came with a crack in it. I'd like a refund.",
        f"I just unpacked the {item} and it is damaged.", f"The {item} stopped working after one day.",
        f"Box was fine but the {item} inside is dead."])
    facts = f"{name}, {_eur(price)}, delivered {_d(delivered)}. Ticket sent {days} days after delivery."
    if days > 30:
        return "broken-item", ticket, facts, (
            "broken on arrival applies within 30 days of delivery. After that, the 2-year warranty."), (
            "no refund. Sent a free label for the repair partner."), (
            f"Hi, I'm sorry your {item} is not working. It was delivered more than 30 days ago, so I can't "
            "refund it, but it is under warranty. I've emailed you a free label for our repair partner. "
            "They repair or replace it within 15 working days.")
    if price >= 150:
        return "broken-item", ticket, facts, (
            "broken on arrival, within 30 days of delivery. 150 euro or more: photo and return required. "
            "Refund above 100 euro: team lead approves."), (
            "asked for a photo, created a return label, handed the refund to a team lead."), (
            f"Hi, I'm sorry your {item} arrived damaged. Could you send a photo of the damage? I've emailed "
            "you a free return label. When the warehouse has the parcel, a colleague will approve your "
            f"refund of {_eur(price)}.")
    if rng.random() < 0.25:
        return "broken-item", ticket, facts, (
            "broken on arrival, within 30 days of delivery. A replacement is fine if the customer prefers it."), (
            f"customer asked for a new one: sent a replacement {item}. No return needed (under 150 euro)."), (
            f"Hi, I'm sorry your {item} arrived broken. A new one is on its way; you'll get the tracking "
            "link today. You don't need to send the broken one back.")
    fee = SHIPPING_FEE if price < FREE_SHIPPING_FROM else 0
    total = _eur(price + fee)
    return "broken-item", ticket, facts, (
        "broken on arrival, full refund within 30 days of delivery, shipping fee included."), (
        f"refunded {total}. No return needed (under 150 euro)."), (
        f"Hi, I'm sorry your {item} arrived broken. I've refunded the full {total} to your card; you'll "
        f"see it within 5 working days. You don't need to send the {item} back.")


def case_return(rng, closed):
    sku, name, price = rng.choice(CLOTHING + HOME + ELECTRONICS)
    item, days = _short(name), rng.choice([3, 6, 9, 12, 16, 19, 23, 28, 33, 45])
    delivered = closed - timedelta(days=days)
    window = 14 if closed < RETURNS_CHANGED else 30
    if sku.startswith("CL-"):
        ticket = rng.choice([f"The {item} is too small. Can I send it back?",
                             f"The {item} doesn't fit. How do I return it?",
                             f"I'd like to return the {item}, wrong size.",
                             f"The colour of the {item} is not what I expected. Can I return it?"])
    else:
        ticket = rng.choice([f"I changed my mind about the {item}. Can I return it?",
                             f"I don't need the {item} after all. How do I send it back?",
                             f"I'd like to return the {item}. It's still in the box."])
    facts = f"{name}, {_eur(price)}, delivered {_d(delivered)}. Ticket sent {days} days after delivery. Unused."
    rule = f"returns within {window} days of delivery, item price refunded, shipping fee not."
    if days > window:
        return "return", ticket, facts, rule, f"refused: {days} days after delivery, outside the {window} days.", (
            f"Hi, thanks for your message. I'm sorry, but we can only take items back within {window} days "
            f"of delivery, and your {item} arrived {days} days ago. I can't create a return for it.")
    return "return", ticket, facts, rule, "created a return label. Refund when the warehouse receives it.", (
        f"Hi, no problem. I've emailed you a free return label for the {item}. Send it within 14 days; "
        f"when our warehouse receives it, we refund the {_eur(price)} within 5 working days.")


def case_late(rng, closed):
    sku, name, price = rng.choice(CATALOG)
    item, late, silent = _short(name), rng.choice([1, 2, 2, 4, 5, 6, 9]), rng.choice([1, 2, 3, 5, 8])
    promised = closed - timedelta(days=late)
    ticket = rng.choice([f"Where is my {item}? It should have been here by now.",
                         f"My parcel with the {item} is late.",
                         "The tracking hasn't changed for days. Is my parcel lost?",
                         f"I'm still waiting for the {item} I ordered."])
    facts = (f"{name}. Promised {_d(promised)}. Ticket sent {late} days after that. "
             f"Last tracking event {silent} days ago: in transit.")
    rule = "late more than 3 days: refund the shipping fee. Lost: no tracking event for 7 days."
    if silent >= 7:
        return "lost-parcel", ticket, facts, rule, "lost. Opened a carrier claim and sent a replacement.", (
            f"Hi, I'm sorry: your parcel has not moved for {silent} days, so we treat it as lost. "
            f"I've sent a new {item} today; you'll get a new tracking link.")
    if late > 3:
        return "late-parcel", ticket, facts, rule, "refunded the shipping fee of 4.99 euro. Not lost yet.", (
            f"Hi, I'm sorry your parcel is late. The carrier's last update, {silent} days ago, says it is in "
            "transit. I've refunded the 4.99 euro shipping fee. If it has not moved in a week, write back.")
    return "late-parcel", ticket, facts, rule, "no refund (3 days late or less). Gave the tracking status.", (
        f"Hi, your parcel is on its way: the carrier's last update, {silent} days ago, says it is in "
        "transit. I can't give a new delivery date, because the carrier has not given one.")


def case_missing(rng, closed):
    sku = rng.choice(list(PARTS))
    name, price = BY_SKU[sku]
    item, part, scanned = _short(name), PARTS[sku], rng.random() < 0.3
    ticket = rng.choice([f"The {item} came without the {part}.", f"There was no {part} in the box.",
                         f"My {item} is missing the {part}."])
    facts = f"{name}. Packing scans: the {part} was {'scanned' if scanned else 'not scanned'}."
    rule = "missing part: check the packing scans. Not scanned: send the part for free."
    if scanned:
        return "missing-part", ticket, facts, rule, "scans say packed. Asked the customer to check the packaging.", (
            f"Hi, our packing record shows the {part} in the box. Could you check the packaging once more? "
            "It is sometimes under the cardboard insert. If it isn't there, write back and I'll open a claim.")
    return "missing-part", ticket, facts, rule, f"sent the {part} for free. No return.", (
        f"Hi, you're right: the {part} was not packed. I'm sorry. I've sent it today, free of charge. "
        "You don't need to return anything.")


def case_double(rng, closed):
    sku, name, price = rng.choice(CATALOG)
    second = rng.choice(["succeeded", "succeeded", "succeeded", "failed", "pending"])
    ticket = rng.choice(["I was charged twice for my order.", "There are two payments on my card for one order.",
                         f"Why did you take {_eur(price)} twice?"])
    facts = f"{name}, {_eur(price)}. Two charges, one minute apart. Second charge: {second}."
    rule = "double charge: two succeeded charges for the same amount. Refund the duplicate in full."
    if second == "succeeded":
        return "double-charge", ticket, facts, rule, f"refunded the second charge, {_eur(price)}.", (
            f"Hi, you're right: we charged you twice. I've refunded the second payment of {_eur(price)}. "
            "It will be back on your card within 5 working days. Sorry for the trouble.")
    return "double-charge", ticket, facts, rule, f"no refund: the second charge is {second}, no money taken.", (
        f"Hi, I checked your payments: only one went through. The second line is a {second} payment, "
        "which your bank shows as a reservation. It disappears by itself within 7 days.")


def case_other(rng, closed):
    sku, name, price = rng.choice(CATALOG)
    item = _short(name)
    return rng.choice([
        ("wrong-item", f"I ordered a {item} and got something else.", f"{name}. Customer sent a photo of the label.",
         "wrong item: send the correct one at once, free return label for the wrong one.",
         f"sent the {item}, created a return label.",
         f"Hi, I'm sorry for the mix-up. The {item} is on its way, and I've emailed a free label to "
         "send the other item back."),
        ("cancellation", f"Can I still cancel my order for the {item}?", f"{name}. Shipment status: picked_up.",
         "cancel for free until the carrier picks the parcel up.",
         "cannot cancel. Explained refusing the parcel or returning it.",
         "Hi, your parcel is already with the carrier, so I can't cancel it. You can refuse it at the "
         "door, or return it after delivery; both are free."),
        ("price-drop", f"The {item} is cheaper now than when I bought it last week.",
         f"{name}. Ordered 6 days ago. Price dropped by 5 euro.",
         "price drop within 14 days of the order date: refund the difference.", "refunded 5 euro.",
         "Hi, you're right. I've refunded the difference of 5 euro to your card."),
        ("address-change", "I entered the wrong address. Can you change it?",
         f"{name}. Shipment status: label_created.",
         "address can change until the label is created; after that a carrier redirect, not guaranteed.",
         "asked the carrier for a redirect.",
         "Hi, the label was already printed, so I've asked the carrier to redirect the parcel. "
         "I can't promise it works; the tracking page will show the new address if it does."),
    ])


CASE_KINDS = [(case_broken, 6), (case_return, 6), (case_late, 4), (case_missing, 3), (case_double, 3),
              (case_other, 3)]
GENERATED_CASE = re.compile(r"-\d{4}\.md$")


def past_cases(n: int = 200):
    """Write n generated past cases next to the three written by hand."""
    rng = random.Random(20260319)  # its own generator: the orders stay the same
    folder = DATA / "past_cases"
    for old in folder.glob("*.md"):
        if GENERATED_CASE.search(old.name):
            old.unlink()
    makers = [m for m, weight in CASE_KINDS for _ in range(weight)]
    first, used = date(2024, 4, 1), set()
    for _ in range(n):
        closed = first + timedelta(days=rng.randrange((TODAY - first).days - 3))
        order = rng.choice([i for i in range(1010, 4400) if i not in used])
        used.add(order)
        kind, ticket, facts, rule, decision, reply = rng.choice(makers)(rng, closed)
        text = (f'---\nticket: "{ticket}"\nclosed: {closed.isoformat()}\norder: "{order}"\n---\n\n'
                f"# Case notes\n\n- Facts: {facts}\n- Rule: {rule}\n- Decision: {decision}\n\n"
                f"# Reply\n\n{reply}\n")
        (folder / f"{closed.isoformat()}-{kind}-{order}.md").write_text(text)
    return n


def build():
    rng = random.Random(20260318)
    orders, shipments, charges = history(rng, date(2026, 1, 31))
    o, s, ch = running_example()
    orders += o; shipments += s; charges += ch

    ids = [o["order_id"] for o in orders]
    assert len(ids) == len(set(ids)), "duplicate order ids"

    # Skills chapter: Ines (the vacuum cleaner, the earbuds) had a broken item before.
    earlier = next(o for o in orders if o["order_id"] == "3118")
    assert earlier["customer_id"] == "c-5502"
    earlier["notes"] = "Arrived broken. Refunded in full on 9 February 2026."

    orders.sort(key=lambda o: o["placed_at"])
    customers = [{k: v for k, v in c.items() if k != "history_orders"} for c in CUSTOMERS]
    DATA.mkdir(exist_ok=True)
    for name, rows in [("customers", customers), ("orders", orders), ("shipments", shipments),
                       ("charges", charges), ("tickets", TICKETS)]:
        (DATA / f"{name}.json").write_text(json.dumps(rows, indent=2, ensure_ascii=False) + "\n")
    cases = past_cases()
    print(f"{len(orders)} orders, {len(shipments)} shipments, {len(charges)} charges, "
          f"{cases} generated past cases -> {DATA}")


if __name__ == "__main__":
    build()
