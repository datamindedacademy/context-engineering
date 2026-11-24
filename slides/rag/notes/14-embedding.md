~2 min. The second component is the embedding model: the model that turns each chunk into a list of numbers that stands for its meaning. Why it matters: it places every chunk, and later every query, in one space where close in meaning is close together, and the search can only find what it placed close. This is a drawing of the index as one model places it: payments in one corner, late parcels in another, the returns pages, the pages on sizes and care. The real index has 384 numbers per chunk, not two; the picture keeps only the idea.

[click] The query of the near miss, "can I return a sweater that is too small", goes through the same model. It lands between the returns rule and the size guide, and nearer the size guide: first against seventh.

[click] That is the model's decision. It places by topic, and "sweater" and "too small" are about sizes. The size guide, the near miss, is what this model counts as closest. A search by meaning cannot do better than the model that placed the points.

[click] So choose the embedding model, and test it. The exercise uses a small English model of about 70 MB that runs on your laptop. Models differ: the model provider that tested contextual retrieval found that some embedding models did clearly better than others on its tests ("We found Gemini and Voyage embeddings to be particularly effective", https://www.anthropic.com/news/contextual-retrieval). Check the language of your documents and of your customers' tickets, and the words of your trade: a model that was trained on general English text may not place your product names or a Dutch ticket well. [speaker: the language of your customers' tickets] Changing the model costs a new index: every chunk is embedded again, at indexing time. Test it the way the notebook does: fixed questions with the page that answers each, change the model, count.

What you tune: which embedding model, for your language and your words.

The consultant again: a new assistant shelves the size chart right next to the returns rule, because both are about sweaters. Another assistant might shelve them by what they decide. Which assistant you hire decides what stands side by side.

Bridge: meaning has a blind spot. Some words must match exactly, and that is the next component: the search method.
