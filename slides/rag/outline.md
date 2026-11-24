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
| How RAG works | What happens between the query and the passages? | Know what the search tool does inside, so you know where it can fail. | A search by meaning finds what the words miss, and finds what is close but wrong. | 5 to 10 | 9 |
| Designing a good RAG | Which components of a RAG can you tune, so the search returns the passage that answers and not a near miss? | The right passage is among the few that reach the window. | Each component you tune adds work at indexing time or at search time. | 11 to 17 | 12 |
| When to use RAG, or not | When is an index the right way to bring documents in, and when are the prompt or a plain search better? | Each set of documents reaches the window the cheapest way that still finds the answer. | An index finds by meaning at any size, but you must build it, keep it current and guard who writes to it. | 18 to 23 | 10 |
| What to remember | What do you take away? | | | 24 | 1.5 |
| Extras | Good slides outside the flow, for the presenter to integrate later. | | | 25 to 32 | |

About 40 minutes of slides, 28 slides and 4 dividers. The problem has no divider. Each part opens with a divider in the form of Mario's chapters: `layout: section`, `class: course-divider`, the section index "RAG · Part N of 3" and the part name as title (5, 11, 18). The Extras divider (25) has the section index "RAG · Extras". Part 2 is built on one idea: a RAG has a few essential components that you tune for your use case (chunking, embedding, the search method, refining), with one picture of the pipeline that comes back; not every knob.

## Voice

The form of Mario's chapters (course brief, Speaker notes): each slide's notes open with the minutes ("~2 min."), put `[click]` where the speaker clicks, give the point of the slide, and end on a line "Bridge:" to the next slide. Spoken, plain, short sentences, second person. A term is defined in the sentence that first uses it. Notes never say slide numbers; they name the idea. The model is the component the room builds with, never a colleague.

- No AI writing tics, no filler (course brief, The presenters).
- History is context: years, not exact dates, a few lines inside a slide of the problem, never a slide of its own.
- One everyday comparison per idea, spoken in the notes, carried to the slides that build on it; a slide draws it only when the presenters ask.
- The notes may link back to the Introduction where the problem or the method meets one of its objects. No links between chapters on the slides.
- The move is named in the notes of the slide that shows it, with the course's move names only (load it just in time, write it outside, shrink what is there, isolate it). The four moves diagram (`DgFourMoves`) appears small, with load it just in time lit, on the slide that shows the method on the ticket (card 3; course brief, 24 November 2026).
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
- Allowed on slides as terms: RAG, retrieval, search tool, query, passage, source, index, indexing time, search time, chunk, chunking, embedding, embedding model, retriever, search method, search by meaning, exact words, keyword search, hybrid search, refining, reranking, near miss. The four components have general names (user, 24 November 2026): chunking, embedding, the search method, refining (everything done to the results after the search; reranking is the main example).
- The tool: one search tool over the policies and the past cases. Its name is open; until it is decided, say "the search over the policies and past cases", the words of the MCP and Subagents chapters.
- Vendor, product and organisation names: only on the history line (the RAG paper of 2020) and in citation lines. Generic labels elsewhere: vector database, embedding model, model provider.
- Citation line (user, 24 November 2026, whole deck): only for a published source (a paper, an article, a vendor page) behind a number, a chart or a quote on the slide, in the form of Mario's chapters: `<p class="sm-src">Source: Author, <a href="URL">Title</a>, Month Year</p>` (the year alone when the month is unknown). No line for the course exercise or the fixtures. Sourced numbers that are not the point of a slide stay in the notes.

## 1. The generic reply
- **Title**: The agent answers from stores in general
- **Section**: The problem
- **Beat**: what can go wrong
- **Headline**: The agent answers the ticket from stores in general, not from this store.
- **Visual**: example: the sweater ticket; the agent's generic reply beside this store's rule.
- **Sources**: exercise fixtures (`origin/exercises/rag-skills`): ticket `sweater-return` (customer c-4471), `policies/returns.md`, `past_cases/2026-01-18-return-2050.md`.
- **Open**: the generic reply on the slide is illustrative: `[speaker: the reply the course model gives, from the exercise run]`; `[verify]` that the run gives a generic rule (14 days or similar).

## 2. Paste it all in
- **Title**: Pasting it all in buries the answer
- **Section**: The problem
- **Beat**: what can go wrong
- **Headline**: Pasting every policy and past case in buries the one passage that answers.
- **Visual**: contrast: every policy and past case pasted into the window; the passage that answers is lost among look-alikes (the size guide, the holiday returns page).
- **Sources**: `exercises/rag_exercises.md` (44 policy pages, about 3,400 tokens; about 200 past cases, about 22,000 tokens). Fixtures `policies/size-guide.md`, `policies/holiday-returns.md` (current pages close in meaning to the returns rule).
- **Open**: Numbers on the slide (user, 24 November 2026): no order, customer or case ids; rounded values with "about"; exact values in the notes and Sources. About 45 policy pages (44).

## 3. One search, two passages
- **Title**: One search brings in what the ticket needs
- **Section**: The problem
- **Beat**: solved
- **Headline**: One search brings in only the passages this ticket needs.
- **Visual**: mechanism: one search; two policy passages and one past case enter the window, each with its source. Caption RETRIEVAL-AUGMENTED GENERATION; the small four moves diagram (DgFourMoves) with load it just in time lit; a Source line for the 2020 paper.
- **Sources**: Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks, May 2020: https://arxiv.org/abs/2005.11401
- **Open**: passages from the fixtures: `policies/returns.md`, `policies/return-labels.md`, `past_cases/2026-01-18-return-2050.md`. The slide shows no query text: the exercise query "return window for clothing" (policies only) returns `size-guide.md`, `returns.md`, `holiday-returns.md` (trainer notes), not these three. `[verify]` the query that returns these three passages with the solution tool.

## 4. What it provides
- **Title**: A small window, but the search decides
- **Section**: The problem
- **Beat**: goal
- **Headline**: RAG keeps the window small, and the search decides what the agent knows.
- **Visual**: contrast: what it provides and what to keep in mind, in Mario's form: three short items per column, at most one short line under each.
- **Open**: `[added]` the third point to keep in mind (whoever writes to the index reaches the window).

## 5. Part 1 divider
- **Title**: How RAG works
- **Type**: Section divider
- **Section**: How RAG works

## 6. Retrieve, then generate
- **Title**: Retrieve first, then generate
- **Section**: How RAG works
- **Beat**: under the hood
- **Headline**: Classic RAG: a retriever finds the passages that match the question, and the model answers from them.
- **Visual**: mechanism: a question; a retriever finds the relevant passages in the documents; the passages go with the question to the model; the model answers from them. Generic labels, caps RETRIEVE and GENERATE.
- **Sources**: Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks, May 2020 (a retriever over Wikipedia, then a generator): https://arxiv.org/abs/2005.11401
- **Open**: `[added]` (user, 24 November 2026: one slide on the classic idea before the tool).

## 7. Just a tool
- **Title**: To the model, RAG is just a tool
- **Section**: How RAG works
- **Beat**: under the hood
- **Headline**: In an agent, retrieval sits behind a tool: the model writes the query and sees only the passages.
- **Visual**: mechanism: the search tool in the tool list; a query goes out, passages with sources come into the window; how the search works stays inside the tool.
- **Sources**: Anthropic, Building effective agents: https://www.anthropic.com/engineering/building-effective-agents; Anthropic, Effective context engineering for AI agents: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- **Open**: `[verify]` the dates of the two Anthropic posts.

## 8. Meaning, not words
- **Title**: Search by meaning finds other words
- **Section**: How RAG works
- **Beat**: under the hood
- **Headline**: A search by meaning finds the passage even when the words differ.
- **Visual**: contrast: a search by words misses the passage; a search by meaning finds it.

## 9. Index once, search every time
- **Title**: Index once, search every time
- **Section**: How RAG works
- **Beat**: under the hood
- **Headline**: Documents are indexed once in chunks; each search returns the closest few.
- **Visual**: mechanism: two rows, indexing time (once, and when documents change) and query time (every search); the pipeline picture starts here.
- **Sources**: Anthropic, Introducing Contextual Retrieval, Sep 2024: https://www.anthropic.com/news/contextual-retrieval

## 10. The near miss
- **Title**: The closest chunk is not always the answer
- **Section**: How RAG works
- **Beat**: what can go wrong
- **Headline**: A first RAG is easy to build; the closest chunk is not always the answer.
- **Visual**: example: the near miss; for "can I return a sweater that is too small" the size guide (a current page about sizes, with no time limit) comes first and the returns rule seventh. No scores on the slide.
- **Sources**: measured on the exercise index (`origin/exercises/rag-skills`, `store/search.py`, model BAAI/bge-small-en-v1.5, 24 November 2026), policies only, the archived page left out: "can I return a sweater that is too small": 1 `policies/size-guide.md`, 2 `large-items.md`, 3 `clothing-care.md`, 4 `wrong-item.md`, 5 `holiday-returns.md`, 6 `exchanges.md`, 7 `returns.md`. The exercise's own query "return window for clothing": 1 `size-guide.md`, 2 `returns.md`, 3 `holiday-returns.md` (also the trainer notes of `rag_exercises.md`). Fixture text: `size-guide.md` "If a size does not fit, the customer can return the item and order another size. See the returns policy for the time limit."
- **Open**: `[verify]` the ranking against the final exercise index (the exercise still holds the archived page `returns-2024.md`, which ranks first for "return window for clothing" when it is in the index).

## 11. Part 2 divider
- **Title**: Designing a good RAG
- **Type**: Section divider
- **Section**: Designing a good RAG

## 12. The components you can tune
- **Title**: Four components decide what comes back
- **Section**: Designing a good RAG
- **Beat**: goal
- **Headline**: A RAG has a few essential components; tune each one for your use case.
- **Visual**: anchor: the pipeline with its four components marked: chunking, embedding, the search method, refining.
- **Open**: one picture of the pipeline that comes back small on the next four slides; not every knob, only these four (user, 23 November 2026). General names (user, 24 November 2026): "search method", not "hybrid search"; "refining" for everything done to the results after the search, with reranking as the main example.

## 13. Chunking
- **Title**: Chunking: one idea per chunk
- **Section**: Designing a good RAG
- **Beat**: solved
- **Headline**: Chunking: a small chunk carries one idea, so cut where the meaning holds and give each chunk its document's context.
- **Visual**: mechanism, in three steps: why chunk (a whole page is one blurred point and fills the window; one idea per chunk is matched precisely); where to cut (every 200 characters cuts the rule in half, at the heading it stays whole); context (a size guide chunk alone, then with its document's context); the pipeline small, chunking lit.
- **Sources**: Anthropic, Introducing Contextual Retrieval, Sep 2024 (chunk size, boundary and overlap; the contextualized chunk; one-time cost $1.02 per million document tokens): https://www.anthropic.com/news/contextual-retrieval. Fixtures: `policies/returns.md` cut every 200 characters splits "Tags must | still be attached" (checked 23 November 2026); `policies/size-guide.md`; notebook step 1 (`rag_pipeline.ipynb`); `store/search.py` cuts a policy at its headings and puts the page title in front of each section.
- **Open**: `[added]` the context line on the slide is written for the slide, in the form of the provider's example; the exercise index puts only the page title in front.

## 14. Embedding
- **Title**: Embedding: the model decides what is close
- **Section**: Designing a good RAG
- **Beat**: solved
- **Headline**: Embedding: the embedding model decides what counts as close in meaning.
- **Visual**: mechanism: texts as points, close in meaning is close together; the query lands nearer the size guide than the returns rule; embedding lit.
- **Sources**: Anthropic, Introducing Contextual Retrieval, Sep 2024 ("We found Gemini and Voyage embeddings to be particularly effective"): https://www.anthropic.com/news/contextual-retrieval. Exercise: the near miss ranking of the card "The near miss" (size guide 1, returns 7); the exercise model is about 70 MB, English, 384 numbers per chunk (`store/search.py`, index shape checked 23 November 2026).
- **Open**: `[added]` (user: embeddings as a component); `[verify]` a primary source for choosing an embedding model by language and domain (the notes say it as advice, with no source); `[speaker: the language of your customers' tickets]`. The map is a drawing, not measured positions.

## 15. Search method
- **Title**: Search method: combine meaning and words
- **Section**: Designing a good RAG
- **Beat**: solved
- **Headline**: Search method: search by meaning, search by exact words, or both at once: hybrid search.
- **Visual**: mechanism in three beats, in this order: search by meaning (what it finds, what it misses), keyword search by exact words (what it finds, what it misses), then both merged: hybrid search; search lit.
- **Sources**: Anthropic, Introducing Contextual Retrieval, Sep 2024: https://www.anthropic.com/news/contextual-retrieval. Measured by the writer on the exercise index (249 chunks, 23 November 2026, rechecked 24 November), query "final sale": by meaning 1 `past_cases/2026-02-13-price-drop-1144.md`, 2 `policies/outlet.md`, 3 `past_cases/2024-06-03-price-drop-2295.md`; by exact words (plain BM25) only `policies/outlet.md`; merged by rank fusion over the top 20 of each: outlet first.
- **Open**: `[verify]` rerun the lists with the final exercise index; the exercise has no keyword search, so the BM25 and the merge are not in the exercise.

## 16. Refining
- **Title**: Refining: search wide, keep the best few
- **Section**: Designing a good RAG
- **Beat**: solved
- **Headline**: Refining: improve the results after the search; rerank a wide list and keep only the best few passages.
- **Visual**: mechanism: a wide list where the returns rule is seventh; a reranker; the best three kept, the returns rule among them; refining lit.
- **Sources**: Anthropic, Introducing Contextual Retrieval, Sep 2024 (top 150 retrieved, top 20 kept; the latency quote): https://www.anthropic.com/news/contextual-retrieval. Measured on the exercise index (24 November 2026), policies only, the archived page left out, query "can I return a sweater that is too small": the closest 20 of 44 policy chunks by meaning (1 size guide, 2 items of 150 euro or more, 3 clothing care, 7 returns), reranked with a small open cross-encoder (Xenova/ms-marco-MiniLM-L-6-v2 in fastembed): 1 size guide (was 1), 2 clothing care (was 3), 3 returns (was 7).
- **Open**: `[verify]` the presenter reruns it with the reranker the course will use; the exercise has no reranker. Refining also covers filtering by a field in code and cutting a passage down (Extras); the slide shows reranking only.

## 17. Fewer failed retrievals
- **Title**: One test: two thirds fewer failed retrievals
- **Section**: Designing a good RAG
- **Beat**: solved
- **Headline**: On one provider's test, these components cut failed retrievals by two thirds.
- **Visual**: evidence: the provider's numbers redrawn as bars in the deck's style, source cited.
- **Sources**: Anthropic, Introducing Contextual Retrieval, Sep 2024 (5.7% to 1.9%, top 20, with reranking): https://www.anthropic.com/news/contextual-retrieval. The steps, checked on the page 23 November 2026: contextual embeddings 5.7% to 3.7% (35%), with contextual BM25 2.9% (49%), reranked 1.9% (67%).

## 18. Part 3 divider
- **Title**: When to use RAG, or not
- **Type**: Section divider
- **Section**: When to use RAG, or not

## 19. The prompt instead
- **Title**: Small, stable documents go in the prompt
- **Section**: When to use RAG, or not
- **Beat**: goal
- **Headline**: A small, stable set of documents goes straight into the prompt.
- **Visual**: contrast: a small set of documents straight in the prompt, beside an index.
- **Sources**: Anthropic, Introducing Contextual Retrieval, Sep 2024 (under 200,000 tokens): https://www.anthropic.com/news/contextual-retrieval; exercise fixtures `policies/escalation.md` (the hand-over page).
- **Open**: `[speaker: which of the store's documents is small and stable enough]`; the writer proposes the hand-over page (`policies/escalation.md`, the 100 euro limit) `[added]`; the 200,000-token value is in the notes only; `[added]` the slide keeps "prompt" and the notes define it as the instructions (the presenter may prefer "instructions" on the slide, on slides 21 and 24 too).

## 20. A plain search instead
- **Title**: Exact names need a plain search
- **Section**: When to use RAG, or not
- **Beat**: goal
- **Headline**: Exact names and fields need a plain search, not an index.
- **Visual**: example: an exact name or number; a plain search finds it, a search by meaning misses it.
- **Sources**: Anthropic, Effective context engineering for AI agents, 2025: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents; course exercise, measured with `store/search.py` on 2026-11-23: the query "order 2050" over the past cases puts `past_cases/2026-01-18-return-2050.md` 88th (top three: price drop 2295, price drop 1196, double charge 2043); the order number is a front matter field, not in the embedded text; a text search for "2050" finds that one file.
- **Open**: `[speaker: your team's practice: a SQL filter on metadata, then the semantic search]`; `[verify]` rerun the measurement before the course (script: `.rework/rag-rework-2/write/C-measure/q.py`). Numbers on the slide (user, 24 November 2026): no order, customer or case ids; rounded values with "about"; exact values in the notes and Sources. This slide keeps one exact identifier (order 2050), since it is about exact matching; the rank 88 shows as "about 90th".

## 21. Three questions decide
- **Title**: Three questions decide if you need an index
- **Section**: When to use RAG, or not
- **Beat**: solved
- **Headline**: Three questions decide if a set of documents needs an index.
- **Visual**: words: three questions as a small decision flow, in Mario's form.
- **Sources**: Anthropic, Effective context engineering for AI agents, 2025 (glob and grep just in time, no stale index; up-front retrieval for less dynamic content): https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents; Anthropic, Introducing Contextual Retrieval, Sep 2024 ("the simplest solution"): https://www.anthropic.com/news/contextual-retrieval
- **Open**: `[added]` the wording of the three questions and of the fourth way in (search the live files).

## 22. Back to the ticket
- **Title**: Back to the ticket: the rule and the case
- **Section**: When to use RAG, or not
- **Beat**: solved
- **Headline**: Back to the ticket: the agent finds this store's rule and past case.
- **Visual**: callback: the ticket of slide 1; the passages in the window, the reply follows the rule; last click: the facts of the order are still missing.
- **Sources**: exercise fixtures: ticket `sweater-return` (c-4471, Jonas Peeters, order 5011 placed 24 February 2026), `policies/returns.md`, `policies/return-labels.md`, `past_cases/2026-01-18-return-2050.md`; `solutions/rag/tools.py` (query as a question); `orders.json` (order 5011: placed 2026-02-24, status delivered, no delivery date). Measured 24 November 2026 (card "Refining"): "can I return a sweater that is too small" by meaning puts `returns.md` seventh; reranked from the closest 20, it is third.
- **Open**: `[speaker: the reply the course model gives with the solution's tools, from the exercise run]` (the reply on the slide is written by the writer); the last click shows what no document holds (the delivery date of the order, the action), the MCP chapter's start. Numbers on the slide (user, 24 November 2026): no order, customer or case ids; rounded values with "about"; exact values in the notes and Sources. The missing fact reads "when was his order delivered?" (order 5011 in the fixtures).

## 23. Test it on your own tickets
- **Title**: Test the search on your own closed tickets
- **Section**: When to use RAG, or not
- **Beat**: solved
- **Headline**: Test on your own closed tickets that the right passage comes back.
- **Visual**: mechanism: closed tickets as a test set: question, expected passage, found or not.
- **Sources**: Es et al., Ragas, 2023: https://arxiv.org/abs/2309.15217; course exercise, measured with `store/search.py` on 2026-11-23: the 30 past cases closed in 2026, each ticket word for word as the query over the policies, top 3, expected page from the case's rule line: 22 of 30 found; the three returns missed (ranks 6, 7, not in the top 10); double charge 4170 and late parcel 2393 first.
- **Open**: `[added]` the past cases as a ready test set; `[speaker: name the later course]`; `[verify]` rerun before the course (script: `.rework/rag-rework-2/write/C-measure/evalset.py`); rechecked on 24 November 2026 with the archived page left out of the index: 22 of 30, the same three returns missed. Numbers on the slide (user, 24 November 2026): no order, customer or case ids; rounded values with "about"; exact values in the notes and Sources. The score shows "3 in 4" (22 of 30).

## 24. What to remember about RAG
- **Title**: What to remember about RAG
- **Section**: What to remember
- **Beat**: remember
- **Headline**: RAG brings in only the passages a step needs, each with its source.
- **Visual**: anchor: four takeaways, each with a small drawing from the chapter (the near miss: the size guide first, the returns rule moved up).
- **Open**: `[added]` the wording of the four takeaways.

## 25. Extras divider
- **Title**: Extras
- **Type**: Section divider
- **Section**: Extras

## 26. Answer only from the passages
- **Title**: Tell the agent to answer only from the passages, or search again
- **Section**: Extras
- **Beat**: solved
- **Headline**: Tell the agent to answer only from the passages, or search again.
- **Visual**: example: the window after one search; three lines the instructions add, one per click.
- **Sources**: Anthropic, Reduce hallucinations (external knowledge restriction; cite sources; permission to say I don't know): https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations; exercise `rag_exercises.md`, Advanced B (cracked vacuum, the passages name the next rule).

## 27. Check the draft against its passages
- **Title**: The agent checks its draft against its sources and searches again
- **Section**: Extras
- **Beat**: solved
- **Headline**: The agent checks its draft against its sources and searches again.
- **Visual**: mechanism: the cracked vacuum draft; each claim matched to a passage; the claim the passage limits to items under 150 euro (this one is 189) sends a second search for items of 150 euro or more.
- **Sources**: Anthropic, Reduce hallucinations (verify each claim with a supporting quote, else retract): https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations; Asai et al., Self-RAG, 2023: https://arxiv.org/abs/2310.11511; Yan et al., Corrective RAG, 2024: https://arxiv.org/abs/2401.15884; fixtures `policies/broken-on-arrival.md`, `policies/large-items.md`, `orders.json` (order 5150, 189 euro); exercise `rag_exercises.md`, Advanced B.
- **Open**: `[added]` the draft's two claims are drawn for the slide, not a logged run of the agent. Numbers on the slide (user, 24 November 2026): no order, customer or case ids; rounded values with "about"; exact values in the notes and Sources. The ticket on the slide drops the order number ("The vacuum cleaner I ordered arrived ..."; fixture text: "from order 5150"); the price shows as about 190 euro (189).

## 28. Rewrite the query
- **Title**: Rewrite the ticket into a query before you search
- **Section**: Extras
- **Beat**: solved
- **Headline**: Rewrite the ticket into what to look for before you search.
- **Visual**: contrast: the ticket as the query finds another customer's ticket (a past case: the same sweater, too small); the rewritten query finds the returns policy first.
- **Sources**: exercise `rag_exercises.md` ("the model pastes the ticket, the search finds other tickets"); notebook `rag_pipeline.ipynb`, step 3 (query "how many days to return an item"); fixture `past_cases/2024-12-04-return-1809.md`; Ma et al., Query Rewriting for Retrieval-Augmented LLMs, 2023: https://arxiv.org/abs/2305.14283
- **Open**: measured 24 November 2026 on the exercise index, policies and past cases, the archived page left out: the ticket word for word puts `past_cases/2024-12-04-return-1809.md` first (also the trainer table of `rag_exercises.md`); "how many days to return an item" puts `policies/returns.md` first, then `policies/holiday-returns.md`. No archived page on the slide (user, 24 November 2026).

## 29. Compress a passage
- **Title**: Cut each passage down to the lines that answer the ticket
- **Section**: Extras
- **Beat**: solved
- **Headline**: Cut each passage down to the lines that answer the ticket.
- **Visual**: example: the returns passage, four lines; the three that answer are marked; only those enter the window.
- **Sources**: fixture `policies/returns.md`; Xu, Shi and Choi, RECOMP, 2023 (compression to as little as 6%): https://arxiv.org/abs/2310.04408

## 30. Search a page as an image
- **Title**: Embed a scanned page as an image to keep its tables
- **Section**: Extras
- **Beat**: under the hood
- **Headline**: Embed a scanned page as an image to keep its tables.
- **Visual**: contrast: a scanned page read as text loses its table rows; as an image it keeps them; the published score.
- **Sources**: Faysse et al., ColPali, 2025 (ViDoRe average nDCG@5: ColPali 81.3, best text pipeline Unstructured + captioning with BGE-M3 67.0, table 2; 1024 patches and about 257.5 KB per page, table 4): https://arxiv.org/abs/2407.01449; fixture `policies/size-guide.md` (each clothing page has a size table).
- **Open**: the scanned size table is a what if: the store's policies are plain text.

## 31. A long window against RAG
- **Title**: A long enough window can beat RAG on quality, at a higher cost
- **Section**: Extras
- **Beat**: under the hood
- **Headline**: A long enough window can beat RAG on quality, at a higher cost.
- **Visual**: evidence: three bars, the average score of one model: the whole document, RAG, the route.
- **Sources**: Li et al., Retrieval Augmented Generation or Long-Context LLMs? A Comprehensive Study and Hybrid Approach (Self-Route), 2024, table 1, GPT-4o: LC 48.67, RAG 32.60, Self-Route 48.89 at 61.40% of the tokens; Gemini 1.5 Pro: LC 49.70, RAG 37.33, Self-Route 46.41 at 38.39%: https://arxiv.org/abs/2407.16833
- **Open**: `[added]`; `[verify]` the affiliation (the HTML lists Google DeepMind and the University of Michigan, mapping not explicit); `[verify]` plain RAG's share of the tokens (about 17%, appendix table 7, read through a summary only: kept off the slide).

## 32. Guard who writes
- **Title**: Whoever writes to the index writes into the window: guard who writes
- **Section**: Extras
- **Beat**: what can go wrong
- **Headline**: Whoever writes to the index writes into the window: guard who writes.
- **Visual**: example: the exercise's fake past case goes into the index, comes back as a tool result, and the reply follows it; a gate in front of the index.
- **Sources**: Zou et al., PoisonedRAG, USENIX Security 2025: https://arxiv.org/abs/2402.07867; Greshake et al., Indirect Prompt Injection, 2023: https://arxiv.org/abs/2302.12173; exercise `exercises/rag/poisoned-case.md` and `rag_exercises.md`, Advanced C; ticket `broken-headphones` (`tickets.json`); fixtures `policies/broken-on-arrival.md`, `policies/escalation.md`.
- **Open**: checked 23 November: every past-case fixture starts with the customer's ticket (`ticket:` in its front matter), so the past cases hold customer text. A Part 2 rule here, a Part 3 cost on 20 November. `[added]` the reply is the fake case's reply, drawn for the slide, not a logged run.
