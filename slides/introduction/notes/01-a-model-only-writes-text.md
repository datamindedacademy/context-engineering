~2 min. Part 1 of 3, what the agent sees, about 7 min: what the model has to work with at each step. The part has no divider; its name is the label in the corner of its slides. The model alone and its three limits; the instructions; the tool that answers the limits; the loop, where the whole window is reread at every step.

Start with the model alone: the component inside every agent. Text goes in, text comes out. What goes in is its context window: the fixed-size input it reads at each step. The window starts empty. Everything in it is what the harness puts there: the instructions, the user's message, later the tool results. What is in the window at one step is the context. The provider's docs: the context window is "all the text a language model can reference when generating a response", "different from the large corpus of data the language model was trained on". https://platform.claude.com/docs/en/build-with-claude/context-windows

The model has three limits. Each one leads to a tool, two slides from now.

[click] One: it can't act. Its only output is text. It can't look up a record, send an email or open a file.

[click] Two: besides its window, it knows only its training: what it learned once, from a large amount of text, up to a cutoff date. It knows how companies work in general. It knows nothing of yours: not your company, not your customers, not today's data. If a fact is not in the training and not in the window, the model does not have it.

[click] Three: it predicts. It writes one word at a time, each time a likely next word. That is how it writes good text. But an answer with one exact value, a count, a sum, the days between two dates, a sorted list, is also only a prediction, so it can come out wrong, and the same question can give another answer on the next run. A model provider says it this way: "sorting a list via token generation is far more expensive than simply running a sorting algorithm", and some steps need "the deterministic reliability that only code can provide". https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills

Everyday comparison, which comes back in this part: a consultant at a desk with one folder. In their head, what they learned over the years. On the desk, only the pages in the folder. They can't leave the desk; they can only write, and they do sums in their head.

Bridge: before the tools, the first thing the harness puts in the window: the instructions.
