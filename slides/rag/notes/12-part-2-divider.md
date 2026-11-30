Part 2 of 3, about 12.5 min: the few essential components of a RAG (chunking, embedding, the search method, refining) and how you tune each one, so the search returns the passage that answers and not a near miss. Each component slide runs the same way: why it matters, how it works, what you tune. Each comes back on the pipeline from Part 1, small in the corner. The part ends on one model provider's measurement of what tuning them is worth.

What to remember from this part: documents split into smaller pieces, with a choice of where to cut and of what the search returns; each embedding model gives its own similarity, from its training data and its languages; search by meaning and by exact words; filter on a field, rerank a wide list and keep the best few. Each costs work at indexing time or at search time.

Bridge: start with the pipeline, and the four components you can tune.
