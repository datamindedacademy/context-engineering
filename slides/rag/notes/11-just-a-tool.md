~1.5 min. In an agent, the pipeline you just saw sits behind a tool. This is the picture of a tool from the introduction: a function that the harness runs, its name and description in the tool list, an input from the model, a result back into the window.

[click] RAG, seen from the model, is one of these. The function is the search over the index. Its name and description sit in the tool list like any other tool, and the description is the only way the model knows when to use it and what it searches.

[click] The model decides when to search and what to search for. It writes a tool call with a query. Not the ticket: a query it wrote for this step. A model provider's guide on agents calls this the basic building block, a model with retrieval, tools and memory, where the model generates "their own search queries". https://www.anthropic.com/engineering/building-effective-agents In the classic design the search ran once, before the model wrote anything; here the model decides when to search, and how often.

[click] What comes back is the tool result: a few passages, each with its source. That is all the model ever sees of RAG: it writes a query and gets passages back. The chunks, the embedding model, the index: all of it stays hidden behind the tool, out of the window. The same provider calls this "just in time" context: the agent keeps references and loads what it needs with tools, at the moment it needs it. https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents

The consultant again: the assistant runs one more errand, "find me the pages on returns", and comes back with the pages, each marked with the binder it came from.

Bridge: a first RAG like this is easy to build, but its results are not always the right passage, and making them right is what Part 2 is about.
