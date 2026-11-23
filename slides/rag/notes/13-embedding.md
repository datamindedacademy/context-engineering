~2 min. The second component is the embedding model: the model that turns each chunk into a list of numbers that stands for its meaning. It places every chunk, and later every query, in one space where close in meaning is close together. This is a drawing of the index as one model places it: payments in one corner, late parcels in another, the returns pages side by side. The real index has 384 numbers per chunk, not two; the picture keeps only the idea.

[click] The query "how many days to return an item" goes through the same model and lands next to the returns pages: the current one and the archived one.

[click] To this embedding model, 14 days and 30 days mean nearly the same: the two pages scored 0.866 and 0.864 in the last part. The model decides what counts as close: a search by meaning cannot find a chunk that the model placed far away.

No embedding model reads a date as a rule. That is why the status and the date go in the metadata, and code filters them, as in chunking.

The ticket word for word lands next to other tickets, not the policy: the refused sweater case of 2024, at 0.86 (exercise, notes for trainers). So the tool description tells the model to search with a question.

[click] So choose the embedding model, and test it. The exercise uses a small English model of about 70 MB that runs on your laptop. Models differ: the model provider that tested contextual retrieval found that some embedding models did clearly better than others on its tests ("We found Gemini and Voyage embeddings to be particularly effective", https://www.anthropic.com/news/contextual-retrieval). Check the language of your documents and of your customers' tickets, and the words of your trade: a model that was trained on general English text may not place your product names or a Dutch ticket well. [speaker: the language of your customers' tickets] Changing the model costs a new index: every chunk is embedded again, at indexing time. Test it the way the notebook does: fixed questions with the page that answers each, change the model, count. And whatever the model, check dates and status in code, as we just said.

The consultant again: a new assistant shelves "14 days" right next to "30 days", because both are about returns. Another assistant might shelve them by year. Which assistant you hire decides what stands side by side.

Bridge: meaning has a blind spot. Some words must match exactly, and that is the next component.
