~2.5 min. The fourth component is refining: everything you do to the results after the search and before they reach the window. Why it matters: back to the query of the near miss, "can I return a sweater that is too small". The current returns rule came eighth. Ask the search for three, and the answer never reaches the window. Ask for twenty, and the window fills with pages the ticket does not need.

[click] So first, search wide: ask for many more passages than the window should get. Here the closest 20 of the policy chunks in the exercise index. First comes the old returns page of 2024: 14 days. The store changed the rule to 30 days in January, but the old page is still in the documents, and it matches the query better than the new one: it even talks about clothing that is too small. An embedding cannot tell old from new; both pages say almost the same thing. Then the size guide, the page on items of 150 euro or more, clothing care. The current returns rule is eighth.

[click] The first refinement needs no model: a filter on a field. Every policy page has an "updated" date, and the old one has the status "archived". Code drops it. This is what the exercise does in its last step: the search tool drops the archived pages before the model sees them, and shows the source and the date of each passage. The same works for a date ("only cases closed after the rule changed") or any other field. Do in code what needs no model.

[click] Then rerank. A reranker is a second model that reads the query and each passage together and scores how well the passage answers the query. The embedding compared two vectors that were made apart, one for the query and one for the chunk. The reranker reads both texts at once, so it judges better, but it is too slow to run on every chunk in the index. That is why it only reranks the wide list.

[click] Keep only the best few. Here the reranker brought the returns rule up from eighth to third. The size guide is still first, but now the rule is in the window next to it, and the size guide itself points to the returns policy. Three passages reach the window, not twenty: this is still load it just in time, only what the step needs.

Measured on the exercise index (`exercises/1-rag/knowledge.py`, table `policies`, 27 November 2026): the closest 20, the archived page dropped, the other 19 reranked with a small open reranking model (Xenova/ms-marco-MiniLM-L-6-v2 in fastembed), no agent involved. The exercise itself has the filter and no reranker. [verify]

Refining also covers dropping passages that repeat each other, and cutting a passage down to the lines that answer (an extra slide at the end).

What you tune: which fields you filter on, how wide you search, how many you keep, and which reranker. The model provider's setup: retrieve the top 150 chunks, rerank, keep the top 20. "Reranking provides better responses and reduces cost and latency because the model is processing less information." The cost: "Because reranking adds an extra step at runtime, it inevitably adds a small amount of latency." One more model call on every search, at search time. https://www.anthropic.com/news/contextual-retrieval

The consultant again: the assistant pulls twenty pages from the shelf, puts aside the ones stamped "withdrawn", reads the rest against your question, and hands you the best three.

Bridge: four components, each with a cost. Do they pay off? One model provider measured it.
