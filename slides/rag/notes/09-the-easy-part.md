~2 min. In the corner, the pipeline we just built. A first RAG is easy to build: a library for the embedding model, one for the index, a few lines to cut the documents. In the exercise notebook you build it in five steps, with one line to write in each.

Now ask it something. The query: "how many days to return an item".

[click] The closest chunk, with a score of 0.866. The score is how close the chunk is to the query, from the embeddings: higher is closer. The chunk: "You can return most items within 14 days of delivery." That is the archived returns page, the rule that was valid until 15 January 2026.

[click] Second, with 0.864: "within 30 days of delivery." That is the current page, the one that answers. The two scores are almost the same, and the wrong one wins.

[click] This is a near miss: a chunk that is close in meaning to the right one and is not the answer. Both pages say almost the same words; only the number differs, and to an embedding a 14 and a 30 are nearly the same meaning. It gets worse with the ticket itself as the query: the closest chunk is a past case from December 2024, the same sweater, refused under the old 14-day rule. No policy page is in the top five. (Measured in the exercise, no model involved: `rag_exercises.md`, notes for trainers.)

This is the trade-off of this part, the other side of search by meaning: it finds what the words miss, and it finds what is close but wrong. The model trusts what the search returns: it cannot ask for the page it does not know exists.

The consultant again: on the shelf, the old binder's page stands right next to the new one. Same subject, wrong year, and the assistant brings the first one it reaches.

Bridge: so building a RAG is the easy part. The work is in making it return the right passage, and not the near miss. That is Part 2.
