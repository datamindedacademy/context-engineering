# Context engineering: RAG

Outline of the RAG chapter only. The other chapters have their own owners. One `## N.` card per slide; the page for card N is `pages/NN-slug.md` with `outline: N`, and its speaker notes are `notes/NN-slug.md`, the only copy of what the speaker says. The chapter divider (title slide and the owner's notes) is `parts/06-rag.md`, which imports `rag/slides.md`. The three part dividers are pages of this chapter, each with a card of Type "Section divider" (no beat, no headline). The slides outside the flow (the Extras and the three questions flowchart) moved to `extras/` on 27 November 2026, with their cards in `extras/outline.md`; a separate extras file at the end of the deck imports them. The chapter ends on two lead-up slides to the exercise: the notebook (card 27, 30 November 2026) and the exercise (card 28, slide action points, 27 November 2026).

Written down on 23 November 2026 from the approved storyboard in `story.md` (flow approved by the presenter on 23 November 2026). Story changes are logged in `story.md` and made on the cards. Pictures, the anchor and the callbacks come later, in the visual plan: no card has a Visual line yet.

## The story

**Question.** How does the support agent answer from the store's policies and past cases, when pasting them all in buries the answer?

**Big idea.** RAG brings in only the passages a step needs, each with its source.

**Promise.** You can give an agent one search tool over your domain documents that returns only the passages a step needs, each with its source; make that search find the right passage and not a near miss, with the creators' rules; and say when the instructions or a plain search is the better choice.

**From.** When an agent must answer from their own documents, they paste the documents into the instructions, or hope the model knows.

**To.** They put the documents behind a search tool that returns a few passages with sources, tune it with the creators' rules, guard who writes to it, and skip the index when the instructions or a plain search is enough. `[added]` (wording)

The shape is Mario's (course brief, the narrative pattern): the problem, then Part 1 How RAG works, Part 2 Designing a good RAG, Part 3 When to use RAG, or not, then What to remember. The Extras live in `extras/`, outside the flow. RAG is the method the chapter teaches; the other ways to bring in context (all in the instructions, a plain search tool) appear only in Part 3. No slide shows GOAL and TRADE-OFF: they steer each part and are said in the notes.

## Section shape

| Part | Question | GOAL | TRADE-OFF | Slides | Minutes |
| --- | --- | --- | --- | --- | --- |
| The problem | Why does the support agent get this ticket wrong, and why not paste the documents in? | The reply follows this store's policies and the way the team handled such cases before. | The answer is in the policies and the past cases, but they change, grow with every ticket and bury the answer when pasted in whole. | 1 to 6 | 10.5 |
| How RAG works | What happens between the query and the passages? | Know what the search tool does inside, so you know where it can fail. | A search by meaning finds what the words miss, and finds what is close but wrong. | 7 to 14 | 12 |
| Designing a good RAG | Which components of a RAG can you tune, so the search returns the passage that answers and not a near miss? | The right passage is among the few that reach the window. | Each component you tune adds work at indexing time or at search time. | 15 to 21 | 12.5 |
| When to use RAG, or not | When is an index the right way to bring documents in, and when are the instructions or a plain search better? | Each set of documents reaches the window the cheapest way that still finds the answer. | An index finds by meaning at any size, but you must build it, keep it current and guard who writes to it. | 22 to 25 | 5.5 |
| What to remember | What do you take away? | | | 26 | 1.5 |
| Exercise | What will you build, and what do you watch? | | | 27 to 28 | 2.5 |

About 44.5 minutes of slides, 25 slides and 3 dividers (30 November 2026: two opening slides, two more embedding slides and a notebook slide were added; the tool slide moved to the end of Part 1). The problem has no divider. Each part opens with a divider in the form of Mario's chapters: `layout: section`, `class: course-divider`, the section index "RAG · Part N of 3" and the part name as title (7, 15, 22). Part 2 is built on one idea: a RAG has a few essential components that you tune for your use case (chunking, embedding, the search method, refining), with one picture of the pipeline that comes back; not every knob.

## Voice

The form of Mario's chapters (course brief, Speaker notes): each slide's notes open with the minutes ("~2 min."), put `[click]` where the speaker clicks, give the point of the slide, and end on a line "Bridge:" to the next slide. Spoken, plain, short sentences, second person. A term is defined in the sentence that first uses it. Notes never say slide numbers; they name the idea. The model is the component the room builds with, never a colleague.

- No AI writing tics, no filler (course brief, The presenters).
- History is context: years, not exact dates, a few lines inside a slide of the problem, never a slide of its own.
- One everyday comparison per idea, spoken in the notes, carried to the slides that build on it; a slide draws it only when the presenters ask.
- The notes may link back to the Introduction where the problem or the method meets one of its objects. No links between chapters on the slides.
- The method is named in a few words in the notes of the slide that shows it, with the course's method names only (load it just in time, write it outside, shrink what is there, isolate it). No slide of this chapter shows the four methods diagram (`DgFourMoves`) or the method's name (user, feedback round 2, 24 November 2026: the callback is bloat).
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
- Allowed on slides as terms: Retrieval Augmented Generation (RAG) (the full name, written this way, on the chapter divider and the slide that names it; presenter, 30 November 2026), RAG, retrieval, search tool, query, passage, source, index, indexing time, search time, chunk, chunking, embedding, embedding model, retriever, search method, search by meaning, exact words, keyword search, hybrid search, refining, reranking, filter, near miss, vector, similarity. The four components have general names (user, 24 November 2026): chunking, embedding, the search method, refining (everything done to the results after the search; reranking is the main example).
- The tool: one search tool over the policies and the past cases. Its name is open; until it is decided, say "the search over the policies and past cases", the words of the MCP and Subagents chapters.
- Vendor, product and organisation names: only on the history line (the RAG paper of 2020), in citation lines, and the exercise's framework (Agno) on the exercise lead-up. Generic labels elsewhere: vector database, embedding model, model provider.
- Citation line (user, 24 November 2026, whole deck; 30 November 2026: only where the slide shows an image, data or a number from that source): only for a published source (a paper, an article, a vendor page) behind a number, a chart or a quote on the slide, in the form of Mario's chapters: `<p class="sm-src">Source: Author, <a href="URL">Title</a>, Month Year</p>` (the year alone when the month is unknown). No line for the course exercise or the fixtures. Sourced numbers that are not the point of a slide stay in the notes.

## 1. The training cutoff
- **Title**: Every model stops learning at its training cutoff
- **Section**: The problem
- **Beat**: what can go wrong
- **Headline**: A model knows nothing after its training cutoff, and nothing that was never public: your documents.
- **Visual**: evidence: a timeline of nine well-known models, one row each: a filled dot at the training cutoff, a hollow dot at the release, a line between; click 1 one row's gap named (released 10 months after its cutoff); click 2 a tag: your own documents are not in the training data of any model. Our own drawing from the providers' dates (a published chart exists, gradually.ai, labelled CC BY 4.0 on its figures, but it needs a manual export and shows 2026 only).
- **Sources**: the providers' model pages, read 30 November 2026: OpenAI (developers.openai.com/api/docs/models: gpt-4o, gpt-5, gpt-5.5, gpt-6.2-sol; release dates from its changelog), Anthropic (anthropic.com/transparency; platform.claude.com/docs/en/models: opus-4-5, opus-5-5), Google (aistudio.google.com/docs/models/gemini-2.5-pro; deepmind.google/models/model-cards/gemini-4-carbon). The exact dates are in the notes.
- **Open**: `[added]` (presenter, 30 November 2026: motivate "an LLM only knows its training data" with pictures: a graph of models and their cutoff dates). Model names are on this slide by the presenter's request, an exception to the rule on product names. `[verify]` read the dates again before the course.

## 2. A real incident
- **Title**: An airline had to pay for a wrong answer from its chatbot
- **Section**: The problem
- **Beat**: what can go wrong
- **Headline**: An answer that sounds right and is not the company's rule is the company's problem.
- **Visual**: evidence: a screenshot of a news headline (The Guardian, 16 February 2024), cropped to the headline and subheading, in the evidence card (SkillScreenshot); no clicks and no line under it (plain-text pass, 30 November 2026: the line repeated the title).
- **Sources**: The Guardian, Air Canada ordered to pay customer who was misled by airline's chatbot, Feb 2024: https://www.theguardian.com/world/2024/feb/16/air-canada-chatbot-lawsuit; Ars Technica, Feb 2024: https://arstechnica.com/tech-policy/2024/02/air-canada-must-honor-refund-policy-invented-by-airlines-chatbot/. The decision: Moffatt v. Air Canada, 2024 BCCRT 149 (not read directly: CanLII and the tribunal site blocked automated reading).
- **Open**: `[added]` (presenter, 30 November 2026: a real incident, the Air Canada chatbot). Nothing is known about how the chatbot was built: the notes do not say that it had no retrieval or that RAG would have prevented it. `[verify]` the decision on CanLII. The screenshot is a copyrighted news page, shown as a cropped headline with a source line.

## 3. The generic reply
- **Title**: An LLM only knows about its training data
- **Section**: The problem
- **Beat**: what can go wrong
- **Headline**: (third slide since 30 November 2026, after the cutoff dates and the real incident: the same limit on our own agent) The model knows only its training, so the agent answers the ticket from stores in general, not from this store.
- **Visual**: example: the sweater ticket, the support agent and the context window (instructions, tool list, ticket); click 1 the reply drops into the window and its words show on the right: a promise that costs the store money, as in the airline's case (a refund of the sweater and the shipping, and a free pickup at home); click 2 the store's policy under its cap, the first rule as a tag with a doc glyph (shipping is not refunded), and the reply turns coral; click 3 the second rule (no pickup at home). Reworked 30 November 2026 (presenter): no training slab, no dates, the cap reads "the store's policy". The return itself is allowed (22 days, inside the 30 days), so the wrong parts of the promise are the two that cost money; the 30-day rule is not on this slide.
- **Sources**: exercise data (`exercises/data/`): ticket `sweater-return` (customer c-4471), `orders.json` (order 5011, placed 24 February 2026; today is 18 March 2026), `policies/returns.md`, `policies/return-labels.md`; `solutions/1-rag/NOTES.md` (the bare agent does not know the rule, and says so).
- **Open**: the generic reply on the slide is illustrative: `[speaker: the reply the course model gives, from the exercise run]`; in the trainers' runs the bare agent said it did not know the rule. Opening from the Introduction's limit and the frame "RAG lets the model use your own data": slide action points, 27 November 2026.

## 4. Paste it all in
- **Title**: With every document in the window, the answer is hard to find
- **Section**: The problem
- **Beat**: what can go wrong
- **Headline**: Pasting every policy and past case in buries the one passage that answers.
- **Visual**: contrast: every policy and past case pasted into the instructions (the instructions slab grows and holds them, as on "Instructions hold the job, a search the domain"), with their size; the passage that answers is one row among many. Trimmed (slide action points, 27 November 2026): two clicks, no look-alike outlines, no "read again on every turn" note; the look-alikes and the cost per turn are in the notes. The size and the passage are one bold line each, no grey line under them (simplification, 29 November 2026).
- **Sources**: `exercises/1-rag/README.md`, EX 2 (the instructions block about 31,000 tokens with every document, about 220 without); `solutions/1-rag/NOTES.md` (policies about 3,400 tokens, past cases about 28,000). Data `policies/returns-2024.md` (archived, 14 days), `policies/size-guide.md`, `policies/holiday-returns.md` (look-alikes, in the notes).
- **Open**: Numbers on the slide (user, 24 November 2026): no order, customer or case ids; rounded values with "about"; exact values in the notes and Sources. The slide says about 31,000 tokens, the viewer's count in EX 2.

## 5. One search, two passages
- **Title**: Retrieval Augmented Generation (RAG): the agent searches your documents
- **Section**: The problem
- **Beat**: solved
- **Headline**: One search brings in only the passages this ticket needs.
- **Visual**: mechanism: one search; two policy passages and one past case enter the window, each with its source; the tool call is one line and the arrow back says "3 passages" only (simplification, 29 November 2026). Caption RETRIEVAL AUGMENTED GENERATION (RAG), with the line "the model answers from your own documents" (the frame of the opening, one line); no Source line (the drawing is ours; the 2020 paper is in the notes, slide action points, 27 November 2026). No four methods diagram (feedback round 2).
- **Sources**: Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks, May 2020: https://arxiv.org/abs/2005.11401
- **Open**: passages from the exercise data: `policies/returns.md`, `policies/return-labels.md`, `past_cases/2026-01-18-return-2050.md`. The slide shows no query text: the exercise query "return window for clothing" (policies only, archived dropped) returns `size-guide.md`, `returns.md`, `holiday-returns.md` (`solutions/1-rag/NOTES.md`), not these three; the past case comes from the second tool (advanced A).

## 6. What it provides
- **Title**: What RAG gives you and what it depends on
- **Section**: The problem
- **Beat**: goal
- **Headline**: RAG keeps the window small, and you are limited by how accurate the search is.
- **Visual**: contrast: what it provides and what to keep in mind, in Mario's form: three items per column, as a 3 x 2 grid where each cell is a small drawing and one short bold line (simplification, 29 November 2026; the full statements are in the notes).
- **Open**: Reworded 30 November 2026 (presenter: the slide is the pros and cons; "the index must follow the documents" was unclear, and the third point must name data poisoning): only the passages the question needs; a source for every passage; documents grow, the window stays small; the search must find the right passage; changed documents must be indexed again; data poisoning: a false document gets retrieved. `[added]` the third point to keep in mind (whoever writes to the index reaches the window).

## 7. Part 1 divider
- **Title**: How RAG works
- **Type**: Section divider
- **Section**: How RAG works

## 8. Retrieve, then generate
- **Title**: RAG retrieves first, then generates the answer
- **Section**: How RAG works
- **Beat**: under the hood
- **Headline**: Classic RAG: a retriever finds the passages that match the question, and the model answers from them.
- **Visual**: mechanism: a question; a retriever finds the relevant passages in the documents; the passages go with the question to the model; the model answers from them. Generic labels, caps RETRIEVE and GENERATE; no grey labels on the question line or under the answer (simplification, 29 November 2026).
- **Sources**: Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks, May 2020 (a retriever over Wikipedia, then a generator): https://arxiv.org/abs/2005.11401
- **Open**: `[added]` (user, 24 November 2026: one slide on the classic idea before the tool).

## 9. A keyword search misses the answer
- **Title**: A keyword search misses the answer when the words differ
- **Section**: How RAG works
- **Beat**: under the hood
- **Headline**: A search by exact words returns a page that shares a word and misses the page that answers with other words; a search by meaning finds it.
- **Visual**: contrast: one question on the left; two passages on the right, the backorders line (it shares the word "back") and the returns rule (no shared word). Click 1 the search by exact words: the shared word bold and coral, the arrow to the wrong page, the counts of shared words; click 2 the search by meaning: a violet arrow to the returns rule.
- **Sources**: `exercises/data/policies/returns.md`, `backorders.md`. Measured 30 November 2026 with the notebook's `similarity` function (BAAI/bge-small-en-v1.5), "How long do I have to send an item back?": the returns rule 0.784, the backorders line 0.738 (in the notes).
- **Open**: Reworked 30 November 2026 (presenter: the slide had no clear point): it now opens the four embedding slides by showing why exact words are not enough. The question is the one of card 12.

## 10. A text becomes a vector
- **Title**: An embedding turns a text into a vector
- **Section**: How RAG works
- **Beat**: under the hood
- **Headline**: An embedding model turns a text into a vector of 384 numbers; squeezed into two numbers, the text is a point on a plot.
- **Visual**: mechanism: the word "refund", the embedding model, its real vector (the first six numbers, "384 numbers"); click 1 the two numbers for the plot (x, y) and the word as one point on a plot with an x and a y axis and tick values, with dashed lines to both axes; click 2 "money back" lands next to it and "kettle" far away, each with its two numbers.
- **Sources**: exercise notebook `exercises/1-rag/rag_pipeline.ipynb`, step 2, model BAAI/bge-small-en-v1.5: "refund" first six numbers -0.048, -0.023, 0.041, -0.008, -0.004, -0.031 (384 in all, measured 30 November 2026); the notebook's PCA over its 16 words (measured 27 November 2026): refund -0.362, 0.242; money back -0.303, 0.258; kettle 0.305, 0.152.
- **Open**: Presenter, 30 November 2026: show the x and y axis, and for a word the actual vector. The plot (`RagPlot`) is shared with card 11.

## 11. Similar meaning, close vectors
- **Title**: Texts with a similar meaning have similar vectors
- **Section**: How RAG works
- **Beat**: under the hood
- **Headline**: Words with a similar meaning land close together, and the similarity of two vectors is one number.
- **Visual**: evidence: the notebook's 16 words on the plot of card 10 (measured positions); click 1 a line between "refund" and "money back" and their similarity as a bar, 0.76; click 2 a dashed line between "refund" and "kettle", 0.51.
- **Sources**: the notebook's PCA and `similarity` function (step 2), model BAAI/bge-small-en-v1.5, measured 27 November 2026: 0.761, 0.512; PCA positions in `components/rag/RagVectorMap.vue`.
- **Open**: `[added]` (presenter, 30 November 2026: embeddings are important enough for one more slide).

## 12. The search by meaning
- **Title**: A search by meaning returns the most similar chunks
- **Section**: How RAG works
- **Beat**: under the hood
- **Headline**: The search embeds the question, computes its similarity with every chunk, and returns the most similar.
- **Visual**: mechanism, as a journey: the question; click 1 the embedding model and the question's vector; click 2 a stack of five chunks, each with its similarity as a bar and a value, high to low; click 3 the first row violet: the search returns it.
- **Sources**: the notebook's `similarity` function, model BAAI/bge-small-en-v1.5, measured 30 November 2026, "How long do I have to send an item back?" (first numbers -0.052, -0.011, 0.074): "You can return most items within 30 days of delivery." 0.784; "Items on backorder ship when they are back in stock." 0.738; "Support creates a return label for the order." 0.680; "A tracking link is sent when the carrier picks up the parcel." 0.659; "Every product has a 2-year legal warranty from the delivery date." 0.547. Nine policy sentences were measured; the rule was first of the nine.
- **Open**: Presenter, 30 November 2026: show the journey, the question, its embedding, a stack of similarities. The question changed from "Can I send it back?", for which the rule was 4th of the nine sentences.

## 13. Index once, search every time
- **Title**: Documents are indexed once, then searched on every question
- **Section**: How RAG works
- **Beat**: under the hood
- **Headline**: Documents are indexed once in chunks; each search returns the closest few.
- **Visual**: mechanism: two rows, indexing time and search time (the cap SEARCH TIME since 27 November 2026), caps only: how often each runs is in the notes (simplification, 29 November 2026); the pipeline picture starts here.
- **Sources**: Anthropic, Introducing Contextual Retrieval, Sep 2024: https://www.anthropic.com/news/contextual-retrieval

## 14. Just a tool
- **Title**: For an agent, RAG is a search tool
- **Section**: How RAG works
- **Beat**: under the hood
- **Headline**: In an agent, retrieval sits behind a tool: the model writes the query and sees only the passages.
- **Visual**: (moved to the end of Part 1 on 30 November 2026, after the pipeline: the room sees how the search works, then that an agent calls it as a tool) mechanism: the search tool in the tool list; a query goes out, passages with sources come into the window; how the search works stays inside the tool.
- **Sources**: Anthropic, Building effective agents: https://www.anthropic.com/engineering/building-effective-agents; Anthropic, Effective context engineering for AI agents: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- **Open**: `[verify]` the dates of the two Anthropic posts.

## 15. Part 2 divider
- **Title**: Designing a good RAG
- **Type**: Section divider
- **Section**: Designing a good RAG

## 16. The components you can tune
- **Title**: You can tune four components of RAG
- **Section**: Designing a good RAG
- **Beat**: goal
- **Headline**: A RAG has a few essential components; tune each one for your use case.
- **Visual**: anchor: the pipeline with its four components marked: chunking, embedding, the search method, refining; the row caps without their grey notes (simplification, 29 November 2026).
- **Open**: one picture of the pipeline that comes back small on the next four slides; not every knob, only these four (user, 23 November 2026). General names (user, 24 November 2026): "search method", not "hybrid search"; "refining" for everything done to the results after the search: a filter on a field and reranking.

## 17. Chunking
- **Title**: Chunking: each chunk holds one idea
- **Section**: Designing a good RAG
- **Beat**: solved
- **Headline**: Chunking: a chunk carries one idea, so its vector lands closer to the question than the whole page's; where to cut and what the search returns are choices, with no single right one.
- **Visual**: mechanism: a page that splits into three chunks; the vectors as points on a pale plane in the look of the chapter's map: the question, the whole page as one blurred point in the middle far from it (many ideas: noise), the chunks as separate points with the one that answers next to the question; then two small neutral choices: where to cut (fixed size, by heading) and what the search returns (the chunk, or its whole document). No method marked better, no sub text; the pipeline small, chunking lit (redrawn 29 November 2026, presenter; the contextual chunk is in the notes and on "One test").
- **Sources**: Anthropic, Introducing Contextual Retrieval, Sep 2024 (chunk size, boundary and overlap; the contextualized chunk; one-time cost $1.02 per million document tokens): https://www.anthropic.com/news/contextual-retrieval. Fixtures: `policies/returns.md` cut every 200 characters splits "Tags must | still be attached" (checked 23 November 2026); `policies/size-guide.md`; notebook step 1 (`exercises/1-rag/rag_pipeline.ipynb`: fixed size, recursive, by heading); `support/chunking.py` (`HeadingChunking`, used by `exercises/1-rag/knowledge.py`) cuts a policy at its headings and puts the page title in front of each section.
- **Open**: the slide no longer shows the 200-character cut or the context line (presenter, 29 November 2026: no method is better than another). The notebook's step 1 shows three chunking methods (checked 27 November 2026). Returning the whole document is named as a choice; the exercise returns the chunk.

## 18. Embedding
- **Title**: Embedding: the model changes the results
- **Section**: Designing a good RAG
- **Beat**: solved
- **Headline**: Embedding: models differ in languages, domain, vector size, input length and where they run, and the choice changes what the search finds.
- **Visual**: left, a list of what differs between embedding models, five rows (a bold name, the range in grey); right, evidence measured on the exercise's 44 policy pages: the rank of the returns rule as a dot on a track, for the same question with a small English model (8th) and a larger English model (2nd), then for the same question in Dutch with the small English model (22nd) and a multilingual model (3rd); last click, a tag: a new model means a new index. No model named on the slide; embedding lit.
- **Sources**: measured 30 November 2026 with fastembed on `exercises/data/policies/` (44 pages, 46 chunks by heading), rank of the page: "can I return a sweater that is too small": BAAI/bge-small-en-v1.5: 1 `returns-2024`, 2 `size-guide`, 8 `returns`; BAAI/bge-base-en-v1.5: 1 `returns-2024`, 2 `returns`, 7 `size-guide`; "kan ik een trui terugsturen die te klein is": bge-small-en-v1.5: `returns` 22nd; sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2: 1 `returns-2024`, 3 `returns`. The ranges: https://huggingface.co/BAAI/bge-small-en-v1.5 (384 numbers, 512 tokens); https://developers.openai.com/api/docs/guides/embeddings and https://aistudio.google.com/docs/embeddings (3,072 numbers); https://docs.voyageai.com/docs/embeddings (32,000 tokens; models for code, law, finance); https://huggingface.co/BAAI/bge-m3 (more than 100 languages). Anthropic, Introducing Contextual Retrieval, Sep 2024: https://www.anthropic.com/news/contextual-retrieval.
- **Open**: Reworked 30 November 2026 (presenter: the slide must say how embedding models differ, since this is the part about tuning). The drawing of the index as a map left the slide; the near miss (size guide 2nd, returns rule 8th) is defined in the notes of the first measurement. `[verify]` the ranges and quotes on the providers' pages (read through summaries); rerun the measurement if the policies change. `[speaker: the language of your customers' tickets]`.

## 19. Search method
- **Title**: Search method: combine meaning and keywords
- **Section**: Designing a good RAG
- **Beat**: solved
- **Headline**: Search method: search by meaning, search by exact words, or both at once: hybrid search.
- **Visual**: mechanism in three beats, in this order: search by meaning, keyword search by exact words, then both merged: hybrid search; each a cap and its ranked list, with no grey notes (what each finds and misses is in the notes since the simplification of 29 November 2026); search lit.
- **Sources**: Anthropic, Introducing Contextual Retrieval, Sep 2024: https://www.anthropic.com/news/contextual-retrieval. Measured by the writer on the exercise index (249 chunks, 23 November 2026, rechecked 24 November), query "final sale": by meaning 1 `past_cases/2026-02-13-price-drop-1144.md`, 2 `policies/outlet.md`, 3 `past_cases/2024-06-03-price-drop-2295.md`; by exact words (plain BM25) only `policies/outlet.md`; merged by rank fusion over the top 20 of each: outlet first.
- **Open**: `[verify]` rerun the lists with the final exercise index; the exercise searches by meaning (`SearchType.vector`) and advanced D switches to `SearchType.hybrid`; the BM25 and the merge on the slide were written for the slide.

## 20. Refining
- **Title**: Refining: retrieve many chunks, keep the best
- **Section**: Designing a good RAG
- **Beat**: solved
- **Headline**: Refining: improve the results after the search: drop what a field rules out, rerank a wide list and keep only the best few passages.
- **Visual**: mechanism: a wide list where the archived 14-day returns page is first (coral) and the current returns rule eighth; a filter on the status field strikes the archived page; a reranker; the best three kept, the returns rule among them with "was 8" beside it; no grey notes under the caps or the reranker, no other old ranks (simplification, 29 November 2026); refining lit.
- **Sources**: Anthropic, Introducing Contextual Retrieval, Sep 2024 (top 150 retrieved, top 20 kept; the latency quote): https://www.anthropic.com/news/contextual-retrieval. Measured on the exercise index (`exercises/1-rag/knowledge.py`, table `policies`, 27 November 2026), query "can I return a sweater that is too small": the closest 20 policy chunks by meaning (1 `returns-2024.md`, archived, 14 days; 2 size guide; 3 items of 150 euro or more; 4 clothing care; 8 returns), the archived page dropped on its `status` field, the other 19 reranked with a small open cross-encoder (Xenova/ms-marco-MiniLM-L-6-v2 in fastembed): 1 size guide (was 2), 2 clothing care (was 4), 3 returns (was 8). Exercise EX 5 (`exercises/1-rag/README.md`, `solutions/1-rag/search.py`): the tool drops the archived pages (`meta_data["status"]`) and keeps five.
- **Open**: `[verify]` the presenter reruns it with the reranker the course will use; the exercise has the filter and no reranker. The old page as a failure and the filter on a field: exercise review, 27 November 2026. Refining also covers cutting a passage down (Extras).

## 21. Fewer failed retrievals
- **Title**: Combining these methods improves retrieval
- **Section**: Designing a good RAG
- **Beat**: solved
- **Headline**: On one provider's test, these components cut failed retrievals by two thirds.
- **Visual**: evidence (no numbered markers under the bars since 27 November 2026): the provider's reductions redrawn as three growing bars (35%, 49%, 67% fewer failed retrievals), under the cap "FEWER FAILED RETRIEVALS THAN WITH SEARCH BY MEANING ALONE"; the failure rates (5.7%, 3.7%, 2.9%, 1.9%) and what a failed retrieval is are in the notes (simplification, 29 November 2026); only numbers the source states, nothing derived (feedback round 2); source cited.
- **Sources**: Anthropic, Introducing Contextual Retrieval, Sep 2024 (5.7% to 1.9%, top 20, with reranking): https://www.anthropic.com/news/contextual-retrieval. The steps, checked on the page 23 November 2026: contextual embeddings 5.7% to 3.7% (35%), with contextual BM25 2.9% (49%), reranked 1.9% (67%).

## 22. Part 3 divider
- **Title**: When to use RAG, or not
- **Type**: Section divider
- **Section**: When to use RAG, or not

## 23. The instructions instead
- **Title**: The instructions hold the job, the index holds domain knowledge
- **Section**: When to use RAG, or not
- **Beat**: goal
- **Headline**: General instructions go in the instructions; domain knowledge sits behind a search.
- **Visual**: contrast (redesign, 30 November 2026): the same window; left, GENERAL INSTRUCTIONS, three chips (role, steps of the job, tone) go into a strip "the job" inside the instructions slab; right, DOMAIN KNOWLEDGE, the policies and past cases behind the index, and one passage comes into the window through the tool call. No "why" lines, no hand-over page; the idea of stable against changing documents is dropped. Two clicks; the left side turns grey at click 2.
- **Sources**: `exercises/1-rag/instructions.md` (the agent's general instructions); the exercise data `policies/` and `cases/` (the domain knowledge behind the search).
- **Open**: The slide and What to remember say "instructions", not "prompt" (review, 27 November 2026).

## 24. How you retrieve depends on the use case
- **Title**: How you retrieve depends on your use case
- **Section**: When to use RAG, or not
- **Beat**: goal
- **Headline**: RAG is retrieve, then generate; the use case decides how you retrieve: a support agent searches by meaning, a coding agent with grep.
- **Visual**: contrast: two lanes with the same three columns (what it looks for, how it retrieves, what comes back): the support agent (the customer's words, search by meaning over an index of vectors, a passage of the returns policy), then a coding agent (an exact name in monospace, grep over the files, a file and line); a line under the drawing: both are RAG. The class name and the file path are illustrative and have nothing to do with the store (presenter, 30 November 2026: the coding agent is a coding agent). No source line on the slide: a source line is only for an image, data or a number (presenter, 30 November 2026); the source is in the notes.
- **Sources**: Anthropic, Effective context engineering for AI agents, 2025 (its coding agent retrieves files just in time with glob and grep, with no index): https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents. In the notes only: the exercise index, measured with `exercises/1-rag/knowledge.py` (table `past_cases`, 203 cases) on 27 November 2026: the query "order 2050" puts `past_cases/2026-01-18-return-2050.md` 57th; a text search for "2050" finds that one file.
- **Open**: Replaces "For exact names and numbers, use a plain search" (presenter, 30 November 2026: that slide was hard to follow; the point to make is that the implementation depends on the use case, and that codebase retrieval with grep is also RAG). The order 2050 measurement moved to the notes. `[speaker: your team's practice: a SQL filter on metadata, then the semantic search]`.

## 25. Back to the ticket
- **Title**: The agent now answers from the current policy
- **Section**: When to use RAG, or not
- **Beat**: solved
- **Headline**: Back to the ticket: with both search tools repaired, the agent takes the rule from the policy and the form of the reply from past cases.
- **Visual**: the ticket of slide 1 (grey); the window grows with what really happens in the exercise's solution: click 1 the policy search (query "return window for clothing", result: the returns page of January 2026), click 2 the past case search (query "sweater too small, return", result: three past cases under the 14-day rule; the policy wins, the reply keeps their form), click 3 the reply, click 4 what no document holds (the delivery date, sending the label). Each tool call and result is one line: the tool names and the other pages are in the notes (simplification, 29 November 2026). The queries read at 14px in a wider window.
- **Sources**: exercise data: ticket `sweater-return` (c-4471, order 5011 placed 24 February 2026), `policies/returns.md`, `policies/return-labels.md`, `past_cases/2026-01-18-return-2050.md`; `orders.json` (order 5011: placed 2026-02-24, status delivered, no delivery date). The repair of the exercise: `exercises/1-rag/README.md` EX 5 and advanced A, `exercises/1-rag/hints.md`, `solutions/1-rag/search.py` (the description: search for the rule, with the good example "return window for clothing"; the result: archived pages dropped, five passages, source and date as text; a second tool over the past cases); `solutions/1-rag/NOTES.md` (EX 5: right in 3 of 3, searches of about 460 tokens; the reply often adds that the delivery date must be checked). Measured 27 November 2026 with the solution's tools: `search_policies("return window for clothing")` returns size-guide, returns, holiday-returns, large-items, clothing-care; `search_past_cases("sweater too small, return")` returns 2025-08-10-return-3490 (refused), 2025-05-25-return-2963 (accepted, free label by email), 2024-12-04-return-1809 (refused). The January 2026 case of slide 3 does not come back for this query.
- **Open**: `[speaker: the reply the course model gives with the solution's tools, from the exercise run]` (the reply on the slide is written by the writer); the last click shows what no document holds (the delivery date of the order, the action), the MCP chapter's start. The slide shows the repair of the exercise, with no reranker (exercise review, 27 November 2026). Numbers on the slide: no order, customer or case ids; the dates as month and year.

## 26. What to remember about RAG
- **Title**: What to remember about RAG
- **Section**: What to remember
- **Beat**: remember
- **Headline**: RAG lets the model answer from your own documents, with only the passages a step needs.
- **Visual**: anchor: four takeaways, each with a small drawing: what RAG solves (the training slab and your documents); what it brings (three passages with a source in a small window); you can tune it (the four components as tags); how you retrieve depends on your use case (search by meaning for policies and past cases, grep for a codebase).
- **Open**: Rewritten 30 November 2026 (presenter): the takeaways are what RAG solves, what it brings, that you can tune it, and that the implementation depends on the use case. The near miss and the old page are said in the notes of takeaway 3. The recap of day 1 imports this page.

## 27. Notebook
- **Title**: Notebook: build a search by hand
- **Section**: Exercise
- **Beat**: next
- **Headline**: In the notebook you build the search by hand, in four steps, before a framework hides it.
- **Visual**: the exercise form (RagExercise): the notebook and its path; the four steps of the notebook, each with a small drawing (chunks, a vector, an index, a passage in the window); a tag: each step has one TODO.
- **Sources**: `exercises/1-rag/rag_pipeline.ipynb` (the four steps and their TODOs); `exercises/1-rag/README.md`, EX 1.
- **Open**: `[added]` (presenter, 30 November 2026: a slide for the notebook exercise, before the exercise slide).

## 28. Exercise lead-up
- **Title**: Exercise: give the support agent a search
- **Section**: Exercise
- **Beat**: next
- **Headline**: After the notebook you give the support agent a search, see it find the old page, and repair the tool.
- **Visual**: the exercise form shared with the Skills exercise slide (29 November 2026): the ticket and what makes it hard (one line: an old page still says 14 days; the change of the rule is in the notes); the four steps after the notebook, numbered 2 to 5 as in the exercise README (30 November 2026), a few words each with a small drawing of the chapter (the window with full instructions, the search, a search inside a tool, the window with one short passage); what to watch in the viewer, a tag with `runs/view.html` and `uv run python -m support.view`.
- **Sources**: `exercises/1-rag/README.md` (EX 1 to EX 5, the viewer); `exercises/README.md` (the viewer, `runs/view.html`); `solutions/1-rag/NOTES.md`.
- **Open**: `[added]` (slide action points, General: a short lead-up slide before each exercise; the RAG point from the exercise review: show the viewer one time). Agno is named here only. Other chapters' lead-up slides are written by other agents at the same time: check that the form matches.
