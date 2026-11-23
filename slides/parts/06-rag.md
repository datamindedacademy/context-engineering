---
layout: section
class: course-divider
title: "RAG"
---

<p class="section-index">Day 1</p>

# RAG

<!--
Owner: Ege. About 38 min of slides; the exercise follows.

The flow, the same for every chapter:
1. The problem (~7 min): the support agent gets a ticket that needs a policy and a past case, and answers from stores in general, not from this store. Pasting every policy and past case in buries the one passage that answers; the policies change and the past cases grow with every ticket. One search brings in only the policy and past case the ticket needs: retrieval-augmented generation, with its history in one line (the RAG paper, 2020). What you get and what you pay: the window stays small, and the search decides what the agent knows.
2. How RAG works (~7.5 min): to the model, RAG is one more tool: a query in, passages out, each with its source. A search by meaning finds the passage even when the words differ. Documents are indexed once in chunks; each search returns the closest few. A first RAG is easy to build; the closest chunk is not always the answer.
3. Designing a good RAG (~12 min): a RAG has a few essential components, and you tune each one for your use case: chunking, embedding, hybrid search, reranking. One picture of the pipeline comes back on each of them. On the creators' test, tuning these components cut failed retrievals by two thirds.
4. When to use RAG, or not (~10 min): a small, stable set of documents goes straight into the prompt; exact names and fields need a plain search. Three questions decide if a set of documents needs an index. Then back to the ticket, and the test on your own closed tickets.
5. One summary slide.

Extras, after the summary: seven slides outside the flow (answer only from the passages, check the draft, rewrite the query, compress a passage, a page as an image, a long window against RAG, guard who writes).

Slides that can go fast if time is short: TODO, after the slides are written.

Takeaway: RAG brings in only the passages a step needs, each with its source.

Running example, continued from the Introduction: the store's customer support agent. It has the bare loop, the tool that reads the customer's orders, and the case notes (Introduction). In this chapter it gets one search tool over the policies and the past cases.
The ticket: [speaker: ticket text, after the exercises]. It needs one policy, [speaker: the policy], and one past case, [speaker: the past case].
- Problem: the agent answers from what models know about stores in general and gets both wrong. Pasting every policy and past case in buries the one passage that answers. [speaker: the wrong reply]
- Method: retrieval over the policies and the past cases, as a tool that returns only the relevant passages, each with its source. RAG in general (Part 1 steps back from the example), then its components on the support agent (Part 2), then when an index is the right choice (Part 3).
- Repair: back to the ticket at the end of Part 3. The agent finds this store's rule and past case, each with its source. [speaker: the repaired reply]
- Still wrong at the end: the agent knows the rule but not the facts of the order, and it cannot act. The MCP chapter starts there.
-->

---
src: ../rag/slides.md
---
