~2 min. Extra: a close-up of load it just in time on the support agent's ticket. It belongs with back to the ticket, the Extra before it, which shows this method in one click. At the top, grey, the orders tool from the first ticket: read_orders takes the customer and returns the whole order history, about 90 orders, about 15,000 tokens. The model then has to find the order in it, and every later turn reads all of it again.

[click] The builder makes a small change to the same tool: it now also takes the item and the month. The model fills them in from the ticket, "the broken headphones I bought last month": the headphones, and last month, which today's date in the instructions turns into February.

[click] Inside the tool, code finds the order: this customer's orders with that item, placed in that month. That step has one right answer, so it runs in code, not in the model: do in code what needs no model.

[click] The result is the same kind of document, with one row: one order, last month's order, one pair of over-ear wireless headphones. The other orders never enter the window, and no later turn reads them. The three older orders of the same headphones, the 2022 order among them, are not in the window to confuse the model.

[click] This is load it just in time: the tool brings in only what the step needs. In the small picture of the four methods, its mark is lit: one slab from the data, not the whole stack. It is also the fix that a model provider's tool-design guide gives: "implement a search_contacts or message_contact tool instead of a list_contacts tool". https://www.anthropic.com/engineering/writing-tools-for-agents

The consultant again: the assistant no longer brings the customer's whole file. It brings the one page you asked about.

Exact values, for the presenter (exercise data): today is 18 March 2026, so the month is February 2026; 91 orders in the history; last month's order is order 4417, 12 February 2026, 89.00 euro; the look-alikes are 1378, 1428 and 1794 (the 2022 order).

Bridge: none, this slide stands on its own. If you use it with back to the ticket, go on with the case notes: a ticket takes many turns, and each turn adds to the window again.
