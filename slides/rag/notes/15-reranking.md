~2 min. The fourth component is reranking. Back to the query of the near miss, "how many days to return an item", where the archived page came first.

[click] First, search wide: ask the search for many more passages than the window should get. Here the closest 50 of the 249 chunks in the exercise index. The archived page is first, the current page second, and the section of the current page that says how a return works only comes at 26. A search for five would never have found it.

[click] Then a reranker: a second model that reads the query and each passage together and scores how well the passage answers the query. The embedding compared two lists of numbers that were made apart, one for the query and one for the chunk. The reranker reads both texts at once, so it judges better, but it is too slow to run on every chunk in the index. That is why it only reranks the wide list.

[click] Keep only the best few. Here the reranker put the current page first, the archived page second, and brought "how a return works" up from 26 to third. Three passages reach the window, not fifty: this is still load it just in time, only what the step needs.

Measured on the exercise index with a small open reranking model, no agent involved; the exercise itself has no reranker. [verify]

[click] The archived page is still among the three. A reranker judges how well a passage answers, not whether it is still valid. The status filter in code, from chunking, is what takes it out.

The model provider's setup: retrieve the top 150 chunks, rerank, keep the top 20. "Reranking provides better responses and reduces cost and latency because the model is processing less information." The cost: "Because reranking adds an extra step at runtime, it inevitably adds a small amount of latency." One more model call on every search, at query time. https://www.anthropic.com/news/contextual-retrieval

The consultant again: the assistant pulls fifty pages from the shelf, reads each one against your question, and hands you the best three.

Bridge: four components, each with a cost. Do they pay off? One model provider measured it.
