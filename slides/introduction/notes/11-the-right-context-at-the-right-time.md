~2 min. On the left, grey, the window you know from the first two parts: the instructions, the tool list, the ticket, and every tool call and tool result of every turn. Nothing left it, and the model reads all of it at every turn. Part 2 showed the cost: more to read, worse answers, and a reply written from the wrong order.

[click] On the right, the window we want: the instructions, the tool list, the ticket, and only the tool result this step needs. The rest of the window stays free.

[click] That is context engineering: keep only what the step needs in the window.

The consultant again: before each note, the assistant takes out of the folder every page this note does not need, and puts in the one page it does.

That is the trade-off of this part. Too little in the window, and the model guesses from what it learned in training. Too much, and it gets lost, as in Part 2. And what you keep out must be easy to bring back when a later step needs it.

Where the words come from. A model provider's guide defines context engineering as "the set of strategies for curating and maintaining the optimal set of tokens (information) during LLM inference", and says that good context engineering means "finding the smallest possible set of high-signal tokens that maximize the likelihood of some desired outcome". https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents The title is a common way to say it: "the right information and tools, in the right format, at the right time" (Philipp Schmid, 2025). https://www.philschmid.de/context-engineering The term took off in 2025. It first appeared in an open-source guide for building agents in spring 2025 (Dex Horthy, 12-factor agents: https://github.com/humanlayer/12-factor-agents/commit/bc4fa56), and well-known engineers made it popular that summer (Tobi Lütke and Andrej Karpathy, on X; [verify] the exact wording of their posts before you quote them).

Bridge: one principle first. Some work does not belong in the model, and so not in the window, at all.
