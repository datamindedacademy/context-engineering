~2.5 min. The support agent's first ticket. The support agent is the loop you just saw: the model, the harness and one tool. The dashed line links it to its own window. Lena Vos, a customer since 2019, writes: "The headphones I ordered last month arrived broken." She gives no order number. In the example, today is 18 March 2026. The harness puts her ticket in the window, on top of the instructions and the tool list.

[click] The agent has one tool, the orders tool: read_orders, which takes a customer id. So it calls read_orders for customer c-1042, and the tool returns what it was built to return: the whole order history. That is 91 orders, about 15,000 tokens.

[click] The ticket needs one of them: order 4417, placed on 12 February, one pair of over-ear wireless headphones, 89 euro.

[click] The other 90 stay in the window, and the model reads them again at every later turn. Three of them are older orders of the same headphones: 1378 in June 2021, 1428 in September 2021, 1794 in December 2022. Keep those three in mind.

The consultant again: you asked about one order, and the assistant put the customer's whole file in the folder.

This is a known mistake in tool design. A model provider's guide on writing tools gives the same case: a tool that returns all contacts makes the agent read through each one, "wasting its limited context space on irrelevant information". Its advice: a tool that searches, and "pagination, range selection, filtering, and/or truncation" for any result that can be large. https://www.anthropic.com/engineering/writing-tools-for-agents

Here it all fits. Sometimes it does not even fit. A real case: a database's tool server had a security check that returned one list of findings. On a normal project the list was 28,254 tokens, more than a coding agent's limit of 25,000 tokens for one tool result, so the call failed (August 2025). https://github.com/supabase/mcp/issues/124 Today that coding agent saves a result over its limit to a file instead. https://code.claude.com/docs/en/mcp

Bridge: it all fits in the window. So why not give the model everything? That is the next part.
