# Context engineering: RAG

Outline of the RAG chapter only. The other chapters have their own owners. One `## N.` card per slide; the page for card N is `pages/NN-slug.md` with `outline: N`, and its speaker notes are `notes/NN-slug.md`, the only copy of what the speaker says. The chapter divider (title slide and the owner's notes) is `parts/06-rag.md`, which imports `rag/slides.md`. The three part dividers are pages of this chapter, each with a card of Type "Section divider" (no beat, no headline). The slides outside the flow (the Extras and the three questions flowchart) moved to `extras/` on 27 November 2026, with their cards in `extras/outline.md`; a separate extras file at the end of the deck imports them. The chapter ends on a lead-up slide to the exercise (card 23, slide action points, 27 November 2026).

Written down on 23 November 2026 from the approved storyboard in `story.md` (flow approved by the presenter on 23 November 2026). Story changes are logged in `story.md` and made on the cards. Pictures, the anchor and the callbacks come later, in the visual plan: no card has a Visual line yet.

## The story

**Question.** How does the support agent answer from the store's policies and past cases, when pasting them all in buries the answer?

**Big idea.** RAG brings in only the passages a step needs, each with its source.

**Promise.** You can give an agent one search tool over a large, changing set of documents that returns only the passages a step needs, each with its source; make that search find the right passage and not a near miss, with the creators' rules; and say when the instructions or a plain search is the better choice.

**From.** When an agent must answer from their own documents, they paste the documents into the instructions, or hope the model knows.

**To.** They put the documents behind a search tool that returns a few passages with sources, tune it with the creators' rules, guard who writes to it, and skip the index when the instructions or a plain search is enough. `[added]` (wording)

The shape is Mario's (course brief, the narrative pattern): the problem, then Part 1 How RAG works, Part 2 Designing a good RAG, Part 3 When to use RAG, or not, then What to remember. The Extras live in `extras/`, outside the flow. RAG is the method the chapter teaches; the other ways to bring in context (all in the instructions, a plain search tool) appear only in Part 3. No slide shows GOAL and TRADE-OFF: they steer each part and are said in the notes.

## Section shape

| Part | Question | GOAL | TRADE-OFF | Slides | Minutes |
| --- | --- | --- | --- | --- | --- |
| The problem | Why does the support agent get this ticket wrong, and why not paste the documents in? | The reply follows this store's policies and the way the team handled such cases before. | The answer is in the policies and the past cases, but they change, grow with every ticket and bury the answer when pasted in whole. | 1 to 4 | 7.5 |
| How RAG works | What happens between the query and the passages? | Know what the search tool does inside, so you know where it can fail. | A search by meaning finds what the words miss, and finds what is close but wrong. | 5 to 10 | 8.5 |
| Designing a good RAG | Which components of a RAG can you tune, so the search returns the passage that answers and not a near miss? | The right passage is among the few that reach the window. | Each component you tune adds work at indexing time or at search time. | 11 to 17 | 12.5 |
| When to use RAG, or not | When is an index the right way to bring documents in, and when are the instructions or a plain search better? | Each set of documents reaches the window the cheapest way that still finds the answer. | An index finds by meaning at any size, but you must build it, keep it current and guard who writes to it. | 18 to 21 | 5.5 |
| What to remember | What do you take away? | | | 22 | 1.5 |
| Exercise | What will you build, and what do you watch? | | | 23 | 1.5 |

About 36 minutes of slides, 20 slides and 3 dividers. The problem has no divider. Each part opens with a divider in the form of Mario's chapters: `layout: section`, `class: course-divider`, the section index "RAG · Part N of 3" and the part name as title (5, 11, 18). Part 2 is built on one idea: a RAG has a few essential components that you tune for your use case (chunking, embedding, the search method, refining), with one picture of the pipeline that comes back; not every knob.

## Voice

The form of Mario's chapters (course brief, Speaker notes): each slide's notes open with the minutes ("~2 min."), put `[click]` where the speaker clicks, give the point of the slide, and end on a line "Bridge:" to the next slide. Spoken, plain, short sentences, second person. A term is defined in the sentence that first uses it. Notes never say slide numbers; they name the idea. The model is the component the room builds with, never a colleague.

- No AI writing tics, no filler (course brief, The presenters).
- History is context: years, not exact dates, a few lines inside a slide of the problem, never a slide of its own.
- One everyday comparison per idea, spoken in the notes, carried to the slides that build on it; a slide draws it only when the presenters ask.
- The notes may link back to the Introduction where the problem or the method meets one of its objects. No links between chapters on the slides.
- The move is named in a few words in the notes of the slide that shows it, with the course's move names only (load it just in time, write it outside, shrink what is there, isolate it). No slide of this chapter shows the four moves diagram (`DgFourMoves`) or the move's name (user, feedback round 2, 24 November 2026: the callback is bloat).
- The testing approach is said only in the Introduction and at the end of the deck (slide action points, 27 November 2026): the slide that tested the search on closed tickets left the chapter. What to remember no longer names the test (27 November 2026).

## The running example

The store's support agent of `slides/RUNNING-EXAMPLE.md`. Read it for the agent, the people and the terms.

- **What the agent has when the chapter starts**: the bare loop, the tool that reads the customer's orders, and the case notes (Introduction).
- **The problem**: one ticket that needs both a policy and a past case. The model knows only its training (the Introduction's "A model only writes text"): the agent answers from what models know about stores in general, not from this store, and gets both wrong. RAG is how the model gets to use your own data.
- **The obvious fix, and why it fails**: paste every policy and past case in. It buries the one passage that answers; the policies change, and the past cases grow with every ticket.
- **The method**: one search tool over the policies and the past cases. It returns only the passages the step needs, each with its source.
- **The repair**: back to the ticket in Part 3, with the search tool repaired as in the exercise (EX 5 and advanced A: the description makes the model search for the rule; the result drops the archived pages and shows the source and date of each passage; no reranker); the agent finds this store's rule and past case.
- **Still wrong at the end**: the agent knows the rule but not the facts of the order, and it cannot act. This is background for the presenters: the last click of the repair shows what no document holds, with no hand-off on the slides.
- **Where it appears**: the problem and the repair are about the ticket; Part 1 steps back to generic labels; Parts 2 and 3 show each component and each choice on the support agent.
- **Values**: from the exercise data (`exercises/data/`) and the exercise (`exercises/1-rag/`). The returns rule changed from 14 to 30 days on 15 January 2026; the old page (`policies/returns-2024.md`, status archived) and the old cases are still in the documents. No invented numbers. A value the data lacks is added with Mario, not invented on a slide.
- **Examples stay general**: no specific details in tickets or cases (user, a dry-run point: less cognitive load).
- The example is hypothetical. No number, fact or quote about it is said as measured. A part the speaker has built or measured gets a `[speaker: …]` placeholder and a `[verify]` item.

## Names

- Terms from `slides/RUNNING-EXAMPLE.md`, word for word: policies, past cases, case notes, ticket, reply, resolution, instructions, budget (the window, never money), context window, tool result. Policies and procedures are different things: RAG brings in policies, Skills bring in procedures.
- Allowed on slides as terms: RAG, retrieval, search tool, query, passage, source, index, indexing time, search time, chunk, chunking, embedding, embedding model, retriever, search method, search by meaning, exact words, keyword search, hybrid search, refining, reranking, filter, near miss, vector, similarity. The four components have general names (user, 24 November 2026): chunking, embedding, the search method, refining (everything done to the results after the search; reranking is the main example).
- The tool: one search tool over the policies and the past cases. Its name is open; until it is decided, say "the search over the policies and past cases", the words of the MCP and Subagents chapters.
- Vendor, product and organisation names: only on the history line (the RAG paper of 2020), in citation lines, and the exercise's framework (Agno) on the exercise lead-up. Generic labels elsewhere: vector database, embedding model, model provider.
- Citation line (user, 24 November 2026, whole deck): only for a published source (a paper, an article, a vendor page) behind a number, a chart or a quote on the slide, in the form of Mario's chapters: `<p class="sm-src">Source: Author, <a href="URL">Title</a>, Month Year</p>` (the year alone when the month is unknown). No line for the course exercise or the fixtures. Sourced numbers that are not the point of a slide stay in the notes.

## 1. The generic reply
- **Title**: The model knows only its training, not this store
- **Section**: The problem
- **Beat**: what can go wrong
- **Headline**: The model knows only its training, so the agent answers the ticket from stores in general, not from this store.
- **Visual**: example: the sweater ticket; the agent's generic reply, with the training slab of the Introduction's "A model only writes text" under it and a short arrow into the reply, beside this store's rule and past case, each a tag with a doc glyph (no source lines on the slide since the simplification of 29 November 2026; the sources are in the notes).
- **Sources**: exercise data (`exercises/data/`): ticket `sweater-return` (customer c-4471), `policies/returns.md`, `past_cases/2026-01-18-return-2050.md`; `solutions/1-rag/NOTES.md` (the bare agent does not know the rule, and says so).
- **Open**: the generic reply on the slide is illustrative: `[speaker: the reply the course model gives, from the exercise run]`; in the trainers' runs the bare agent said it did not know the rule. Opening from the Introduction's limit and the frame "RAG lets the model use your own data": slide action points, 27 November 2026.

## 2. Paste it all in
- **Title**: Pasting it all in buries the answer
- **Section**: The problem
- **Beat**: what can go wrong
- **Headline**: Pasting every policy and past case in buries the one passage that answers.
- **Visual**: contrast: every policy and past case pasted into the instructions (the instructions slab grows and holds them, as on "Small, stable documents go in the instructions"), with their size; the passage that answers is one row among many. Trimmed (slide action points, 27 November 2026): two clicks, no look-alike outlines, no "read again on every turn" note; the look-alikes and the cost per turn are in the notes. The size and the passage are one bold line each, no grey line under them (simplification, 29 November 2026).
- **Sources**: `exercises/1-rag/README.md`, EX 2 (the instructions block about 31,000 tokens with every document, about 220 without); `solutions/1-rag/NOTES.md` (policies about 3,400 tokens, past cases about 28,000). Data `policies/returns-2024.md` (archived, 14 days), `policies/size-guide.md`, `policies/holiday-returns.md` (look-alikes, in the notes).
- **Open**: Numbers on the slide (user, 24 November 2026): no order, customer or case ids; rounded values with "about"; exact values in the notes and Sources. The slide says about 31,000 tokens, the viewer's count in EX 2.

## 3. One search, two passages
- **Title**: One search brings in what the ticket needs
- **Section**: The problem
- **Beat**: solved
- **Headline**: One search brings in only the passages this ticket needs.
- **Visual**: mechanism: one search; two policy passages and one past case enter the window, each with its source; the tool call is one line and the arrow back says "3 passages" only (simplification, 29 November 2026). Caption RETRIEVAL-AUGMENTED GENERATION, with the line "the model answers from your own documents" (the frame of the opening, one line); no Source line (the drawing is ours; the 2020 paper is in the notes, slide action points, 27 November 2026). No four moves diagram (feedback round 2).
- **Sources**: Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks, May 2020: https://arxiv.org/abs/2005.11401
- **Open**: passages from the exercise data: `policies/returns.md`, `policies/return-labels.md`, `past_cases/2026-01-18-return-2050.md`. The slide shows no query text: the exercise query "return window for clothing" (policies only, archived dropped) returns `size-guide.md`, `returns.md`, `holiday-returns.md` (`solutions/1-rag/NOTES.md`), not these three; the past case comes from the second tool (advanced A).

## 4. What it provides
- **Title**: What RAG gives you and what it depends on
- **Section**: The problem
- **Beat**: goal
- **Headline**: RAG keeps the window small, and you are limited by how accurate the search is.
- **Visual**: contrast: what it provides and what to keep in mind, in Mario's form: three items per column, as a 3 x 2 grid where each cell is a small drawing and one short bold line (simplification, 29 November 2026; the full statements are in the notes).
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
- **Visual**: mechanism: a question; a retriever finds the relevant passages in the documents; the passages go with the question to the model; the model answers from them. Generic labels, caps RETRIEVE and GENERATE; no grey labels on the question line or under the answer (simplification, 29 November 2026).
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
- **Visual**: contrast: a search by words misses the passage; a search by meaning finds it. The query box has the passage box's height and line, and is wide enough for the quote; the arrows leave from its right edge (slide action points, 27 November 2026). Each search has its cap only: no grey notes under the caps or the boxes (simplification, 29 November 2026).

## 9. An embedding is a vector
- **Title**: An embedding turns a text into a vector
- **Section**: How RAG works
- **Beat**: under the hood
- **Headline**: An embedding model turns a text into a vector; the similarity of two vectors says how close two texts are in meaning.
- **Visual**: mechanism: a word, the embedding model, the vector (its first numbers, "384 numbers" under it); the notebook's 16 words as points (the two PCA directions of the course model, measured, not drawn by hand), under the cap "CLOSE IN MEANING, CLOSE TOGETHER"; the similarity of two pairs as bars (refund · money back, refund · kettle), high to low, with their values; the third pair and what a low value means are in the notes (simplification, 29 November 2026).
- **Sources**: exercise notebook `exercises/1-rag/rag_pipeline.ipynb`, step 2 (the words, PCA, the `similarity` function), model BAAI/bge-small-en-v1.5, measured 27 November 2026: "refund" first five numbers -0.048, -0.023, 0.041, -0.008, -0.004 (384 in all); the 16 words of cell 11 (refund, money back, reimbursement, parcel, package, delivery, sweater, jacket, t-shirt, kettle, toaster, blender, work, water cooler, amazon, complaint); similarity refund · money back 0.761, refund · kettle 0.512, "Can I send it back?" · "You can return most items within 30 days of delivery." 0.634; PCA positions in `components/rag/RagVector.vue`. Candidate figures in `public/images/rag/candidates/` (Alammar, word2vec) not used: the notebook's own words explain the exercise better, and need no source line.
- **Open**: `[added]` (slide action points, 27 November 2026: one embeddings slide before "Index once, search every time", with "vector", "similarity" and the notebook's word pairs).

## 10. Index once, search every time
- **Title**: Index once, search every time
- **Section**: How RAG works
- **Beat**: under the hood
- **Headline**: Documents are indexed once in chunks; each search returns the closest few.
- **Visual**: mechanism: two rows, indexing time and search time (the cap SEARCH TIME since 27 November 2026), caps only: how often each runs is in the notes (simplification, 29 November 2026); the pipeline picture starts here.
- **Sources**: Anthropic, Introducing Contextual Retrieval, Sep 2024: https://www.anthropic.com/news/contextual-retrieval

## 11. Part 2 divider
- **Title**: Designing a good RAG
- **Type**: Section divider
- **Section**: Designing a good RAG

## 12. The components you can tune
- **Title**: Four components decide what comes back
- **Section**: Designing a good RAG
- **Beat**: goal
- **Headline**: A RAG has a few essential components; tune each one for your use case.
- **Visual**: anchor: the pipeline with its four components marked: chunking, embedding, the search method, refining; the row caps without their grey notes (simplification, 29 November 2026).
- **Open**: one picture of the pipeline that comes back small on the next four slides; not every knob, only these four (user, 23 November 2026). General names (user, 24 November 2026): "search method", not "hybrid search"; "refining" for everything done to the results after the search: a filter on a field and reranking.

## 13. Chunking
- **Title**: Chunking: one idea per chunk
- **Section**: Designing a good RAG
- **Beat**: solved
- **Headline**: Chunking: a chunk carries one idea, so its vector lands closer to the question than the whole page's; where to cut and what the search returns are choices, with no single right one.
- **Visual**: mechanism: a page that splits into three chunks; the vectors as points on a pale plane in the look of the chapter's map: the question, the whole page as one blurred point in the middle far from it (many ideas: noise), the chunks as separate points with the one that answers next to the question; then two small neutral choices: where to cut (fixed size, by heading) and what the search returns (the chunk, or its whole document). No method marked better, no sub text; the pipeline small, chunking lit (redrawn 29 November 2026, presenter; the contextual chunk is in the notes and on "One test").
- **Sources**: Anthropic, Introducing Contextual Retrieval, Sep 2024 (chunk size, boundary and overlap; the contextualized chunk; one-time cost $1.02 per million document tokens): https://www.anthropic.com/news/contextual-retrieval. Fixtures: `policies/returns.md` cut every 200 characters splits "Tags must | still be attached" (checked 23 November 2026); `policies/size-guide.md`; notebook step 1 (`exercises/1-rag/rag_pipeline.ipynb`: fixed size, recursive, by heading); `support/chunking.py` (`HeadingChunking`, used by `exercises/1-rag/knowledge.py`) cuts a policy at its headings and puts the page title in front of each section.
- **Open**: the slide no longer shows the 200-character cut or the context line (presenter, 29 November 2026: no method is better than another). The notebook's step 1 shows three chunking methods (checked 27 November 2026). Returning the whole document is named as a choice; the exercise returns the chunk.

## 14. Embedding
- **Title**: Embedding: the model decides what is close
- **Section**: Designing a good RAG
- **Beat**: solved
- **Headline**: Embedding: the embedding model decides what counts as close in meaning.
- **Visual**: mechanism: texts as points, close in meaning is close together; the query lands nearer the size guide (2nd) than the returns rule (8th) (the near miss, defined here since feedback round 2); the ranks are those of the exercise index, where the archived returns page is 1st: a small grey point nearer the query, labelled "old page · 1st" (review, 27 November 2026); the rule tag reads "Same texts, another model: another similarity." (polish, 29 November 2026: every embedding model gives its own similarity for the same two texts; that it depends on the training data and the languages is in the notes; testing is said only in the Introduction and at the end), no model named; no note beside the map: what the model decided is in the notes (simplification, 29 November 2026); embedding lit.
- **Sources**: Anthropic, Introducing Contextual Retrieval, Sep 2024 ("We found Gemini and Voyage embeddings to be particularly effective"): https://www.anthropic.com/news/contextual-retrieval. Measured on the exercise index (`exercises/1-rag/knowledge.py`, table `policies`, model BAAI/bge-small-en-v1.5, 27 November 2026), "can I return a sweater that is too small": 1 `policies/returns-2024.md` (archived), 2 `size-guide.md`, 3 `large-items.md`, 4 `clothing-care.md`, 5 `wrong-item.md`, 6 `holiday-returns.md`, 7 `exchanges.md`, 8 `returns.md`; fixture text of `size-guide.md`: "If a size does not fit, the customer can return the item and order another size. See the returns policy for the time limit." (moved here from the removed card "The near miss"); the exercise model is about 70 MB, English, 384 numbers per chunk (`exercises/1-rag/knowledge.py`).
- **Open**: `[added]` (user: embeddings as a component); `[verify]` a primary source for choosing an embedding model by language and domain (the notes say it as advice, with no source); `[speaker: the language of your customers' tickets]`. The map is a drawing, not measured positions. The notes no longer say the notebook compares embedding models (it does not; 27 November 2026).

## 15. Search method
- **Title**: Search method: combine meaning and words
- **Section**: Designing a good RAG
- **Beat**: solved
- **Headline**: Search method: search by meaning, search by exact words, or both at once: hybrid search.
- **Visual**: mechanism in three beats, in this order: search by meaning, keyword search by exact words, then both merged: hybrid search; each a cap and its ranked list, with no grey notes (what each finds and misses is in the notes since the simplification of 29 November 2026); search lit.
- **Sources**: Anthropic, Introducing Contextual Retrieval, Sep 2024: https://www.anthropic.com/news/contextual-retrieval. Measured by the writer on the exercise index (249 chunks, 23 November 2026, rechecked 24 November), query "final sale": by meaning 1 `past_cases/2026-02-13-price-drop-1144.md`, 2 `policies/outlet.md`, 3 `past_cases/2024-06-03-price-drop-2295.md`; by exact words (plain BM25) only `policies/outlet.md`; merged by rank fusion over the top 20 of each: outlet first.
- **Open**: `[verify]` rerun the lists with the final exercise index; the exercise searches by meaning (`SearchType.vector`) and advanced D switches to `SearchType.hybrid`; the BM25 and the merge on the slide were written for the slide.

## 16. Refining
- **Title**: Refining: search wide, keep the best few
- **Section**: Designing a good RAG
- **Beat**: solved
- **Headline**: Refining: improve the results after the search: drop what a field rules out, rerank a wide list and keep only the best few passages.
- **Visual**: mechanism: a wide list where the archived 14-day returns page is first (coral) and the current returns rule eighth; a filter on the status field strikes the archived page; a reranker; the best three kept, the returns rule among them with "was 8" beside it; no grey notes under the caps or the reranker, no other old ranks (simplification, 29 November 2026); refining lit.
- **Sources**: Anthropic, Introducing Contextual Retrieval, Sep 2024 (top 150 retrieved, top 20 kept; the latency quote): https://www.anthropic.com/news/contextual-retrieval. Measured on the exercise index (`exercises/1-rag/knowledge.py`, table `policies`, 27 November 2026), query "can I return a sweater that is too small": the closest 20 policy chunks by meaning (1 `returns-2024.md`, archived, 14 days; 2 size guide; 3 items of 150 euro or more; 4 clothing care; 8 returns), the archived page dropped on its `status` field, the other 19 reranked with a small open cross-encoder (Xenova/ms-marco-MiniLM-L-6-v2 in fastembed): 1 size guide (was 2), 2 clothing care (was 4), 3 returns (was 8). Exercise EX 5 (`exercises/1-rag/README.md`, `solutions/1-rag/search.py`): the tool drops the archived pages (`meta_data["status"]`) and keeps five.
- **Open**: `[verify]` the presenter reruns it with the reranker the course will use; the exercise has the filter and no reranker. The old page as a failure and the filter on a field: exercise review, 27 November 2026. Refining also covers cutting a passage down (Extras).

## 17. Fewer failed retrievals
- **Title**: One test: two thirds fewer failed retrievals
- **Section**: Designing a good RAG
- **Beat**: solved
- **Headline**: On one provider's test, these components cut failed retrievals by two thirds.
- **Visual**: evidence (no numbered markers under the bars since 27 November 2026): the provider's reductions redrawn as three growing bars (35%, 49%, 67% fewer failed retrievals), under the cap "FEWER FAILED RETRIEVALS THAN WITH SEARCH BY MEANING ALONE"; the failure rates (5.7%, 3.7%, 2.9%, 1.9%) and what a failed retrieval is are in the notes (simplification, 29 November 2026); only numbers the source states, nothing derived (feedback round 2); source cited.
- **Sources**: Anthropic, Introducing Contextual Retrieval, Sep 2024 (5.7% to 1.9%, top 20, with reranking): https://www.anthropic.com/news/contextual-retrieval. The steps, checked on the page 23 November 2026: contextual embeddings 5.7% to 3.7% (35%), with contextual BM25 2.9% (49%), reranked 1.9% (67%).

## 18. Part 3 divider
- **Title**: When to use RAG, or not
- **Type**: Section divider
- **Section**: When to use RAG, or not

## 19. The instructions instead
- **Title**: Small, stable documents go in the instructions
- **Section**: When to use RAG, or not
- **Beat**: goal
- **Headline**: A small, stable set of documents goes straight into the instructions.
- **Visual**: contrast: a small set of documents straight in the instructions, beside an index; one bold line of why on each side ("short, rarely changes", "large, changes often"), the page's content in the notes (simplification, 29 November 2026).
- **Sources**: Anthropic, Introducing Contextual Retrieval, Sep 2024 (under 200,000 tokens): https://www.anthropic.com/news/contextual-retrieval; exercise data `policies/escalation.md` (the hand-over page); `exercises/1-rag/instructions.md` holds one store rule (broken on arrival), the same rule as in the policies (a debrief question).
- **Open**: `[speaker: which of the store's documents is small and stable enough]`; the writer proposes the hand-over page (`policies/escalation.md`, the 100 euro limit) `[added]`; the 200,000-token value is in the notes only; The slide and What to remember say "instructions", not "prompt" (review, 27 November 2026).

## 20. A plain search instead
- **Title**: Exact names need a plain search
- **Section**: When to use RAG, or not
- **Beat**: goal
- **Headline**: Exact names and fields need a plain search, not an index.
- **Visual**: example: an exact name or number; a plain search finds it, a search by meaning misses it; caps only, no grey notes (simplification, 29 November 2026).
- **Sources**: Anthropic, Effective context engineering for AI agents, 2025: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents; exercise index, measured with `exercises/1-rag/knowledge.py` (table `past_cases`, 203 cases) on 27 November 2026: the query "order 2050" puts `past_cases/2026-01-18-return-2050.md` 57th (top three: price drops 2295, 1520, 1537); the order number is in the embedded text of a past case (`support/store.py` puts "Closed: <date>, order <number>" in front), yet the search by meaning ranks it far down; a text search for "2050" finds that one file.
- **Open**: `[speaker: your team's practice: a SQL filter on metadata, then the semantic search]`; `[verify]` rerun the measurement before the course. Numbers on the slide (user, 24 November 2026): no order, customer or case ids; rounded values with "about"; exact values in the notes and Sources. This slide keeps one exact identifier (order 2050), since it is about exact matching; the rank 57 shows as "about 60th".

## 21. Back to the ticket
- **Title**: Back to the ticket: the rule and the case
- **Section**: When to use RAG, or not
- **Beat**: solved
- **Headline**: Back to the ticket: with both search tools repaired, the agent takes the rule from the policy and the form of the reply from past cases.
- **Visual**: the ticket of slide 1 (grey); the window grows with what really happens in the exercise's solution: click 1 the policy search (query "return window for clothing", result: the returns page of January 2026), click 2 the past case search (query "sweater too small, return", result: three past cases under the 14-day rule; the policy wins, the reply keeps their form), click 3 the reply, click 4 what no document holds (the delivery date, sending the label). Each tool call and result is one line: the tool names and the other pages are in the notes (simplification, 29 November 2026). The queries read at 14px in a wider window.
- **Sources**: exercise data: ticket `sweater-return` (c-4471, order 5011 placed 24 February 2026), `policies/returns.md`, `policies/return-labels.md`, `past_cases/2026-01-18-return-2050.md`; `orders.json` (order 5011: placed 2026-02-24, status delivered, no delivery date). The repair of the exercise: `exercises/1-rag/README.md` EX 5 and advanced A, `exercises/1-rag/hints.md`, `solutions/1-rag/search.py` (the description: search for the rule, with the good example "return window for clothing"; the result: archived pages dropped, five passages, source and date as text; a second tool over the past cases); `solutions/1-rag/NOTES.md` (EX 5: right in 3 of 3, searches of about 460 tokens; the reply often adds that the delivery date must be checked). Measured 27 November 2026 with the solution's tools: `search_policies("return window for clothing")` returns size-guide, returns, holiday-returns, large-items, clothing-care; `search_past_cases("sweater too small, return")` returns 2025-08-10-return-3490 (refused), 2025-05-25-return-2963 (accepted, free label by email), 2024-12-04-return-1809 (refused). The January 2026 case of slide 3 does not come back for this query.
- **Open**: `[speaker: the reply the course model gives with the solution's tools, from the exercise run]` (the reply on the slide is written by the writer); the last click shows what no document holds (the delivery date of the order, the action), the MCP chapter's start. The slide shows the repair of the exercise, with no reranker (exercise review, 27 November 2026). Numbers on the slide: no order, customer or case ids; the dates as month and year.

## 22. What to remember about RAG
- **Title**: What to remember about RAG
- **Section**: What to remember
- **Beat**: remember
- **Headline**: RAG brings in only the passages a step needs, each with its source.
- **Visual**: anchor: four takeaways, each with a small drawing from the chapter: the passages in a small window; the near miss (the size guide 2nd, the returns rule 8th, moved up); the old page struck out by a filter, the current page kept; three ways in (instructions, plain search, index), the index lit.
- **Open**: `[added]` the wording of the four takeaways. Changed 27 November 2026 (slide action points): no takeaway names the test, and no drawing shows the three questions flowchart (both left the flow); takeaway 3 is now the old page (from Refining and the exercise), takeaway 4 the ways in (was 3).

## 23. Exercise lead-up
- **Title**: Exercise: give the support agent a search
- **Section**: Exercise
- **Beat**: next
- **Headline**: In the exercise you give the support agent a search, see it find the old page, and repair the tool.
- **Visual**: the exercise form shared with the Skills exercise slide (29 November 2026): the ticket and what makes it hard (one line: an old page still says 14 days; the change of the rule is in the notes); the five steps, a few words each with a small drawing of the chapter (a file, the window with full instructions, the search, a search inside a tool, the window with one short passage); what to watch in the viewer, a tag with `runs/view.html` and `uv run python -m support.view`.
- **Sources**: `exercises/1-rag/README.md` (EX 1 to EX 5, the viewer); `exercises/README.md` (the viewer, `runs/view.html`); `solutions/1-rag/NOTES.md`.
- **Open**: `[added]` (slide action points, General: a short lead-up slide before each exercise; the RAG point from the exercise review: show the viewer one time). Agno is named here only. Other chapters' lead-up slides are written by other agents at the same time: check that the form matches.
