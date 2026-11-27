~2.5 min. The first component is chunking: how you cut each document into chunks. Why cut at all? Take a whole policy page as one piece. It holds many ideas: the time limit, what cannot come back, how a return works. As one embedding, all of them blur into one point, close to nothing in particular. And when it matches, the whole page enters the window.

[click] Cut the page into chunks, one idea each, and each idea gets its own point. A query about the time limit now matches the chunk about the time limit, precisely, and only that chunk enters the window: a passage, not a page.

[click] So where do you cut? The simplest way, the first of the three in step 1 of the exercise notebook, cuts every 200 characters. Here is what that does to the returns page. One chunk ends with "Clothing may be tried on. Tags must", and the next one starts with "still be attached." That is the rule the sweater ticket needs, and no chunk holds it.

[click] Cut where the meaning holds: at a heading, a paragraph, a list item. Cut at its headings, the returns page keeps the rule in one chunk. That is what the exercise index does (`HeadingChunking` in `exercises/1-rag/knowledge.py`). There are several ways to chunk, and the choice changes what the search finds; step 1 of the notebook shows three: a fixed size, recursive, and by heading. The creators of contextual retrieval say the same: "The choice of chunk size, chunk boundary, and chunk overlap can affect retrieval performance." https://www.anthropic.com/news/contextual-retrieval

[click] One more thing: a chunk loses its document. Here is a chunk of the size guide, alone: "If a size does not fit, the customer can return the item and order another size." Read alone, it looks like a return rule for anything. So give each chunk its document's context: a line in front that says where it comes from, before the chunk is embedded. Here: it is from the size guide, and the time limit is in the returns policy. Now the search and the model both see what the chunk is: advice on sizes, not the rule. The model provider that named this contextual retrieval has a model write that line for every chunk, which costs one model call per chunk, at indexing time, once (https://www.anthropic.com/news/contextual-retrieval). The exercise index does something simpler in code: it puts the page title in front of each section.

What you tune: how big a chunk is, where you cut, and what context goes in front.

The consultant again: a photocopied page with no header. The assistant cannot tell which binder it came from. Cut the binder into pages that each answer one thing, and stamp every copy with its binder.

Bridge: the chunks now hold whole ideas and say where they come from. What decides which chunk counts as close to a query is the next component.
