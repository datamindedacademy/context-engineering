~2 min. Back to the support agent. At the top, grey, the orders tool from the first ticket: read_orders takes a customer id and returns the whole order history, 91 orders, about 15,000 tokens. The model then has to find the order in it, and every later turn reads all of it again.

[click] The builder makes a small change to the same tool: it now also takes the item and the month. In the example, today is 18 March 2026, so "last month" is February. The model fills them in from the ticket, "the headphones I ordered last month": headphones, February 2026.

[click] Inside the tool, code finds the order: Lena Vos's orders with that item, placed in that month. That step has one right answer, so it runs in code, not in the model.

[click] The result is the same kind of document, with one row: one order, 4417, placed on 12 February 2026, one pair of over-ear wireless headphones, 89 euro. The other 90 orders never enter the window, and no later turn reads them. The three older orders of the same headphones, 1378, 1428 and 1794, are not in the window to confuse the model.

This is load it just in time: the tool brings in only what the step needs. It is also the fix that the tool-design guide from Part 1 gives: "implement a search_contacts or message_contact tool instead of a list_contacts tool". https://www.anthropic.com/engineering/writing-tools-for-agents

The consultant again: the assistant no longer brings the customer's whole file. It brings the one page you asked about.

Bridge: the right order is in the window. But a ticket takes many turns, and each turn adds to the window again. Where do the facts go?
