~2 min. The third component is the search itself. Search by meaning has a blind spot: words that must match exactly. Same agent, another ticket: the sweater has no exact word to miss, so take one that has. A customer asks if an item marked "final sale" can still come back, and the model searches for "final sale".

[click] Search by meaning. The closest chunk is a past case about towels that are cheaper now than when the customer bought them. A sale, a lower price: close in meaning, and the wrong answer. The outlet page, the only page that says "final sale", comes second.

[click] Search by exact words, also called keyword search: it finds the chunks that hold the words of the query, the way the search box of a website does. The usual method, BM25, is older than embeddings: it scores a chunk by how often it holds the query's words, and a rare word counts more than a common one. Only one chunk holds "final sale": the outlet page. Keyword search knows nothing of meaning: it would never find "return" for "send back", the example from the first part.

[click] Hybrid search runs both and merges the two lists by rank: a chunk that ranks high in both lists comes out on top. Here the outlet page comes first. The model provider's write-up: "While embedding models excel at capturing semantic relationships, they can miss crucial exact matches", and keyword search is "particularly effective for queries that include unique identifiers or technical terms" (https://www.anthropic.com/news/contextual-retrieval). In a store: order numbers, product names, the name of a rule. The cost: a second index, built at indexing time, and a second search at query time; both are cheap next to an embedding.

These lists are measured on the exercise index, no model involved. The exercise has only the search by meaning; the keyword search (a plain BM25) and the merge (rank fusion over the top 20 of each) were added for this slide. [verify]

The consultant again: an assistant who knows what you mean, and who also looks up your exact words in the index at the back of the binder.

Bridge: a wider search finds more, but every passage that reaches the window is paid for. The last component: search wide, keep few.
