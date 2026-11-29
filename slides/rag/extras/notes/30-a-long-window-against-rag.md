~2 min. Windows grew. Some models now read hundreds of thousands of tokens. So why search at all, when the whole document fits? One research team compared the two on nine tasks over long documents, with three models, in 2024. The bars are one of those models, GPT-4o, the average score over the nine tasks. First, the whole document in the window: 48.7. On the right, the tokens each way reads: this one reads all of them.

[click] RAG, with five chunks of about 300 words each: 32.6. Clearly worse. With enough budget, the long window wins on quality: "when resourced sufficiently, LC consistently outperforms RAG in terms of average performance." LC is the long context, the whole document in the window. But: "RAG's significantly lower cost remains a distinct advantage." Five chunks are a small part of a long document, and you pay for every token on every call. [verify] the share of tokens of plain RAG (about 17% in the paper's appendix, table 7: not checked on the page, so not on the slide.)

[click] Their way out: a route. The model first answers from the RAG passages, or says that it cannot. Only the questions it cannot answer go to the whole document. For this model: 48.9, as good as the whole document, with 61% of its tokens. For another model, Gemini 1.5 Pro, the route scored a little below the whole document (46.4 against 49.7) with 38% of its tokens. (Li et al., table 1: https://arxiv.org/abs/2407.16833)

For the support agent: the store's 44 policy pages are about 3,400 tokens. They fit, and the prompt instead of an index is a fair choice for them; the past cases grow with every ticket and are the case for the search. Test both on your own tickets, and count the tokens. This is the trade-off of the chapter in one picture: a fuller window can read better, and every token in it is paid for on every turn.

Sending everyone the whole binder or sending them the page: the binder holds the answer more often, and costs everyone the reading.

Where it fits, if you bring it into the flow: in Part 3, next to "Instructions hold the job, a search the domain".
