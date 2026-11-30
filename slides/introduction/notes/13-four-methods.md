~2 min. Four methods decide what enters the window, what leaves it, and when: Select, Write, Compress, Isolate. The names are not ours. They come from a well-known article of 2025, so you can search for them. https://rlancemartin.github.io/2025/06/23/context_engineering/ Each column has the same small picture: one context window, and one mark for the method. Here only the principles; the next slide shows where you have seen each one.

Select: bring in only what the step needs, at the step that needs it. Not all the data, one piece of it: a search, a filter, a tool that returns one record instead of the whole table. For the support agent: one order, not the order history. A model provider's guide calls it the "just in time" approach. https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents The consultant: the assistant brings only the page you asked for.

[click] Write: the agent keeps the facts in a file outside the window, its notes, and reads them back when a step needs them. A file outside the window costs no tokens until the agent reads it. The consultant keeps a notepad next to the folder.

[click] Compress: cut what the window already holds. The harness drops old tool calls and results, or replaces a long history with a short summary. The same guide calls the easiest version "tool result clearing".

[click] Isolate: do a piece of work in its own window, and take back only the result. The provider's guide: a sub-agent "might explore extensively", "but returns only a condensed, distilled summary of its work". A colleague does the research at their own desk and brings back one page.

Bridge: these are not new. You have seen all four at work in the tools you use every day.
