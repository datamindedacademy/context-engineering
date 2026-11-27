~1.5 min. This is the pipeline from the last part, in grey. A first one is easy to build, and it does not always return the right passage. Four of its components decide what comes back, and each one is a choice you can change. Not every knob of a RAG, only the four that matter most.

[click] One: chunking, how you cut the documents into chunks. It runs at indexing time.

[click] Two: embedding, the model that turns a text into numbers. It sits on both rows: it embeds the chunks at indexing time and the query at query time.

[click] Three: the search method, how the search compares the query with the chunks: by meaning, by exact words, or both. It runs at query time.

[click] Four: refining, everything you do to the results after the search, before they reach the window. The main example is reranking: a second look at what the search found, to keep only the best few. Query time too.

This is the trade-off of this part: each component you tune adds work. Chunking and embedding add work at indexing time, done once and again when the documents change. The search method and refining add work at query time, on every search. Tune each one for your use case: your documents and your questions. The notebook's way to know: fixed questions with the page that answers each, change one component, count.

The consultant again: the assistant's filing system has four habits you can change: how the pages are cut, how they are shelved, how the assistant looks, and a second read before handing pages over.

Bridge: start where the documents enter the pipeline, with chunking.
