~1.5 min. The retriever is a search, and the first idea for a search is to look for the words of the question. On the left, a customer's question: "How long do I have to send an item back?" On the right, two passages of the store's policies. The lower one answers the question: "You can return most items within 30 days of delivery."

[click] A search by exact words, a keyword search, looks for documents that contain the words of the question. The customer says "send back", the policy says "return". The customer says "how long", the policy says "30 days". Even "item" and "items" are two different words to an exact match. The passage that answers shares no word with the question, so the search does not find it. The page about backorders has the word "back", so that page comes back: a page about stock, for a question about returns.

[click] A search by meaning compares what the texts mean. "Send an item back" and "return an item" mean nearly the same, so the returns passage comes out as the most similar, and the search finds it. A RAG uses this search. To compare meanings, a computer needs numbers, and the next three slides show where those numbers come from.

(The two passages are from `exercises/data/policies/returns.md` and `backorders.md`. Measured with the notebook's `similarity` function, model BAAI/bge-small-en-v1.5, 30 November 2026: the returns passage 0.784, the backorders passage 0.738.)

The consultant again: you ask the assistant for "send back". An assistant who looks only for those words brings the wrong page; one who knows what you mean brings the page about returns.

Bridge: how does a search know what a text means? It turns each text into numbers.
