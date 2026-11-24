~2.5 min. The support agent's first ticket. The dashed line links the agent to its own window. Lena Vos, a long-time customer, writes: "The headphones I ordered last month arrived broken." She gives no order number. The harness puts her ticket in the window, on top of the instructions and the tool list.

[click] The agent calls its one tool, the orders tool, for Lena, and the tool returns what it was built to return: the whole order history. That is about 90 orders, about 15,000 tokens.

[click] The ticket needs one of them: last month's order, one pair of over-ear wireless headphones.

[click] The other orders stay in the window, and the model reads them again at every later turn. Three of them are older orders of the same headphones, the last one from 2022. Keep that 2022 order in mind.

The consultant again: you asked about one order, and the assistant put the customer's whole file in the folder.

This is a known mistake in tool design. A model provider's guide on writing tools gives the same case: a tool that returns all contacts makes the agent read through each one, "wasting its limited context space on irrelevant information". Its advice: a tool that searches, and "pagination, range selection, filtering, and/or truncation" for any result that can be large. https://www.anthropic.com/engineering/writing-tools-for-agents

Here it all fits. Sometimes it does not even fit. A real case: a database's tool server had a security check that returned one list of findings. On a normal project the list was 28,254 tokens, more than a coding agent's limit of 25,000 tokens for one tool result, so the call failed (August 2025). https://github.com/supabase/mcp/issues/124 Today that coding agent saves a result over its limit to a file instead. https://code.claude.com/docs/en/mcp

Exact values, for the presenter (exercise data): today is 18 March 2026; customer c-1042, a customer since 2019; 91 orders; last month's order is order 4417, 12 February 2026, 89.00 euro; the look-alikes are orders 1378 (June 2021), 1428 (September 2021) and 1794 (December 2022), the 2022 order.

Bridge: it all fits in the window. So why not give the model everything? That is the next part.
