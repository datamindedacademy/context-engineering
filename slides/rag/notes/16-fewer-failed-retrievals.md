~1.5 min. Do these components pay off? The model provider that wrote up contextual retrieval measured it on its own test sets, in 2024. A failed retrieval: the right chunk is not among the top 20 that come back. With search by meaning alone, that happened 5.7% of the time: that is the start. Each bar shows how many fewer retrievals failed than at the start, so a taller bar is better.

[click] Give each chunk its document's context before it is embedded, the context line from chunking: 35% fewer failed retrievals, from 5.7% to 3.7%.

[click] Add keyword search, by exact words, with the same context in its index: the hybrid search of the search method: 49% fewer, 2.9% failed.

[click] Add the reranker, the refining step: retrieve 150, rerank, keep 20: 67% fewer, two thirds, 1.9% failed. (Both the bars and the rates under them are the provider's own numbers, nothing derived.) Quote: "Reranked Contextual Embedding and Contextual BM25 reduced the top-20-chunk retrieval failure rate by 67% (5.7% → 1.9%)." https://www.anthropic.com/news/contextual-retrieval

The embedding model is not a bar: they ran the test with several embedding models, and "Contextual Retrieval improves performance across all embedding models we tested, some models may benefit more than others."

Two cautions. This is one vendor, testing its own method on its own test sets: your numbers will differ. And each bar adds work: the context at indexing time, the second search and the reranker on every search. So measure on your own questions which components earn their cost. Part 3 ends with that test.

Bridge: that is a well-tuned index. It is still work to build, keep current and guard. When is it the right way to bring documents in at all? Part 3.
