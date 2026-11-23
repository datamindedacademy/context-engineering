# Context engineering: RAG

Outline of the RAG chapter only. The other chapters have their own owners. One `## N.` card per slide; the page for card N is `pages/NN-slug.md` with `outline: N`, and its speaker notes are `notes/NN-slug.md`, the only copy of what the speaker says. The chapter divider (title slide and the owner's notes) is `parts/06-rag.md`, which imports `rag/slides.md`. The three part dividers and the Extras divider are pages of this chapter, each with a card of Type "Section divider" (no beat, no headline).

Written down on 23 November 2026 from the approved storyboard in `story.md` (flow approved by the presenter on 23 November 2026). Story changes are logged in `story.md` and made on the cards. Pictures, the anchor and the callbacks come later, in the visual plan: no card has a Visual line yet.

## The story

**Question.** How does the support agent answer from the store's policies and past cases, when pasting them all in buries the answer?

**Big idea.** RAG brings in only the passages a step needs, each with its source.

**Promise.** You can give an agent one search tool over a large, changing set of documents that returns only the passages a step needs, each with its source; make that search find the right passage and not a near miss, with the creators' rules; and say when the prompt or a plain search is the better choice.

**From.** When an agent must answer from their own documents, they paste the documents into the prompt or the instructions, or hope the model knows.

**To.** They put the documents behind a search tool that returns a few passages with sources, tune it with the creators' rules, guard who writes to it, test it on their own tickets, and skip the index when the prompt or a plain search is enough. `[added]` (wording)

The shape is Mario's (course brief, the narrative pattern): the problem, then Part 1 How RAG works, Part 2 Designing a good RAG, Part 3 When to use RAG, or not, then What to remember, then Extras. RAG is the method the chapter teaches; the other ways to bring in context (all in the prompt, a plain search tool) appear only in Part 3. No slide shows GOAL and TRADE-OFF: they steer each part and are said in the notes.

## Section shape

| Part | Question | GOAL | TRADE-OFF | Slides | Minutes |
| --- | --- | --- | --- | --- | --- |
| The problem | Why does the support agent get this ticket wrong, and why not paste the documents in? | The reply follows this store's policies and the way the team handled such cases before. | The answer is in the policies and the past cases, but they change, grow with every ticket and bury the answer when pasted in whole. | 1 to 4 | 7 |
| How RAG works | What happens between the query and the passages? | Know what the search tool does inside, so you know where it can fail. | A search by meaning finds what the words miss, and finds what is close but wrong. | 5 to 9 | 7.5 |
| Designing a good RAG | Which components of a RAG can you tune, so the search returns the passage that answers and not a near miss? | The right passage is among the few that reach the window. | Each component you tune adds work at indexing time or at search time. | 10 to 16 | 12 |
| When to use RAG, or not | When is an index the right way to bring documents in, and when are the prompt or a plain search better? | Each set of documents reaches the window the cheapest way that still finds the answer. | An index finds by meaning at any size, but you must build it, keep it current and guard who writes to it. | 17 to 22 | 10 |
| What to remember | What do you take away? | | | 23 | 1.5 |
| Extras | Good slides outside the flow, for the presenter to integrate later. | | | 24 to 31 | |

About 38 minutes of slides, 27 slides and 4 dividers. The problem has no divider. Each part opens with a divider in the form of Mario's chapters: `layout: section`, `class: course-divider`, the section index "RAG · Part N of 3" and the part name as title (5, 10, 17). The Extras divider (24) has the section index "RAG · Extras". Part 2 is built on one idea: a RAG has a few essential components that you tune for your use case (chunking, embedding, hybrid search, reranking), with one picture of the pipeline that comes back; not every knob.

## Voice

The form of Mario's chapters (course brief, Speaker notes): each slide's notes open with the minutes ("~2 min."), put `[click]` where the speaker clicks, give the point of the slide, and end on a line "Bridge:" to the next slide. Spoken, plain, short sentences, second person. A term is defined in the sentence that first uses it. Notes never say slide numbers; they name the idea. The model is the component the room builds with, never a colleague.

- No AI writing tics, no filler (course brief, The presenters).
- History is context: years, not exact dates, a few lines inside a slide of the problem, never a slide of its own.
- One everyday comparison per idea, spoken in the notes, carried to the slides that build on it; a slide draws it only when the presenters ask.
- The notes may link back to the Introduction where the problem or the method meets one of its objects. No links between chapters on the slides.
- The move is named in the notes of the slide that shows it, with the course's move names only (load it just in time, write it outside, shrink what is there, isolate it). The four moves diagram is designed later; no slide is kept for it.
- The test on your own tickets closes Part 3, as the easiest test of the method. Depth comes in a later course.

## The running example

The store's support agent of `slides/RUNNING-EXAMPLE.md`. Read it for the agent, the people and the terms.

- **What the agent has when the chapter starts**: the bare loop, the tool that reads the customer's orders, and the case notes (Introduction).
- **The problem**: one ticket that needs both a policy and a past case. The agent answers from what models know about stores in general, not from this store, and gets both wrong.
- **The obvious fix, and why it fails**: paste every policy and past case in. It buries the one passage that answers; the policies change, and the past cases grow with every ticket.
- **The method**: one search tool over the policies and the past cases. It returns only the passages the step needs, each with its source.
- **The repair**: back to the ticket in Part 3; the agent finds this store's rule and past case.
- **Still wrong at the end**: the agent knows the rule but not the facts of the order, and it cannot act. This is background for the presenters: the last click of the repair shows what no document holds, with no hand-off on the slides.
- **Where it appears**: the problem and the repair are about the ticket; Part 1 steps back to generic labels; Parts 2 and 3 show each component and each choice on the support agent.
- **Values**: from the exercise fixtures (`exercises/store/fixtures/` on the `exercises/setup` branch). Until the exercises are set, every ticket value is a `[speaker: ticket and values, after the exercises]` placeholder; no invented numbers. A value the fixtures lack is added with Mario, not invented on a slide.
- **Examples stay general**: no specific details in tickets or cases (user, a dry-run point: less cognitive load).
- The example is hypothetical. No number, fact or quote about it is said as measured. A part the speaker has built or measured gets a `[speaker: …]` placeholder and a `[verify]` item.

## Names

- Terms from `slides/RUNNING-EXAMPLE.md`, word for word: policies, past cases, case notes, ticket, reply, resolution, instructions, budget (the window, never money), context window, tool result. Policies and procedures are different things: RAG brings in policies, Skills bring in procedures.
- Allowed on slides as terms: RAG, retrieval, search tool, query, passage, source, index, indexing time, search time, chunk, chunking, embedding, embedding model, search by meaning, exact words, hybrid search, reranking, near miss.
- The tool: one search tool over the policies and the past cases. Its name is open; until it is decided, say "the search over the policies and past cases", the words of the MCP and Subagents chapters.
- Vendor, product and organisation names: only on the history line (the RAG paper of 2020) and in citation lines. Generic labels elsewhere: vector database, embedding model, model provider.
- Citation line only on a slide with a picture from a source or a specific value or measure (profile, House rules). Sourced numbers that are not the point of a slide stay in the notes.

## 1. The generic reply
- **Title**: The agent answers the ticket from stores in general, not from this store
- **Section**: The problem
- **Beat**: what can go wrong
- **Headline**: The agent answers the ticket from stores in general, not from this store.
- **Visual**: example: the sweater ticket; the agent's generic reply beside this store's rule.
- **Sources**: exercise fixtures (`origin/exercises/rag-skills`): ticket `sweater-return` (customer c-4471), `policies/returns.md`, `policies/returns-2024.md`, `past_cases/2026-01-18-return-2050.md`.
- **Open**: the generic reply on the slide is illustrative: `[speaker: the reply the course model gives, from the exercise run]`; `[verify]` that the run gives a generic rule (14 days or similar).

## 2. Paste it all in
- **Title**: Pasting every policy and past case in buries the one passage that answers
- **Section**: The problem
- **Beat**: what can go wrong
- **Headline**: Pasting every policy and past case in buries the one passage that answers.
- **Visual**: contrast: every policy and past case pasted into the window; the passage that answers is lost in it.
- **Sources**: `exercises/rag_exercises.md` (44 policy pages, about 3,400 tokens; about 200 past cases, about 22,000 tokens).

## 3. One search, two passages
- **Title**: One search brings in only the passages this ticket needs
- **Section**: The problem
- **Beat**: solved
- **Headline**: One search brings in only the passages this ticket needs.
- **Visual**: mechanism: one search; two policy passages and one past case enter the window, each with its source. Caption RETRIEVAL-AUGMENTED GENERATION, one history line.
- **Sources**: Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks, 2020: https://arxiv.org/abs/2005.11401
- **Open**: passages from the fixtures: `policies/returns.md`, `policies/return-labels.md`, `past_cases/2026-01-18-return-2050.md`. The slide shows no query text: the exercise query "return window for clothing" (policies only) returns `size-guide.md`, `returns.md`, `holiday-returns.md` (trainer notes), not these three. `[verify]` the query that returns these three passages with the solution tool.

## 4. What you get, what you pay
- **Title**: RAG keeps the window small, and the search decides what the agent knows
- **Section**: The problem
- **Beat**: goal
- **Headline**: RAG keeps the window small, and the search decides what the agent knows.
- **Visual**: contrast: what you get and what you pay, in Mario's form.
- **Open**: `[added]` the third cost (whoever writes to the index reaches the window).

## 5. Part 1 divider
- **Title**: How RAG works
- **Type**: Section divider
- **Section**: How RAG works

## 6. Just a tool
- **Title**: To the model, RAG is one more tool: it writes the query and sees only the passages
- **Section**: How RAG works
- **Beat**: under the hood
- **Headline**: To the model, RAG is one more tool: it writes the query and sees only the passages.
- **Visual**: mechanism: the search tool in the tool list; a query goes out, passages with sources come into the window.
- **Sources**: Anthropic, Building effective agents: https://www.anthropic.com/engineering/building-effective-agents; Anthropic, Effective context engineering for AI agents: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- **Open**: `[verify]` the dates of the two Anthropic posts.

## 7. Meaning, not words
- **Title**: A search by meaning finds the passage even when the words differ
- **Section**: How RAG works
- **Beat**: under the hood
- **Headline**: A search by meaning finds the passage even when the words differ.
- **Visual**: contrast: a search by words misses the passage; a search by meaning finds it.

## 8. Index once, search every time
- **Title**: Documents are indexed once in chunks; each search returns the closest few
- **Section**: How RAG works
- **Beat**: under the hood
- **Headline**: Documents are indexed once in chunks; each search returns the closest few.
- **Visual**: mechanism: two rows, indexing time (once, and when documents change) and query time (every search); the pipeline picture starts here.
- **Sources**: Anthropic, Introducing Contextual Retrieval, 2024: https://www.anthropic.com/news/contextual-retrieval

## 9. The easy part
- **Title**: A first RAG is easy to build; the closest chunk is not always the answer
- **Section**: How RAG works
- **Beat**: what can go wrong
- **Headline**: A first RAG is easy to build; the closest chunk is not always the answer.
- **Visual**: example: the near miss; the archived 14-day returns page ranks above the current 30-day page.
- **Sources**: `exercises/rag_exercises.md`, notes for trainers ("how many days to return an item": `returns-2024.md` 0.866, `returns.md` 0.864; the ticket word for word: `past_cases/2024-12-04-return-1809.md` 0.86).
- **Open**: `[verify]` the two scores against the final exercise index (they are on the slide, with a citation line).

## 10. Part 2 divider
- **Title**: Designing a good RAG
- **Type**: Section divider
- **Section**: Designing a good RAG

## 11. The components you can tune
- **Title**: A RAG has a few essential components; tune each one for your use case
- **Section**: Designing a good RAG
- **Beat**: goal
- **Headline**: A RAG has a few essential components; tune each one for your use case.
- **Visual**: anchor: the pipeline with its four components marked.
- **Open**: one picture of the pipeline (chunking, embedding, search, reranking) that comes back small on the next four slides; not every knob, only these four (user, 23 November 2026).

## 12. Chunking
- **Title**: Chunking: cut where the meaning holds, and give each chunk its document's context
- **Section**: Designing a good RAG
- **Beat**: solved
- **Headline**: Chunking: cut where the meaning holds, and give each chunk its document's context.
- **Visual**: contrast: a chunk alone and the same chunk with its document's context; the pipeline small, chunking lit.
- **Sources**: Anthropic, Introducing Contextual Retrieval, 2024 (chunk size, boundary and overlap; the contextualized chunk example; one-time cost $1.02 per million document tokens): https://www.anthropic.com/news/contextual-retrieval. Fixtures: `policies/returns.md` cut every 200 characters splits "Tags must | still be attached" (checked 23 November 2026); `policies/returns-2024.md` (status archived, replaced on 15 January 2026, `rag_exercises.md`); notebook steps 1 and 4 (`rag_pipeline.ipynb`); `store/search.py` puts the page title in front of each section.
- **Open**: the chunks are the returns pages of the near miss, not `returns` and `broken-on-arrival` (writer, 23 November 2026: the near miss runs through Part 2).

## 13. Embedding
- **Title**: Embedding: the embedding model decides what counts as close in meaning
- **Section**: Designing a good RAG
- **Beat**: solved
- **Headline**: Embedding: the embedding model decides what counts as close in meaning.
- **Visual**: mechanism: texts as points, close in meaning is close together; embedding lit.
- **Sources**: Anthropic, Introducing Contextual Retrieval, 2024 ("We found Gemini and Voyage embeddings to be particularly effective"): https://www.anthropic.com/news/contextual-retrieval. Exercise: the scores 0.866 and 0.864, and the ticket as query (past case 1809 at 0.86), `rag_exercises.md` notes for trainers; the exercise model is about 70 MB, English, 384 numbers per chunk (`store/search.py`, index shape checked 23 November 2026).
- **Open**: `[added]` (user: embeddings as a component); `[verify]` a primary source for choosing an embedding model by language and domain (the notes say it as advice, with no source); `[speaker: the language of your customers' tickets]`. The map is a drawing, not measured positions.

## 14. Hybrid search
- **Title**: Hybrid search: search by meaning and by exact words, then merge the results
- **Section**: Designing a good RAG
- **Beat**: solved
- **Headline**: Hybrid search: search by meaning and by exact words, then merge the results.
- **Visual**: mechanism: keyword search and meaning search side by side, then one merged list; says what keyword search is; search lit.
- **Sources**: Anthropic, Introducing Contextual Retrieval, 2024: https://www.anthropic.com/news/contextual-retrieval. Measured by the writer on the exercise index (249 chunks, 23 November 2026), query "final sale": by meaning 1 `past_cases/2026-02-13-price-drop-1144.md`, 2 `policies/outlet.md`, 3 `past_cases/2024-06-03-price-drop-2295.md`; by exact words (plain BM25) only `policies/outlet.md`; merged by rank fusion over the top 20 of each: outlet first.
- **Open**: `[verify]` rerun the lists with the final exercise index; the exercise has no keyword search, so the BM25 and the merge are not in the exercise.

## 15. Reranking
- **Title**: Reranking: search wide, then rerank and keep only the best few passages
- **Section**: Designing a good RAG
- **Beat**: solved
- **Headline**: Reranking: search wide, then rerank and keep only the best few passages.
- **Visual**: mechanism: a wide list of passages, reranked, the best few kept; reranking lit.
- **Sources**: Anthropic, Introducing Contextual Retrieval, 2024 (top 150 retrieved, top 20 kept; the latency quote): https://www.anthropic.com/news/contextual-retrieval. Measured by the writer on the exercise index (23 November 2026), query "how many days to return an item", top 50 by meaning reranked with a small open cross-encoder (ms-marco-MiniLM-L-6-v2): 1 `returns.md` (was 2), 2 `returns-2024.md` (was 1), 3 `returns.md` "How a return works" (was 26); the same top two with 20 and 100.
- **Open**: `[verify]` the presenter reruns it with the reranker the course will use; the exercise has no reranker.

## 16. Fewer failed retrievals
- **Title**: On one provider's test, these components cut failed retrievals by two thirds
- **Section**: Designing a good RAG
- **Beat**: solved
- **Headline**: On one provider's test, these components cut failed retrievals by two thirds.
- **Visual**: evidence: the provider's numbers redrawn as bars in the deck's style, source cited.
- **Sources**: Anthropic, Introducing Contextual Retrieval, 2024 (5.7% to 1.9%, top 20, with reranking): https://www.anthropic.com/news/contextual-retrieval. The steps, checked on the page 23 November 2026: contextual embeddings 5.7% to 3.7% (35%), with contextual BM25 2.9% (49%), reranked 1.9% (67%).

## 17. Part 3 divider
- **Title**: When to use RAG, or not
- **Type**: Section divider
- **Section**: When to use RAG, or not

## 18. The prompt instead
- **Title**: A small, stable set of documents goes straight into the prompt
- **Section**: When to use RAG, or not
- **Beat**: goal
- **Headline**: A small, stable set of documents goes straight into the prompt.
- **Visual**: contrast: a small set of documents straight in the prompt, beside an index.
- **Sources**: Anthropic, Introducing Contextual Retrieval, 2024 (under 200,000 tokens): https://www.anthropic.com/news/contextual-retrieval; exercise fixtures `policies/escalation.md` (the hand-over page).
- **Open**: `[speaker: which of the store's documents is small and stable enough]`; the writer proposes the hand-over page (`policies/escalation.md`, the 100 euro limit) `[added]`; the 200,000-token value is in the notes only; `[added]` the slide keeps "prompt" and the notes define it as the instructions (the presenter may prefer "instructions" on the slide, on slides 20 and 23 too).

## 19. A plain search instead
- **Title**: Exact names and fields need a plain search, not an index
- **Section**: When to use RAG, or not
- **Beat**: goal
- **Headline**: Exact names and fields need a plain search, not an index.
- **Visual**: example: an exact name or number; a plain search finds it, a search by meaning misses it.
- **Sources**: Anthropic, Effective context engineering for AI agents, 2025: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents; course exercise, measured with `store/search.py` on 2026-11-23: the query "order 2050" over the past cases puts `past_cases/2026-01-18-return-2050.md` 88th (top three: price drop 2295, price drop 1196, double charge 2043); the order number is a front matter field, not in the embedded text; a text search for "2050" finds that one file.
- **Open**: `[speaker: your team's practice: a SQL filter on metadata, then the semantic search]`; `[verify]` rerun the measurement before the course (script: `.rework/rag-rework-2/write/C-measure/q.py`).

## 20. Three questions decide
- **Title**: Three questions decide if a set of documents needs an index
- **Section**: When to use RAG, or not
- **Beat**: solved
- **Headline**: Three questions decide if a set of documents needs an index.
- **Visual**: words: three questions as a small decision flow, in Mario's form.
- **Sources**: Anthropic, Effective context engineering for AI agents, 2025 (glob and grep just in time, no stale index; up-front retrieval for less dynamic content): https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents; Anthropic, Introducing Contextual Retrieval, 2024 ("the simplest solution"): https://www.anthropic.com/news/contextual-retrieval
- **Open**: `[added]` the wording of the three questions and of the fourth way in (search the live files).

## 21. Back to the ticket
- **Title**: Back to the ticket: the agent finds this store's rule and past case
- **Section**: When to use RAG, or not
- **Beat**: solved
- **Headline**: Back to the ticket: the agent finds this store's rule and past case.
- **Visual**: callback: the ticket of slide 1; the passages in the window, the reply follows the rule; last click: the facts of the order are still missing.
- **Sources**: exercise fixtures: ticket `sweater-return` (c-4471, Jonas Peeters, order 5011 placed 24 February 2026), `policies/returns.md`, `policies/return-labels.md`, `past_cases/2026-01-18-return-2050.md`; `solutions/rag/tools.py` (query as a question, archived pages dropped); `orders.json` (order 5011: placed 2026-02-24, status delivered, no delivery date). Measured 2026-11-23: "return window for clothing" over the policies puts `returns.md` third behind `returns-2024.md` and `size-guide.md`.
- **Open**: `[speaker: the reply the course model gives with the solution's tools, from the exercise run]` (the reply on the slide is written by the writer); the last click shows what no document holds (the delivery date of the order, the action), the MCP chapter's start.

## 22. Test it on your own tickets
- **Title**: Test on your own closed tickets that the right passage comes back
- **Section**: When to use RAG, or not
- **Beat**: solved
- **Headline**: Test on your own closed tickets that the right passage comes back.
- **Visual**: mechanism: closed tickets as a test set: question, expected passage, found or not.
- **Sources**: Es et al., Ragas, 2023: https://arxiv.org/abs/2309.15217; course exercise, measured with `store/search.py` on 2026-11-23: the 30 past cases closed in 2026, each ticket word for word as the query over the policies, top 3, expected page from the case's rule line: 22 of 30 found; the three returns missed (ranks 6, 7, not in the top 10); double charge 4170 and late parcel 2393 first.
- **Open**: `[added]` the past cases as a ready test set; `[speaker: name the later course]`; `[verify]` rerun before the course (script: `.rework/rag-rework-2/write/C-measure/evalset.py`).

## 23. What to remember about RAG
- **Title**: What to remember about RAG
- **Section**: What to remember
- **Beat**: remember
- **Headline**: RAG brings in only the passages a step needs, each with its source.
- **Visual**: anchor: four takeaways, each with a small drawing from the chapter.
- **Open**: `[added]` the wording of the four takeaways.

## 24. Extras divider
- **Title**: Extras
- **Type**: Section divider
- **Section**: Extras

## 25. Answer only from the passages
- **Title**: Tell the agent to answer only from the passages, or search again
- **Section**: Extras
- **Beat**: solved
- **Headline**: Tell the agent to answer only from the passages, or search again.

## 26. Check the draft against its passages
- **Title**: The agent checks its draft against its sources and searches again
- **Section**: Extras
- **Beat**: solved
- **Headline**: The agent checks its draft against its sources and searches again.

## 27. Rewrite the query
- **Title**: Rewrite the ticket into what to look for before you search
- **Section**: Extras
- **Beat**: solved
- **Headline**: Rewrite the ticket into what to look for before you search.

## 28. Compress a passage
- **Title**: Cut each passage down to the lines that answer the ticket
- **Section**: Extras
- **Beat**: solved
- **Headline**: Cut each passage down to the lines that answer the ticket.

## 29. Search a page as an image
- **Title**: Embed a scanned page as an image to keep its tables
- **Section**: Extras
- **Beat**: under the hood
- **Headline**: Embed a scanned page as an image to keep its tables.

## 30. A long window against RAG
- **Title**: A long enough window can beat RAG on quality, at a higher cost
- **Section**: Extras
- **Beat**: under the hood
- **Headline**: A long enough window can beat RAG on quality, at a higher cost.
- **Sources**: Li et al., Self-Route, 2024: https://arxiv.org/abs/2407.16833
- **Open**: `[added]`; `[verify]` the affiliation.

## 31. Guard who writes
- **Title**: Whoever writes to the index writes into the window: guard who writes
- **Section**: Extras
- **Beat**: what can go wrong
- **Headline**: Whoever writes to the index writes into the window: guard who writes.
- **Sources**: Zou et al., PoisonedRAG, USENIX Security 2025: https://arxiv.org/abs/2402.07867; Greshake et al., Indirect Prompt Injection, 2023: https://arxiv.org/abs/2302.12173
- **Open**: `[verify]` that the past-case fixtures hold customer text; a Part 2 rule here, a Part 3 cost on 20 November.
