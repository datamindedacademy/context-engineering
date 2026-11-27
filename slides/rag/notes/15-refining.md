~2 min. The fourth component is refining: everything you do to the results after the search and before they reach the window. Why it matters: back to the query of the near miss, "can I return a sweater that is too small". The returns rule came seventh. Ask the search for three, and the answer never reaches the window. Ask for twenty, and the window fills with pages the ticket does not need.

[click] So first, search wide: ask for many more passages than the window should get. Here the closest 20 of the 44 policy chunks. The size guide is first, the page on items of 150 euro or more second, clothing care third. The returns rule is seventh.

[click] Then refine. The main way is a reranker: a second model that reads the query and each passage together and scores how well the passage answers the query. The embedding compared two lists of numbers that were made apart, one for the query and one for the chunk. The reranker reads both texts at once, so it judges better, but it is too slow to run on every chunk in the index. That is why it only reranks the wide list.

[click] Keep only the best few. Here the reranker brought the returns rule up from seventh to third. The size guide is still first, but now the rule is in the window next to it, and the size guide itself points to the returns policy. Three passages reach the window, not twenty: this is still load it just in time, only what the step needs.

Measured on the exercise index with a small open reranking model, no agent involved; the exercise itself has no reranker. [verify]

Reranking is the main example; refining also covers a filter in code on a field such as a date or a status, dropping passages that repeat each other, and cutting a passage down to the lines that answer (an extra slide at the end).

What you tune: how wide you search, how many you keep, and which reranker. The model provider's setup: retrieve the top 150 chunks, rerank, keep the top 20. "Reranking provides better responses and reduces cost and latency because the model is processing less information." The cost: "Because reranking adds an extra step at runtime, it inevitably adds a small amount of latency." One more model call on every search, at query time. https://www.anthropic.com/news/contextual-retrieval

The consultant again: the assistant pulls twenty pages from the shelf, reads each one against your question, and hands you the best three.

Bridge: four components, each with a cost. Do they pay off? One model provider measured it.
