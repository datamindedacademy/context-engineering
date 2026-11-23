~1.5 min. This is the pipeline from the last part, with two new names that this part explains: the search is now a hybrid search, and a reranking step sits between the search and the passages. The first RAG had neither, and it returned the archived page. Each component is a choice you can change. Not every knob of a RAG, only the four components that matter most.

[click] One: chunking, how you cut the documents into chunks. It runs at indexing time.

[click] Two: embedding, the model that turns a text into numbers. It sits on both rows: it embeds the chunks at indexing time and the query at query time.

[click] Three: the search, by meaning alone, or by meaning and by exact words: hybrid search. It runs at query time.

[click] Four: reranking, a second look at what the search found, to keep only the best few. Query time too.

This is the trade-off of this part: each component you tune adds work. Chunking and embedding add work at indexing time, done once and again when the documents change. Hybrid search and reranking add work at query time, on every search. Tune each one for your use case: your documents and your questions. The notebook's way to know: fixed questions with the page that answers each, change one component, count.

The consultant again: the assistant's filing system has four habits you can change: how the pages are cut, how they are shelved, how the assistant looks, and a second read before handing pages over.

Bridge: start where the documents enter the pipeline, with chunking.
