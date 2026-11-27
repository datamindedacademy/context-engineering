~2.5 min. The whole course on one picture: the support agent's context window, the same frame as in every chapter. It fills from the floor up: the instructions, the tool list, the ticket. Each technology of the two days controls one part of what comes after.

[click] RAG brings in the passages a ticket needs, each with its source. The policies and the past cases stay outside the window, in an index. The search finds a passage by meaning: an embedding model turns each chunk into a vector, and the search returns the chunks closest to the query. Load it just in time.

[click] MCP decides where the tools come from: the tool list, and every tool result after it. Each tool enters the window twice, its definition up front and its result each time it runs, so keep them few and small, and load the definitions when the task needs them. Load it just in time.

[click] Skills hold the team's procedures outside the window. The instructions keep one line per skill; the procedure loads only when a ticket needs it. Write it outside, load it just in time.

[click] Subagents do the reading in their own window. Only the findings come back to the main agent. Isolate it.

[click] Four technologies, one goal. Context engineering is giving the agent the right information, at the right time, in the right amount. Look at the window at one step and ask of each piece: does this step need it?

The fourth move, shrink what is there, has no chapter of its own: the harness does it, by clearing old tool results or by compaction (context compaction, in the extras).

Bridge: so which one do you use, and when?
