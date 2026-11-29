---
layout: section
class: course-divider
title: "RAG"
---

<p class="section-index">Day 1</p>

# RAG

<!--
Owner: Ege. About 36 min of slides; the exercise follows (`exercises/1-rag/README.md`).

The flow, the same for every chapter:
1. The problem (~7.5 min): in the introduction a model knows only its training, nothing of yours; this chapter is how it gets to use your own data. The support agent gets a ticket that needs a policy and a past case, and answers from its training, from stores in general, not from this store. Pasting every policy and past case in buries the one passage that answers; the policies change and the past cases grow with every ticket. One search brings in only the passages the ticket needs: retrieval-augmented generation, named after the RAG paper of 2020 (in the notes, no source line on the slide). What RAG gives you and what it depends on: a small window with sources, but you are limited by how accurate the search is.
2. How RAG works (~8.5 min): the classic idea, retrieve first, then generate. In an agent, the retrieval sits behind a tool: the model writes a query and sees only the passages. A search by meaning finds the passage even when the words differ. An embedding turns a text into a vector, and the similarity of two vectors says how close two texts are (the word pairs of the exercise notebook). Documents are indexed once in chunks; each search returns the closest few. A first RAG is easy to build, but its results are not always the right passage.
3. Designing a good RAG (~12.5 min): four components decide what comes back, and you tune each one for your use case: chunking, embedding, the search method, refining. Each slide: why it matters, how it works, what you tune; the pipeline comes back small on each. The embedding slide shows the near miss: the size guide comes before the returns rule. The refining slide shows the old 14-day page first, a filter on its status field, then the reranker. On one provider's test, these components cut failed retrievals by two thirds.
4. When to use RAG, or not (~5.5 min): general instructions go in the instructions and domain knowledge behind a search; exact names and fields need a plain search. Then back to the ticket, with the search tool repaired as in the exercise.
5. What to remember (~1.5 min): one summary slide, four takeaways.
Then the exercise lead-up (~1.5 min): the ticket, the five steps, what to watch in the viewer.

Extras: eight slides outside the flow, in `rag/extras/` (see `rag/extras/outline.md`), for the extras file at the end of the deck: the three questions that decide if you need an index (the flowchart), answer only from the passages, check the draft, rewrite the query, compress a passage, a page as an image, a long window against RAG, guard who writes.

Slides that can go fast if time is short: the classic RAG slide (when the room knows RAG), meaning against words, and the bar chart of failed retrievals.

Takeaway: RAG brings in only the passages a step needs, each with its source.

Running example, continued from the Introduction: the store's customer support agent. It has the bare loop, the tool that reads the customer's orders, and the case notes (Introduction). In this chapter it gets one search tool over the policies and the past cases.
The ticket (exercise ticket `sweater-return`): "The merino sweater I bought last month is too small. Can I send it back?" It needs the returns policy (30 days of delivery, tags attached), the return labels policy (free, emailed by support) and one past case (a return the team accepted in January 2026). Until 15 January 2026 the rule was 14 days, and the old returns page and the old cases are still in the documents (`exercises/data/`).
- Problem: the agent answers from its training, from what models know about stores in general ("most stores take clothing back within 14 days"), and gets both the rule and the handling wrong. Pasting every policy and past case in buries the one passage that answers among look-alikes such as the old returns page and the size guide.
- Method: retrieval over the policies and the past cases, as a tool that returns only the relevant passages, each with its source. RAG in general (Part 1 steps back from the example), then its components on the support agent (Part 2), then when an index is the right choice (Part 3).
- Repair: back to the ticket at the end of Part 3, with the two tools of the exercise's solution: a search over the policies (its description makes the model search for the rule; its result has no archived pages, each passage with its source and date) and a search over the past cases (old cases under the 14-day rule: the policy wins, the reply keeps their form). [speaker: the repaired reply, from the exercise run]
- Still wrong at the end: the agent knows the rule but not the facts of the order (when it was delivered), and it cannot act (create the label). The MCP chapter starts there.
-->

---
src: ../rag/slides.md
---
