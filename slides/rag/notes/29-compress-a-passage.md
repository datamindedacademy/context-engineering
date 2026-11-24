~1.5 min. The sweater ticket again: the merino sweater is too small, can the customer send it back? The search returns the first chunk of the current returns policy, cut at its heading. That chunk holds the whole rule for returns: four lines. (Fixture: `policies/returns.md`.) The window already holds the instructions, the tool list, the ticket and the tool call that asked about returns.

[click] Three of those four answer this ticket: 30 days of delivery, unused and in the original packaging, and for clothing, tags still attached. The fourth is true and useless here: underwear, hygiene products, gift cards. A chunk is cut when the documents are indexed, before anyone asks; it cannot know which of its lines a ticket will need. Compression decides that at search time, with the ticket in hand: a small model, or the agent itself, keeps the lines that answer and drops the others.

[click] Only those three enter the window, still with their source. This is shrink what is there: less of each passage, not fewer passages. On the store's short policy pages the saving is small. It pays when the passages are long: a contract, a manual, a long past case where one sentence matters. One research team trained compressors that cut the retrieved documents to as little as 6% of their length with little loss on their tasks (Xu, Shi and Choi, RECOMP, 2023: https://arxiv.org/abs/2310.04408).

Two costs. Every passage now goes through one more model call, on every search. And a line the compressor drops is gone: the reply cannot use a condition it never saw. So compress only when the passages are long, and keep the source, so the agent can open the whole page when it needs to.

A highlighter over a printed page: you hand over only the marked lines, and the page number.

Where it fits, if you bring it into the flow: in Part 2, after reranking (reranking keeps fewer passages; compression keeps less of each).
