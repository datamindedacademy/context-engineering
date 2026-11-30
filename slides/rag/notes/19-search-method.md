~2 min. The third component is the search method: how the search compares the query with the chunks. Three ways, one after the other. Same agent, another ticket, because the sweater has no exact word to miss: a customer asks if an item marked "final sale" can still come back, and the model searches for "final sale".

[click] First, search by meaning, the search of Part 1. What it finds: other words for the same idea, like "return" for "send back". What it misses: a term that must match exactly. Here the closest chunk is a past case about towels that are cheaper now than when the customer bought them. A sale, a lower price: close in meaning, and the wrong answer. The outlet page, the only page that says "final sale", comes second.

[click] Second, search by exact words, also called keyword search: it finds the chunks that hold the words of the query, the way the search box of a website does. The usual method, BM25, is older than embeddings: it scores a chunk by how often it holds the query's words, and a rare word counts more than a common one. What it finds: the exact words. Only one chunk holds "final sale": the outlet page. What it misses: other words for the same idea. It would never find "return" for "send back".

[click] Third, both at once: hybrid search. It runs both searches and merges the two lists by rank: a chunk that ranks high in both lists comes out on top. Here the outlet page comes first. The model provider's write-up: "While embedding models excel at capturing semantic relationships, they can miss crucial exact matches", and keyword search is "particularly effective for queries that include unique identifiers or technical terms" (https://www.anthropic.com/news/contextual-retrieval). In a store: order numbers, product names, the name of a rule. The cost: a second index, built at indexing time, and a second search at search time; both are cheap next to an embedding.

What you tune: meaning, words or both, and how the two lists are merged.

These lists are measured on the exercise index, no model involved. The exercise searches by meaning (`SearchType.vector` in `exercises/1-rag/knowledge.py`); advanced D switches it to `SearchType.hybrid`. The lists on the slide come from a plain BM25 and a rank fusion over the top 20 of each, written for this slide, not from the exercise's hybrid search. [verify]

The consultant again: an assistant who knows what you mean, and who also looks up your exact words in the index at the back of the binder.

Bridge: a wider search finds more, but every passage that reaches the window is paid for. The last component works on the results: refining.
