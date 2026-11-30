~2 min. Extra: a close-up of compaction, the example of Compress on "You already use these methods in your daily tools". Many steps into one ticket, every tool call and tool result is still in the window. The window is near its limit, and the model rereads all of it at every step.

[click] Compaction: when the window is near its limit, the harness asks the model to summarize what is there. The steps so far become a short summary: what the next steps still need, here the order and what is wrong with it. A model provider's guide defines it this way: "Compaction is the practice of taking a conversation nearing the context window limit, summarizing its contents, and reinitiating a new context window with the summary." https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents The harness then starts a new window with the instructions, the tool list, the ticket and that summary.

[click] The rest of the new window is free for the next steps.

[click] In the four methods, this is Compress: it cuts what is already in the window. The slide names the method. The case notes are a different method: Write. The facts go to a file and come back when a step needs them.

The consultant again: the folder is too thick, so the consultant writes one page that sums it up and throws out the old letters. If the page missed a detail, it is gone.

The same guide warns: "overly aggressive compaction can result in the loss of subtle but critical context". A coding agent, in the guide's example, keeps "architectural decisions, unresolved bugs, and implementation details" and drops "redundant tool outputs or messages". The easiest first cut, in the guide's words: "clearing tool calls and results".

Bridge: stands on its own. In the flow it fits after "You already use these methods in your daily tools", as a close-up of Compress.
