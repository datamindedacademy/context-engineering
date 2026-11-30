~2.5 min. The first component is chunking: how you cut each document into chunks before they are embedded. Why cut at all? On the left, one policy page. On the right, the vectors, as on the embedding slides: close in meaning is close together. The violet point is the question, here a ticket about the time limit for a return.

[click] Embed the whole page as one piece, and it becomes one point. But the page holds many ideas: the time limit, what cannot come back, how a return works. One vector has to stand for all of them, so it lands somewhere in the middle, close to nothing in particular. Each extra idea is noise. The question is far away from it, and when the page matches at all, the whole page enters the window.

[click] Cut the page into smaller pieces, the chunks, and each chunk gets its own point. Chunk 2 holds the time limit, and it lands right next to the question. That is the reason to chunk: a small piece is about one thing, so the search can match it precisely, and only that chunk enters the window: a passage, not a page.

[click] Then two choices, and neither is right for every case. First: where to cut. A fixed size cuts every so many characters or tokens, simple and the same for every document; a cut can fall in the middle of a sentence. By heading cuts where the document's own sections start, so a chunk follows the author's structure; sections can be long or short. Step 1 of the exercise notebook shows three methods: a fixed size, recursive, and by heading. The exercise index cuts each policy at its headings (`HeadingChunking` in `exercises/1-rag/knowledge.py`). The creators of contextual retrieval: "The choice of chunk size, chunk boundary, and chunk overlap can affect retrieval performance." https://www.anthropic.com/news/contextual-retrieval

[click] Second: what the search returns once a chunk matches. The chunk alone: small, precise, cheap in the window. Or the whole document the chunk comes from: the match is found on the small chunk, and the model reads it with everything around it, at the cost of more tokens. The exercise returns the chunk, with its source.

One more thing you can tune: a line in front of each chunk that says where it comes from, so a chunk read alone still says what it is about. The provider that named this contextual retrieval has a model write that line for every chunk, once, at indexing time; the exercise index puts the page title in front of each section. The slide after refining shows what it gained.

What you tune is the granularity: how big a chunk is, where you cut, what the search returns, and what goes in front of each chunk.

The consultant again: a binder handed over whole is hard to search. Cut it into pages that each answer one thing, and decide whether the assistant brings back the page or the whole binder it came from.

Bridge: the documents are now in small pieces. What decides which chunk counts as close to a question is the next component: the embedding model.
