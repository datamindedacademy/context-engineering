~2 min. Now the whole search by meaning, step by step, with a customer's question: "How long do I have to send an item back?"

[click] The question goes through the embedding model, like the word "refund" did, and becomes a vector of 384 numbers.

[click] The store's policies were cut into chunks, here one sentence each, and every chunk already has its own vector. The search computes the similarity of the question's vector with the vector of every chunk. That gives one number per chunk, and the search sorts the chunks by that number. The returns rule scores 0.78, the backorders line 0.74, the return label 0.68, the tracking link 0.66, the warranty 0.55.

[click] The search returns the most similar chunk: "You can return most items within 30 days of delivery." The question and that sentence share no word, and it still comes first. A search for the same words would not find it: the customer says "send back", the policy says "return".

Look at the second row. The backorders line is at 0.74, close behind the rule, and it does not answer the question. A text can be close in meaning and still be the wrong answer. Part 2 comes back to this.

(Measured with the notebook's `similarity` function, step 2 of `exercises/1-rag/rag_pipeline.ipynb`, model BAAI/bge-small-en-v1.5, 30 November 2026: 0.784, 0.738, 0.680, 0.659, 0.547. The question's first numbers: -0.052, -0.011, 0.074. The sentences are from `exercises/data/policies/`: returns, backorders, returns, shipping, warranty. Nine sentences were measured and the rule came first of the nine; the slide shows five.)

Bridge: five sentences here. A store has thousands of chunks, so when are they embedded, and when is the question?
