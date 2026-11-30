~1.5 min. Step back from the ticket, to RAG as it was first described. On the left, a question. At the top, a large set of documents that the model was never trained on.

[click] Retrieve. A retriever, a search over the documents, takes the question and finds the passages that match it best. Only those passages come out, not the whole documents.

[click] Generate. The passages go to the model, together with the question.

[click] The model writes the answer from those passages, not from its training alone. Retrieve, then generate: the name says it, retrieval-augmented generation. This is the design of the 2020 paper from the start of the chapter: there the retriever searched Wikipedia, and it ran once for every question, before the model wrote a word. https://arxiv.org/abs/2005.11401

The consultant again: before you answer a client, the assistant pulls the right pages from the archive and puts them on your desk, next to the question.

Bridge: the retriever is a search. A customer writes "send it back" and the policy says "return", so a search for the same words is not enough: the search must compare what the texts mean. For that, it turns each text into numbers.
