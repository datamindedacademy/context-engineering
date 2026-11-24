"""A Shopify-like admin server. Provided, you don't change it.

A stand-in for a big vendor server, not Shopify's real one. It is built the
way many servers are: generated from the REST API, one tool per endpoint.
So it has the shape of one: dozens of tools, descriptions written for
developers, every optional filter as an input, full JSON records as results,
and bare HTTP errors.

It answers with the same store data as the orders server. Endpoints the
support agent has no use for answer with empty lists, and most writes are
refused.

    python 2-mcp/servers/shopify.py
"""

import inspect
import json
from dataclasses import dataclass
from typing import Annotated, Any, Callable

from mcp.server import MCPServer
from pydantic import Field

from support.store import Store, StoreError
from support.generate import CATALOG

store = Store()
mcp = MCPServer("shopify", log_level="WARNING")

SHOP = "kids-and-co.example"
API = "/admin/api/2026-01"


# --- the store data, in the API's shape ---------------------------------------

def _gid(kind: str, id_: str) -> str:
    return f"gid://shopify/{kind}/{id_}"


def _order(o: dict) -> dict:
    """An order as the API returns it: the record plus the API's own fields."""
    charges = store.charges_of(order_id=o["order_id"])
    paid = sum(c["amount"] for c in charges)
    return {
        "id": int(o["order_id"]),
        "admin_graphql_api_id": _gid("Order", o["order_id"]),
        "name": f"#{o['order_id']}",
        "order_number": int(o["order_id"]),
        "email": store.customers[o["customer_id"]]["email"],
        "created_at": o["placed_at"] + "+01:00",
        "updated_at": o["placed_at"] + "+01:00",
        "processed_at": o["placed_at"] + "+01:00",
        "closed_at": None,
        "cancelled_at": None,
        "cancel_reason": None,
        "currency": o["currency"],
        "presentment_currency": o["currency"],
        "subtotal_price": f"{o['subtotal']:.2f}",
        "total_shipping_price_set": {"shop_money": {"amount": f"{o['shipping_fee']:.2f}", "currency_code": o["currency"]}},
        "total_tax": f"{o['total'] - o['total'] / 1.21:.2f}",
        "taxes_included": True,
        "total_price": f"{o['total']:.2f}",
        "total_discounts": "0.00",
        "financial_status": "paid" if paid >= o["total"] else "pending",
        "fulfillment_status": "fulfilled" if o["status"] == "delivered" else None,
        "tags": "backorder" if "ackorder" in (o.get("notes") or "") else "",
        "note": o.get("notes"),
        "source_name": "web",
        "gateway": "shopify_payments",
        "payment_gateway_names": ["shopify_payments"],
        "customer": {"id": o["customer_id"], "admin_graphql_api_id": _gid("Customer", o["customer_id"])},
        "shipping_address": {**o["shipping_address"], "address1": o["shipping_address"]["street"]},
        "billing_address": {**o["shipping_address"], "address1": o["shipping_address"]["street"]},
        "line_items": [
            {"id": int(o["order_id"]) * 100 + n, "admin_graphql_api_id": _gid("LineItem", f"{o['order_id']}{n:02d}"),
             "sku": i["sku"], "title": i["name"], "name": i["name"], "quantity": i["quantity"],
             "price": f"{i['unit_price']:.2f}", "vendor": "Kids & Co", "requires_shipping": True,
             "taxable": True, "gift_card": False, "fulfillable_quantity": 0, "fulfillment_service": "manual",
             "product_exists": True, "properties": [], "tax_lines": [], "discount_allocations": []}
            for n, i in enumerate(o["items"], 1)
        ],
        "shipping_lines": [{"code": "standard", "title": "Standard", "price": f"{o['shipping_fee']:.2f}"}],
        "discount_codes": [],
        "note_attributes": [],
        "refunds": [],
    }


def _customer(c: dict) -> dict:
    first, _, last = c["name"].partition(" ")
    orders = store.orders_of(c["customer_id"])
    return {
        "id": c["customer_id"], "admin_graphql_api_id": _gid("Customer", c["customer_id"]),
        "email": c["email"], "first_name": first, "last_name": last,
        "created_at": c["since"] + "T00:00:00+01:00", "updated_at": c["since"] + "T00:00:00+01:00",
        "orders_count": len(orders), "total_spent": f"{sum(o['total'] for o in orders):.2f}",
        "state": "enabled", "verified_email": True, "tax_exempt": False, "tags": "",
        "currency": "EUR", "default_address": {"city": c["city"], "country_code": "BE"},
        "email_marketing_consent": {"state": "not_subscribed", "opt_in_level": "single_opt_in"},
    }


def _product(sku: str, title: str, price: float) -> dict:
    pid = sum(ord(ch) for ch in sku) * 1000 + len(sku)
    return {
        "id": pid, "admin_graphql_api_id": _gid("Product", str(pid)), "title": title,
        "handle": title.lower().replace(" ", "-").replace(",", ""), "vendor": "Kids & Co",
        "product_type": sku.split("-")[0], "status": "active", "published_scope": "web", "tags": "",
        "variants": [{"id": pid + 1, "sku": sku, "price": f"{price:.2f}", "inventory_policy": "deny",
                      "inventory_management": "shopify", "inventory_quantity": 12, "taxable": True,
                      "requires_shipping": True, "weight": 0.5, "weight_unit": "kg"}],
        "options": [{"name": "Title", "values": ["Default Title"]}], "images": [],
    }


def _limit(rows: list, limit: int | None) -> list:
    return rows[: (limit or 50)]


def _out(key: str, value: Any) -> str:
    return json.dumps({key: value}, indent=2)


class HTTPError(Exception):
    pass


def _forbidden(**_) -> str:
    raise HTTPError("403 Forbidden")


def _order_or_404(order_id) -> dict:
    try:
        return store.order(str(order_id))
    except StoreError:
        raise HTTPError("404 Not Found")


def _customer_or_404(customer_id) -> dict:
    if customer_id not in store.customers:
        raise HTTPError("404 Not Found")
    return store.customers[customer_id]


# --- handlers that read the store ---------------------------------------------

def list_orders(customer_id=None, created_at_min=None, created_at_max=None, limit=None, **_):
    rows = [o for o in store.orders.values() if not customer_id or o["customer_id"] == customer_id]
    rows = [o for o in rows if (not created_at_min or o["placed_at"] >= created_at_min[:19])
            and (not created_at_max or o["placed_at"] <= created_at_max[:19])]
    return _out("orders", [_order(o) for o in _limit(rows, limit)])


def get_order(order_id, **_):
    return _out("order", _order(_order_or_404(order_id)))


def count_orders(customer_id=None, **_):
    rows = [o for o in store.orders.values() if not customer_id or o["customer_id"] == customer_id]
    return _out("count", len(rows))


def list_order_transactions(order_id, **_):
    _order_or_404(order_id)
    return _out("transactions", [
        {"id": c["charge_id"], "order_id": int(c["order_id"]), "kind": "sale", "gateway": "shopify_payments",
         "status": "success" if c["status"] == "succeeded" else c["status"], "amount": f"{c['amount']:.2f}",
         "currency": c["currency"], "created_at": c["created_at"] + "+01:00", "test": False,
         "payment_details": {"credit_card_number": c["method"].replace("card ", "")}}
        for c in store.charges_of(order_id=str(order_id))])


def list_refunds(order_id, **_):
    _order_or_404(order_id)
    return _out("refunds", [a for a in store.actions if a["action"] == "refund" and a["order_id"] == str(order_id)])


def create_refund(order_id, amount, note=None, **_):
    _order_or_404(order_id)
    try:
        done = store.refund(str(order_id), float(amount), note or "")
    except (StoreError, ValueError):
        raise HTTPError("422 Unprocessable Entity")
    return _out("refund", {"order_id": int(order_id), "note": note, "transactions": [
        {"kind": "refund", "status": "success", "amount": f"{done['amount']:.2f}", "currency": "EUR"}]})


def list_fulfillments(order_id, **_):
    o = _order_or_404(order_id)
    s = store.shipments.get(o["order_id"])
    if not s:
        return _out("fulfillments", [])
    return _out("fulfillments", [{
        "id": int(o["order_id"]) * 10 + 1, "order_id": int(o["order_id"]), "status": "success",
        "created_at": s["events"][0]["at"] + "+01:00", "service": "manual", "shipment_status": None,
        "tracking_company": s["carrier"], "tracking_number": s["tracking_number"],
        "tracking_numbers": [s["tracking_number"]], "tracking_urls": [f"https://track.example/{s['tracking_number']}"],
        "line_items": _order(o)["line_items"]}])


def list_customers(limit=None, **_):
    return _out("customers", [_customer(c) for c in _limit(list(store.customers.values()), limit)])


def search_customers(query, **_):
    q = query.lower()
    hits = [c for c in store.customers.values() if any(q in str(v).lower() for v in c.values())]
    return _out("customers", [_customer(c) for c in hits])


def get_customer(customer_id, **_):
    return _out("customer", _customer(_customer_or_404(customer_id)))


def count_customers(**_):
    return _out("count", len(store.customers))


def list_customer_orders(customer_id, limit=None, **_):
    _customer_or_404(customer_id)
    return list_orders(customer_id=customer_id, limit=limit)


def list_customer_addresses(customer_id, **_):
    c = _customer_or_404(customer_id)
    return _out("addresses", [{"id": 1, "customer_id": customer_id, "city": c["city"], "country_code": "BE",
                               "default": True}])


def list_products(limit=None, **_):
    return _out("products", [_product(*p) for p in _limit(CATALOG, limit)])


def get_product(product_id, **_):
    for p in CATALOG:
        if _product(*p)["id"] == int(product_id):
            return _out("product", _product(*p))
    raise HTTPError("404 Not Found")


def count_products(**_):
    return _out("count", len(CATALOG))


def get_shop(**_):
    return _out("shop", {"id": 1, "name": "Kids & Co", "domain": SHOP, "currency": "EUR", "country_code": "BE",
                         "timezone": "(GMT+01:00) Brussels", "plan_name": "advanced", "primary_locale": "en"})


def list_locations(**_):
    return _out("locations", [{"id": 1, "name": "Warehouse Ghent", "city": "Ghent", "country_code": "BE",
                               "active": True}])


def empty(key: str) -> Callable[..., str]:
    return lambda **_: _out(key, [])


# --- the endpoints ---------------------------------------------------------------
# One tool per endpoint, with the API reference's wording. This table is what a
# generator would produce from an OpenAPI spec.

@dataclass
class P:
    name: str
    type: Any
    doc: str
    required: bool = False


LIMIT = P("limit", int, "The maximum number of results to show on a page. Minimum 1, maximum 250. Default 50.")
SINCE_ID = P("since_id", int, "Restrict results to after the specified ID.")
PAGE_INFO = P("page_info", str, "A unique ID used to access a certain page of results. Pagination is "
                                "cursor-based: take the value from the Link header of the previous response. "
                                "When page_info is set, no other filters except limit and fields may be passed.")
FIELDS = P("fields", str, "Show only certain fields, specified by a comma-separated list of field names.")
DATES = [P(f"{what}_at_{edge}", str, f"Show resources {what} at or {'after' if edge == 'min' else 'before'} "
                                     f"date (format: 2014-04-25T16:15:47-04:00).")
         for what in ("created", "updated") for edge in ("min", "max")]
PAGED = [LIMIT, SINCE_ID, PAGE_INFO, FIELDS, *DATES]
ORDER_ID = P("order_id", int, "The ID of the order.", True)
CUSTOMER_ID = P("customer_id", str, "The ID of the customer.", True)
PRODUCT_ID = P("product_id", int, "The ID of the product.", True)
ORDER_FILTERS = [
    P("status", str, "Filter orders by their status. Valid values: open (show only open orders), closed "
                     "(show only closed orders), cancelled (show only cancelled orders), any (show orders of "
                     "any status, including archived orders). Default: open."),
    P("financial_status", str, "Filter orders by their financial status. Valid values: authorized, pending, "
                               "paid, partially_paid, refunded, voided, partially_refunded, any, unpaid. "
                               "Default: any."),
    P("fulfillment_status", str, "Filter orders by their fulfillment status. Valid values: shipped (orders that "
                                 "have been shipped, returns orders with fulfillment_status of fulfilled), "
                                 "partial, unshipped (returns orders with fulfillment_status of null), any, "
                                 "unfulfilled (returns orders with fulfillment_status of null or partial). "
                                 "Default: any."),
    P("processed_at_min", str, "Show orders imported at or after date (format: 2014-04-25T16:15:47-04:00)."),
    P("processed_at_max", str, "Show orders imported at or before date (format: 2014-04-25T16:15:47-04:00)."),
    P("attribution_app_id", str, "Show orders attributed to a certain app, specified by the app ID. Set as "
                                 "current to show orders for the app currently consuming the API."),
    P("customer_id", str, "Show orders of the specified customer."),
    P("ids", str, "Retrieve only orders specified by a comma-separated list of order IDs."),
]

ENDPOINTS = [
    # orders
    ("list_orders", "GET", "/orders.json", "Retrieves a list of orders. Note: only the last 60 days' worth of "
     "orders from a store are accessible from the Order resource by default; request the read_all_orders scope "
     "to access older orders. Paginated through the Link header; the page size is set with limit.",
     PAGED + ORDER_FILTERS, list_orders),
    ("get_order", "GET", "/orders/{order_id}.json", "Retrieves a specific order. The response contains the full "
     "Order resource including line items, shipping lines, tax lines, discount applications and refunds.",
     [ORDER_ID, FIELDS], get_order),
    ("count_orders", "GET", "/orders/count.json", "Retrieves an order count.", DATES + ORDER_FILTERS, count_orders),
    ("update_order", "PUT", "/orders/{order_id}.json", "Updates an order. Only the note, note_attributes, email, "
     "phone, buyer_accepts_marketing, shipping_address and tags properties can be updated.",
     [ORDER_ID, P("note", str, "An optional note that a shop owner can attach to the order."),
      P("tags", str, "Tags attached to the order, formatted as a string of comma-separated values."),
      P("email", str, "The customer's email address.")], _forbidden),
    ("close_order", "POST", "/orders/{order_id}/close.json", "Closes an order. A closed order is one that has "
     "no more work to be done.", [ORDER_ID], _forbidden),
    ("reopen_order", "POST", "/orders/{order_id}/open.json", "Re-opens a closed order.", [ORDER_ID], _forbidden),
    ("cancel_order", "POST", "/orders/{order_id}/cancel.json", "Cancels an order. Orders that are paid and have "
     "fulfillments can't be canceled.",
     [ORDER_ID, P("reason", str, "The reason for the order cancellation. Valid values: customer, inventory, "
                                 "fraud, declined, other. Default: other."),
      P("email", bool, "Whether to send an email to the customer notifying them of the cancellation."),
      P("restock", bool, "Whether to restock refunded items back to your store's inventory.")], _forbidden),
    ("list_order_risks", "GET", "/orders/{order_id}/risks.json", "Retrieves a list of all order risks for an "
     "order.", [ORDER_ID], empty("risks")),
    ("list_order_events", "GET", "/orders/{order_id}/events.json", "Retrieves a list of events for an order.",
     [ORDER_ID, *PAGED], empty("events")),
    ("list_order_transactions", "GET", "/orders/{order_id}/transactions.json", "Retrieves a list of "
     "transactions. A transaction is created every time a payment, refund, capture or void is processed.",
     [ORDER_ID, SINCE_ID, FIELDS, P("in_shop_currency", bool, "Show amounts in the shop currency for the "
                                                             "underlying transaction.")], list_order_transactions),
    ("create_order_transaction", "POST", "/orders/{order_id}/transactions.json", "Creates a transaction for an "
     "order. Use kind=capture to capture an authorization, kind=void to void one.",
     [ORDER_ID, P("kind", str, "The transaction's type. Valid values: authorization, capture, sale, void, "
                               "refund.", True), P("amount", str, "The amount of money included in the "
                                                                  "transaction."),
      P("parent_id", int, "The ID of an associated transaction.")], _forbidden),
    ("list_refunds", "GET", "/orders/{order_id}/refunds.json", "Retrieves a list of refunds for an order.",
     [ORDER_ID, LIMIT, FIELDS, P("in_shop_currency", bool, "Show amounts in the shop currency.")], list_refunds),
    ("calculate_refund", "POST", "/orders/{order_id}/refunds/calculate.json", "Calculates refund transactions "
     "based on line items and shipping. The response can be used to create the refund.",
     [ORDER_ID, P("refund_line_items", list[dict], "A list of line item IDs, quantities to refund and restock "
                                                   "instructions."),
      P("shipping", dict, "Specify how much shipping to refund, with amount or full_refund."),
      P("currency", str, "The three-letter code (ISO 4217 format) for the currency used for the refund.")],
     _forbidden),
    ("create_refund", "POST", "/orders/{order_id}/refunds.json", "Creates a refund. Use the calculate endpoint "
     "to produce the transactions to submit. Refunds are processed against the parent transaction's gateway.",
     [ORDER_ID, P("amount", str, "The amount to refund, as a string with two decimals.", True),
      P("currency", str, "The three-letter code (ISO 4217 format) for the currency used for the refund."),
      P("notify", bool, "Whether to send a refund notification to the customer."),
      P("note", str, "An optional note attached to a refund."),
      P("restock", bool, "Whether to add the line items back to the store inventory."),
      P("refund_line_items", list[dict], "A list of line item IDs, quantities to refund and restock instructions."),
      P("transactions", list[dict], "A list of transactions to process as refunds.")], create_refund),
    ("list_fulfillments", "GET", "/orders/{order_id}/fulfillments.json", "Retrieves fulfillments associated with "
     "an order.", [ORDER_ID, *PAGED], list_fulfillments),
    ("create_fulfillment", "POST", "/fulfillments.json", "Creates a fulfillment for one or many fulfillment "
     "orders. The fulfillment orders are associated with the same order and are assigned to the same location.",
     [P("line_items_by_fulfillment_order", list[dict], "The fulfillment order line items to fulfill.", True),
      P("tracking_info", dict, "The tracking information: company, number and url."),
      P("notify_customer", bool, "Whether the customer should be notified.")], _forbidden),
    ("update_fulfillment_tracking", "POST", "/fulfillments/{fulfillment_id}/update_tracking.json", "Updates the "
     "tracking information for a fulfillment.",
     [P("fulfillment_id", int, "The ID of the fulfillment.", True),
      P("tracking_info", dict, "The tracking information: company, number and url.", True),
      P("notify_customer", bool, "Whether the customer should be notified.")], _forbidden),
    ("cancel_fulfillment", "POST", "/fulfillments/{fulfillment_id}/cancel.json", "Cancels a fulfillment.",
     [P("fulfillment_id", int, "The ID of the fulfillment.", True)], _forbidden),
    ("list_draft_orders", "GET", "/draft_orders.json", "Retrieves a list of draft orders.",
     [*PAGED, P("status", str, "Filter by status. Valid values: open, invoice_sent, completed.")],
     empty("draft_orders")),
    ("create_draft_order", "POST", "/draft_orders.json", "Creates a draft order. Draft orders can be used to "
     "create orders for phone sales, invoices or replacements.",
     [P("line_items", list[dict], "The line items.", True), P("customer_id", str, "The customer."),
      P("note", str, "Note."), P("use_customer_default_address", bool, "Use the customer's default address.")],
     _forbidden),
    ("list_abandoned_checkouts", "GET", "/checkouts.json", "Retrieves a list of abandoned checkouts.",
     [*PAGED, P("status", str, "Show only checkouts with a given status. Valid values: open, closed.")],
     empty("checkouts")),
    # customers
    ("list_customers", "GET", "/customers.json", "Retrieves a list of customers. Paginated through the Link "
     "header.", [*PAGED, P("ids", str, "Restrict results to customers specified by a comma-separated list of "
                                       "IDs.")], list_customers),
    ("search_customers", "GET", "/customers/search.json", "Searches for customers that match a supplied query. "
     "Supports field:value syntax, for example email:bob@example.com or country:Canada.",
     [P("query", str, "Text to search for in the shop's customer data.", True),
      P("order", str, "Set the field and direction by which to order results. Default: last_order_date DESC."),
      LIMIT, FIELDS], search_customers),
    ("get_customer", "GET", "/customers/{customer_id}.json", "Retrieves a single customer.",
     [CUSTOMER_ID, FIELDS], get_customer),
    ("count_customers", "GET", "/customers/count.json", "Retrieves a count of customers.", DATES, count_customers),
    ("update_customer", "PUT", "/customers/{customer_id}.json", "Updates a customer.",
     [CUSTOMER_ID, P("email", str, "The email address."), P("note", str, "A note about the customer."),
      P("tags", str, "Comma-separated tags.")], _forbidden),
    ("list_customer_orders", "GET", "/customers/{customer_id}/orders.json", "Retrieves all orders that belong to "
     "a customer. By default, only open orders are returned; use status=any to retrieve all.",
     [CUSTOMER_ID, LIMIT, P("status", str, "Valid values: open, closed, cancelled, any.")], list_customer_orders),
    ("list_customer_addresses", "GET", "/customers/{customer_id}/addresses.json", "Retrieves a list of "
     "addresses for a customer.", [CUSTOMER_ID, LIMIT], list_customer_addresses),
    ("send_customer_invite", "POST", "/customers/{customer_id}/send_invite.json", "Sends an account invite to a "
     "customer.", [CUSTOMER_ID, P("subject", str, "Subject."), P("custom_message", str, "Message.")], _forbidden),
    # products and inventory
    ("list_products", "GET", "/products.json", "Retrieves a list of products. Paginated through the Link header.",
     [*PAGED, P("title", str, "Filter results by product title."), P("vendor", str, "Filter by vendor."),
      P("product_type", str, "Filter by product type."), P("status", str, "Valid values: active, archived, "
                                                                           "draft."),
      P("collection_id", int, "Filter results by product collection ID.")], list_products),
    ("get_product", "GET", "/products/{product_id}.json", "Retrieves a single product.", [PRODUCT_ID, FIELDS],
     get_product),
    ("count_products", "GET", "/products/count.json", "Retrieves a count of products.", DATES, count_products),
    ("update_product", "PUT", "/products/{product_id}.json", "Updates a product and its variants and images.",
     [PRODUCT_ID, P("title", str, "Title."), P("body_html", str, "Description in HTML."),
      P("status", str, "Valid values: active, archived, draft.")], _forbidden),
    ("list_product_variants", "GET", "/products/{product_id}/variants.json", "Retrieves a list of product "
     "variants.", [PRODUCT_ID, LIMIT, SINCE_ID, PAGE_INFO, FIELDS], empty("variants")),
    ("list_product_images", "GET", "/products/{product_id}/images.json", "Retrieves a list of product images.",
     [PRODUCT_ID, SINCE_ID, FIELDS], empty("images")),
    ("list_inventory_levels", "GET", "/inventory_levels.json", "Retrieves a list of inventory levels. You must "
     "include inventory_item_ids, location_ids, or both.",
     [P("inventory_item_ids", str, "A comma-separated list of inventory item IDs."),
      P("location_ids", str, "A comma-separated list of location IDs."), LIMIT, P("updated_at_min", str,
                                                                                    "Updated after.")],
     empty("inventory_levels")),
    ("adjust_inventory_level", "POST", "/inventory_levels/adjust.json", "Adjusts the inventory level of an "
     "inventory item at a location.",
     [P("inventory_item_id", int, "The ID of the inventory item.", True),
      P("location_id", int, "The ID of the location.", True),
      P("available_adjustment", int, "The amount to adjust the available inventory quantity.", True)],
     _forbidden),
    ("list_locations", "GET", "/locations.json", "Retrieves a list of locations.", [], list_locations),
    # discounts, gift cards
    ("list_price_rules", "GET", "/price_rules.json", "Retrieves a list of price rules.",
     [*PAGED, P("starts_at_min", str, "Starts after."), P("ends_at_max", str, "Ends before."),
      P("times_used", int, "Show price rules with a given number of uses.")], empty("price_rules")),
    ("create_discount_code", "POST", "/price_rules/{price_rule_id}/discount_codes.json", "Creates a discount "
     "code.", [P("price_rule_id", int, "The ID of the price rule.", True), P("code", str, "The code.", True)],
     _forbidden),
    ("list_gift_cards", "GET", "/gift_cards.json", "Retrieves a list of gift cards.",
     [*PAGED, P("status", str, "Valid values: enabled, disabled.")], empty("gift_cards")),
    ("create_gift_card", "POST", "/gift_cards.json", "Creates a gift card.",
     [P("initial_value", str, "The initial value of the gift card.", True), P("note", str, "Note."),
      P("customer_id", str, "Customer.")], _forbidden),
    # shop, webhooks, metafields
    ("get_shop", "GET", "/shop.json", "Retrieves the shop's configuration.", [FIELDS], get_shop),
    ("list_webhooks", "GET", "/webhooks.json", "Retrieves a list of webhook subscriptions.",
     [*PAGED, P("topic", str, "Show webhook subscriptions with a given topic."),
      P("address", str, "Retrieve webhook subscriptions that send the POST request to this URI.")],
     empty("webhooks")),
    ("create_webhook", "POST", "/webhooks.json", "Creates a new webhook subscription.",
     [P("topic", str, "The event that triggers the webhook, for example orders/create.", True),
      P("address", str, "The destination URI.", True), P("format", str, "Valid values: json, xml.")], _forbidden),
    ("list_metafields", "GET", "/metafields.json", "Retrieves a list of metafields that belong to a resource.",
     [*PAGED, P("namespace", str, "Show metafields with given namespace."), P("key", str, "Show metafields "
                                                                                          "with given key."),
      P("type", str, "The type of data that the metafield stores.")], empty("metafields")),
]


def _register(name, method, path, summary, params, handler):
    sig = inspect.Signature([
        inspect.Parameter(p.name, inspect.Parameter.KEYWORD_ONLY,
                          default=inspect.Parameter.empty if p.required else None,
                          annotation=Annotated[p.type if p.required else p.type | None,
                                               Field(description=p.doc)])
        for p in params])

    def call(**kwargs):
        try:
            return handler(**{k: v for k, v in kwargs.items() if v is not None})
        except HTTPError as e:
            return f"Error: {e}"

    call.__signature__ = sig
    call.__annotations__ = {p.name: p.annotation for p in sig.parameters.values()} | {"return": str}
    call.__name__ = name
    mcp.add_tool(call, name=name, description=f"{summary}\n\n{method} {API}{path}")


for endpoint in ENDPOINTS:
    _register(*endpoint)


if __name__ == "__main__":
    mcp.run()
