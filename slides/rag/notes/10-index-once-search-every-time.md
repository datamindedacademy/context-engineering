~2 min. A search over all the documents has two times. Indexing time runs once, and again when the documents change. Search time runs on every search. Most of the work happens at indexing time, so that each search is fast.

[click] Indexing time starts with the documents: the policies and the past cases. They are cut into chunks, pieces of a few sentences to a few paragraphs. This step is called chunking. A search returns chunks, not whole documents: that is why the agent gets a passage and not a page.

[click] Each chunk then goes through the embedding model of the last slides, and its vector goes into the index, often a vector database. In the exercise notebook the index is a plain table of vectors, one row per chunk. Each dot in the index is one chunk, placed by its meaning: chunks that mean nearly the same sit close together. This is what made "send the sweater back" close to "return an item" in the search by meaning.

[click] Search time. The query goes through the same embedding model, and the search computes its similarity with every vector in the index.

[click] The closest few chunks come back as passages, each with its source (the grey dot), and go to the model with the question. Nothing else of the index reaches the model.

A model provider's write-up on retrieval describes the same steps: split the documents into chunks, turn them into embeddings with an embedding model, store them, and at search time find the chunks closest in meaning to the query. https://www.anthropic.com/news/contextual-retrieval In the exercise the embedding model runs on your own machine, and the index is built the first time you search, in about 20 seconds.

The consultant again: the assistant files every page once, on a shelf by what it is about, so pages on the same subject stand side by side. When you ask, the assistant goes to the shelf for your question and brings the few pages nearest to it.

Bridge: this is the whole pipeline. In the classic design it runs once, before the model writes a word. In an agent, who decides when to search?
