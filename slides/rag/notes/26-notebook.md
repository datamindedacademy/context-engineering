~1 min. The exercise starts with a notebook: `exercises/1-rag/rag_pipeline.ipynb`. In it you build the search of Part 1 yourself, step by step, before you use a framework that does it for you. It is EX 1 of `exercises/1-rag/README.md`.

[click] Four steps, the same as on the slides:
1. Chunking: cut a policy page into chunks, in three ways (fixed size, recursive, by heading), and read where the rule "30 days of delivery" ends up.
2. Embedding: turn a text into a vector, draw the 16 words as points on the plot of the slides, and compute the similarity of two texts. Add words of your own.
3. The pipeline: an index, here a plain table of vectors, and a search over it. Search with the ticket and read the top passage.
4. The answer: give the passages to the model with the question. This is the only step that uses the model.

[click] Each step has one small TODO: change one value, run the cell, read the result. Choose the project's kernel (`.venv`) and run the cells from top to bottom. The embedding model runs on your machine, with no API key; the first run downloads it, about 70 MB.

What to expect: with the ticket as the query, the search finds past cases, not the rule. The first one is the same sweater in 2024, refused under the 14-day rule. Do not give this away before the room has run step 3.

Bridge: after the notebook, the same search goes onto the support agent.
