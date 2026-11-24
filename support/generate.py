"""Build the store's fixtures. For course maintainers, not for students.

The fixtures are committed, so every student sees the same store. Run this
only when you change the store, then commit the new files:

    cd exercises && uv run python -m support.generate

The tickets' facts come from slides/RUNNING-EXAMPLE.md. Keep the two in sync.
"""

import json
import random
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
]


def build():
    rng = random.Random(20260318)
    orders, shipments, charges = history(rng, date(2026, 1, 31))
    o, s, ch = running_example()
    orders += o; shipments += s; charges += ch

    ids = [o["order_id"] for o in orders]
    assert len(ids) == len(set(ids)), "duplicate order ids"

    orders.sort(key=lambda o: o["placed_at"])
    customers = [{k: v for k, v in c.items() if k != "history_orders"} for c in CUSTOMERS]
    DATA.mkdir(exist_ok=True)
    for name, rows in [("customers", customers), ("orders", orders), ("shipments", shipments),
                       ("charges", charges), ("tickets", TICKETS)]:
        (DATA / f"{name}.json").write_text(json.dumps(rows, indent=2, ensure_ascii=False) + "\n")
    print(f"{len(orders)} orders, {len(shipments)} shipments, {len(charges)} charges -> {DATA}")


if __name__ == "__main__":
    build()
