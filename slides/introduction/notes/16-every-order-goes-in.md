~2 min. The support agent's first ticket. The dashed line links the agent to its own window. A customer writes: "I want a refund for the broken headphones I bought last month." The ticket gives no order number. The harness puts the ticket in the window, on top of the instructions and the tool list.

[click] The agent calls its one tool, the orders tool, for this customer, and the tool returns what it was built to return: the whole order history. That is about 90 orders, about 15,000 tokens. All of it stays in the window, and the model reads it again at every later turn.

[click] The reply is added last: the model writes it at the top of the window, when the window is at its fullest. It says: "These headphones were already refunded in December 2022." The customer asked about last month. The reply closes the request with a fact from another order: the same headphones, bought in 2022 and refunded then. A look-alike, as in the test of Part 2. Last month's order was in the window too, and the instructions give today's date. The model had all it needed, and it took its fact from the wrong entry. More in the window did not help: it gave the model more to mix up.

The consultant again: you asked about one order, the assistant put the customer's whole file in the folder, and the consultant answered from the wrong letter.

This is a known mistake in tool design. A model provider's guide on writing tools gives the same case: a tool that returns all contacts makes the agent read through each one, "wasting its limited context space on irrelevant information". https://www.anthropic.com/engineering/writing-tools-for-agents Sometimes the result does not even fit: a database's tool server returned 28,254 tokens for one security check, more than a coding agent's limit of 25,000 tokens for one tool result, so the call failed (August 2025). https://github.com/supabase/mcp/issues/124

That is the problem the next chapters solve, each with its own method, each on one part of this window, as on the map of the course: the right context at the right time.

Exact values, for the presenter (exercise data): today is 18 March 2026; customer c-1042 (Lena Vos in the fixtures), a customer since 2019; 91 orders; last month's order is order 4417, 12 February 2026, 89.00 euro; the same headphones are in three older orders: 1378 (June 2021), 1428 (September 2021) and 1794 (December 2022), the 2022 order. [verify] In the fixtures today, order 1794 is "delivered" with a succeeded charge, not refunded: the slide needs it as returned and refunded (ask Mario to change the fixture, or change the slide).

Bridge: the support agent still answers from the wrong order, and it does not know this store's rules. The next chapters fix that, one method at a time, starting with RAG. First, the workshop setup.
