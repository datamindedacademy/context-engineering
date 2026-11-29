~3 min. Four methods decide what enters the window, what leaves it, and when. They have the same names in every chapter of this course, and this picture comes back after the example and at the end of the course. The window is a few turns into a task: the instructions, the tool list, the user message, and the turns so far, a tool call and its tool result.

[click] Load it just in time: a tool brings in only what the step needs, at the step that needs it. Not all the data, one piece of it: a search, a filter, a tool that returns one record instead of the whole table. The consultant: the assistant brings only the page you asked for. A model provider's guide calls it the "just in time" approach. https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents

[click] Write it outside: the agent keeps the facts in a file outside the window, its notes, and reads them back when a step needs them. Here the facts of the loaded piece go to the notes; the piece itself stays in the window for now. A file outside the window costs no tokens until the agent reads it. The consultant keeps a notepad next to the folder.

[click] Shrink what is there: cut what the window already holds. Here the old turns are cleared: the harness drops the old tool calls and results, and the window reads back the notes, a few lines. Nothing is lost, because the facts are in the notes. The same guide calls the easiest version "tool result clearing".

[click] Isolate it: do a piece of work in its own window, and take back only the result. A side task reads all the data in its own window; one short result comes back to the main one. The provider's guide: a sub-agent "might explore extensively", "but returns only a condensed, distilled summary of its work". A colleague does the research at their own desk and brings back one page.

Later chapters drill the methods down. After the example you see which chapter repairs which part of the agent's window, and with which method.

Bridge: whichever method you use, two practices hold for all four. The first: do in code what needs no model.
