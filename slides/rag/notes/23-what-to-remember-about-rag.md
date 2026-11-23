~1.5 min. Four things to take home, one picture each from the chapter.

RAG brings in only the passages a step needs, each with its source. The policies and the past cases stay outside the window; one search tool returns a few passages, and the source lets the model tell the current rule from the archived one. This is load it just in time.

[click] The closest chunk can be a near miss: the archived 14-day rule ranked just above the current 30-day one. Building a first RAG is the easy part. The work is in the four components you tune: how you cut the chunks, the embedding, hybrid search for the exact words, and reranking.

[click] An index only when the prompt or a plain search cannot do it. A short, stable page goes in the prompt. An exact name or field needs a plain search. The index is for large, changing documents found by meaning, and it costs you: build it, keep it current, and guard who writes to it.

[click] And test the search on your own closed tickets: each one is a question with a known page. Count how often that page comes back, fix what misses, and run it again.

Bridge to the exercise: you will give the support agent its search over the policies and past cases, and see it miss before you repair it. After that, the agent knows the store's rules, but not the facts of the order, and it cannot act on them. That is where the MCP chapter starts.
