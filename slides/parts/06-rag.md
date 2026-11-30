---
layout: section
class: course-divider
title: "Retrieval Augmented Generation (RAG)"
---

<p class="section-index">Day 1</p>

# Retrieval Augmented Generation (RAG)

<!--
Owner: Ege. About 41.5 min of slides; the exercise follows (`exercises/1-rag/README.md`).

The flow, the same for every chapter:
1. The problem (~7.5 min): in the introduction a model knows only its training, nothing of yours; this chapter is how it gets to use your own data. A real case first: the Air Canada chatbot that gave a customer a wrong refund rule. Then the support agent gets a ticket and answers from its training: it promises what the store does not offer (a refund of the shipping fee, a free pickup at home). Pasting every policy and past case in buries the one passage that answers; the policies change and the past cases grow with every ticket. One search brings in only the passages the ticket needs: Retrieval Augmented Generation, named after the RAG paper of 2020 (in the notes, no source line on the slide).
2. How RAG works (~9 min): the classic idea, retrieve first, then generate. An embedding turns a text into a vector (the word "refund", its real numbers, and its point on a plot). Texts with a similar meaning have similar vectors (the 16 words of the exercise notebook on the same plot), and the similarity of two vectors is one number. A search by meaning embeds the question, computes its similarity with every chunk and returns the most similar. Documents are indexed once in chunks; each search returns the closest few. In an agent, this pipeline sits behind a tool: the model writes a query and sees only the passages. A first RAG is easy to build, but its results are not always the right passage.
3. Designing a good RAG (~14 min): four components decide what comes back, and you tune each one for your use case: chunking, embedding, the search method, refining. The pipeline comes back small on each slide. Chunking: split documents into smaller pieces; where to cut and what the search returns. Embedding, two slides: models differ in four ways (languages, domain, vector size, input length), and the model decides which texts are close (a general model against a medical model, as two planes; the near miss). The search method: by meaning, by exact words, or both. Refining: the old 14-day page first, a filter on its status field, then the reranker. On one provider's test, these components cut failed retrievals by two thirds.
4. When to use RAG, or not (~5.5 min): general instructions go in the instructions and domain knowledge behind a search; how you retrieve depends on the use case: the support agent searches by meaning, a coding agent with grep, and both are RAG. Then back to the ticket, with the search tool repaired as in the exercise.
5. What to remember (~3 min): the pros and cons of RAG (what it provides, what to keep in mind: the search must find the right passage, changed documents must be indexed again, data poisoning), then one summary slide with four takeaways.
Then two lead-up slides (~2.5 min): the notebook (a search built by hand, four steps), and the exercise (the ticket, steps 2 to 5, what to watch in the viewer).

Extras: eight slides outside the flow, in `rag/extras/` (see `rag/extras/outline.md`), for the extras file at the end of the deck: the three questions that decide if you need an index (the flowchart), answer only from the passages, check the draft, rewrite the query, compress a passage, a page as an image, a long window against RAG, guard who writes.

Slides that can go fast if time is short: the classic RAG slide (when the room knows RAG), the list of how embedding models differ, and the bar chart of failed retrievals.

Takeaway: RAG lets the model answer from your own documents, with only the passages a step needs, each with its source.

Running example, continued from the Introduction: the store's customer support agent. It has the bare loop, the tool that reads the customer's orders, and the case notes (Introduction). In this chapter it gets one search tool over the policies and the past cases.
The ticket (exercise ticket `sweater-return`): "The merino sweater I bought last month is too small. Can I send it back?" It needs the returns policy (30 days of delivery, tags attached), the return labels policy (free, emailed by support) and one past case (a return the team accepted in January 2026). Until 15 January 2026 the rule was 14 days, and the old returns page and the old cases are still in the documents (`exercises/data/`).
- Problem: the agent answers from its training, from what models know about stores in general, and promises what the store does not offer (a refund of the shipping fee, a free pickup at home), as the airline's chatbot did. Pasting every policy and past case in buries the one passage that answers among look-alikes such as the old returns page and the size guide.
- Method: retrieval over the policies and the past cases, as a tool that returns only the relevant passages, each with its source. RAG in general (Part 1 steps back from the example), then its components on the support agent (Part 2), then when an index is the right choice (Part 3).
- Repair: back to the ticket at the end of Part 3, with the two tools of the exercise's solution: a search over the policies (its description makes the model search for the rule; its result has no archived pages, each passage with its source and date) and a search over the past cases (old cases under the 14-day rule: the policy wins, the reply keeps their form). [speaker: the repaired reply, from the exercise run]
- Still wrong at the end: the agent knows the rule but not the facts of the order (when it was delivered), and it cannot act (create the label). The MCP chapter starts there.
-->

---
src: ../rag/slides.md
---
