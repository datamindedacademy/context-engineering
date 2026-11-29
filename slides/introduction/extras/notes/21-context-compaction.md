~2 min. Many turns into one ticket, every tool call and tool result is still in the window. The window is near its limit, and the model rereads all of it at every turn.

[click] Compaction: when the window is near its limit, the harness asks the model to summarize what is there. The turns become a short summary: what the next steps still need, here the order and what is wrong with it. A model provider's guide defines it this way: "Compaction is the practice of taking a conversation nearing the context window limit, summarizing its contents, and reinitiating a new context window with the summary." https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents The harness then starts a new window with the instructions, the tool list, the ticket and that summary.

[click] The rest of the new window is free for the next steps.

[click] In the four methods, this is shrink what is there: it cuts what is already in the window. The small picture lights its mark. The case notes are a different method: write it outside. The facts go to a file and come back when a step needs them.

The consultant again: the folder is too thick, so the consultant writes one page that sums it up and throws out the old letters. If the page missed a detail, it is gone.

The same guide warns: "overly aggressive compaction can result in the loss of subtle but critical context". A coding agent, in the guide's example, keeps "architectural decisions, unresolved bugs, and implementation details" and drops "redundant tool outputs or messages". The easiest first cut, in the guide's words: "clearing tool calls and results".

Bridge: stands on its own. In the flow it fits after the four methods slide, as a close-up of shrink what is there; the case notes extra comes before it.
