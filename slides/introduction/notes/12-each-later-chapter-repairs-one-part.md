~2.5 min. The map of the course. This is the window of the agent of this course, a store's support agent; you meet it properly in a few minutes, in the example at the end of this chapter. For now, read it as any agent's window, full: the instructions, the tool list, the user's message (here a ticket), one tool call and its large result (here the customer's order history). Part 3 gave the rule and the four moves in general terms. Here is where the course uses them: each later chapter repairs one part of this window, with the moves of Part 3. On top of the window, three dashed slots: what the later chapters bring in, and what is not in the window today.

[click] RAG, the next chapter. The agent does not know this store's rules: its policies, and how the team handled such tickets before, the past cases. So it answers from what models know about stores in general. Pasting every policy in would bury the one passage that answers. RAG gives the agent one search tool that brings in only the passages the ticket needs, each with its source. Load it just in time.

[click] MCP. Two parts of this window: the tool list, and the order history, which is a tool result. Today the agent has one tool; the store has four systems, orders, payments, shipping and returns, and every tool of every system would fill the window before the ticket arrives. The MCP chapter connects each system once, loads the tool definitions when the task needs them, and designs each tool around the task: an orders tool that returns one order, not the whole history. That is the direct repair of the problem you see in the example. Load it just in time.

[click] Skills. The support team has a procedure for each kind of ticket. Put all of them in the instructions, and every turn of every ticket reads all of them. A skill keeps each procedure in a file outside the window, and loads it only for the ticket that needs it. Write it outside, load it just in time.

[click] Subagents. Not for a lookup like this one: one order is one tool call. Some tickets need real investigations, each reading many records, for example a missing item, a late parcel and a double charge in one ticket. A subagent does that reading in its own window and sends back only its findings, a few lines. Isolate it.

The fourth move, shrink what is there, has no chapter of its own: the harness does it, by clearing old tool results or by compaction (context compaction, in the extras at the end of the deck). The same picture comes back at the end of the course.

The consultant again: next to the folder, the consultant gets a binder of the store's rules, a phone line to each department that answers only what you ask, a checklist for each kind of case, and colleagues who do the research at their own desk and bring back one page.

Bridge: that is the map of the course. Now, what to take home from this chapter.
