# Context engineering: RAG

The story of the chapter: the decision log, then the story. The cards are in `outline.md` (one copy of each card).

## Decision log

### Pre-flight (20 November 2026)

`preflight.md`: what was decided, what changed (the support agent replaced the trip planner; the chapter order moved RAG to second on day 1; the narrower citation rule), the current 16 slides against the pattern, and verified primary sources. The dry run did not reach RAG.

### First round (20 November 2026, user decisions)

- Way: generated (three proposals and a judge), one approval.
- Problem: one support ticket that needs both a policy and a past case; the agent answers from general knowledge about stores and gets both wrong.
- Framing: RAG (a retrieval index) is the method the chapter teaches; the other ways to bring in context (all in the prompt, a plain search tool) appear only in "When to use it or not".

### Generated storyboard (20 November 2026)

Three proposals and a judge (`.rework/rag-rework/restructure/`): 14 slides. The user keeps it as the working storyboard and gives feedback later; not yet written into `outline.md`.

- Examples stay general: no specific details in tickets or cases (user: less cognitive load, a dry-run point).
- One search tool over the policies and the past cases.
- Open from the judge: poisoning as its own slide or a line; the 200,000-token value on the slide or in the notes; the team's practice for exact or structured data (`[speaker]`); separator slides; the later course for evaluation (`[speaker]`); recheck slides 1, 3 and 14 after the Introduction story is approved.

### Rework to Mario's shape (23 November 2026, user decisions)

- The earlier storyboard is superseded in shape; its content decisions hold (copy in `.rework/rag-rework-2/story-2026-11-20.md`).
- Shape: Mario's chapters (course brief, the narrative pattern): the problem, Part 1 How it works, Part 2 Designing a good one, Part 3 When to use it or not, "What to remember", then Extras.
- No goal slide, no separate why or history slide; the four moves diagram is designed later.
- Ticket values wait for the exercises: placeholders, no invented numbers.
- Way: generated (three proposals and a judge, `.rework/rag-rework-2/restructure/`). Working copy below, not yet approved.
- After the first read (user, 23 November 2026): Part 2 is built on "a RAG has a few essential components that you tune for your use case" (chunking, embedding, hybrid search, reranking), with one picture of the pipeline that comes back; not every knob. The reference is an earlier deck of the presenters (an example of the form, not to be copied). Little history. "A source on every passage" merged into slide 5; poisoning moved to Extras. Part names are the same in RAG and Skills: The problem, How X works, Designing a good X, When to use X, or not, What to remember, Extras.

### Written down (23 November 2026)

- Written down on 23 November 2026; flow approved by the presenter.
- Clean start: the old pages, notes and chapter components were removed (backup branch backup/pre-clean-2026-11-23); new slides follow the look of Mario's chapters.
- The header and the cards are in `outline.md`; this file keeps the story and the log.
- The dividers are pages with a card each (the sync check needs a card for every page of the chapter), so the slide numbers moved. Storyboard card 1 to 4 is outline card 1 to 4; 5 to 8 is 6 to 9; 9 to 14 is 11 to 16; 15 to 19 is 18 to 22; 20 is 23; 21 to 27 is 25 to 31. The dividers are 5 (How RAG works), 10 (Designing a good RAG), 17 (When to use RAG, or not) and 24 (Extras). The Slides column of the table below follows the outline.

### Feedback round 1 (24 November 2026, user decisions)

- Citations, whole deck: a line only for a published source (paper, article, vendor page) behind a number, a chart or a quote on the slide, in Mario's form (`Source: Author, <a href>Title</a>, Month Year`). Every "Course exercise" line deleted (2, 10, 15, 16, 20, 23). Slide 3's history line became the Source line of Lewis et al., May 2020; the history is in its notes. Reformatted: 17 (Anthropic, Sep 2024), 30 (Faysse et al., 2025), 31 (Li et al., Jul 2024).
- Titles: every flow title is a short claim on one line (Mario's "Only the finding comes back"); the full sentence stays as the card's Headline.
- Slide 4: two columns "What it provides" and "What to keep in mind", three short items each, at most one short line under each.
- Part 1 order: a new slide 6 "Retrieve first, then generate" (classic RAG: question, retriever, passages, model, answer); then the tool slide (in an agent, retrieval sits behind a tool; the model writes a query and gets passages back; the rest is hidden); then search by meaning, indexing and query time, the near miss. Nothing merged: Part 1 grows by one slide (the user allowed one). The Extras shift by one (25 to 32).
- The near miss: no archived page anywhere in the flow (an index should not hold one). The new near miss is the size guide (`policies/size-guide.md`): a current page about sweaters and sizes that says the item can go back but gives no time limit. Measured on the exercise index (24 November 2026, policies only, archived page left out): "can I return a sweater that is too small" puts the size guide first and the returns rule seventh; the exercise's own query "return window for clothing" puts the size guide first and the returns rule second. No scores on the slide.
- Part 2 components have general names: chunking, embedding, the search method, refining (everything done to the results after the search; reranking is the main example). RagPipeline and the corner pipeline say "search method" and "refining".
- Each component slide runs: why it matters, how it works, what you tune; titles in the form "<Component>: <claim>". Chunking says why we chunk at all (one idea per chunk, a whole page blurs into one point and fills the window), then where to cut, then the context line (a size guide chunk). The search method slide runs meaning (finds, misses), keyword search (finds, misses), then hybrid search.
- Refining: the reranking example moved to the new near miss (measured: the returns rule from seventh to third, kept among three); the "still archived: filter it in code" beat is gone.
- The four moves: slide 3 shows `DgFourMoves` small with load it just in time lit; its notes name the Introduction's move.
- Numbers (coordinator, 24 November 2026): no order, customer or case ids on slides (one exact identifier stays on the plain search slide, which is about exact matching); round the numbers that stay and say "about" (45 policy pages, about 90th, about 190 euro, 3 in 4); a relative form over a raw count; keep a number only when the point needs it; published numbers with a Source line stay exact. Exact values stay in the notes and the cards.
- Extras: the rewrite slide no longer shows the archived page or the old refused case (measured: the ticket finds another customer's sweater case; the rewritten query finds the returns policy first).

### Feedback round 2 (24 November 2026, user decisions)

- The room is short on time: no bloat, few words per slide.
- The four moves diagram and its "load it just in time" label leave slide 3 (a callback the presenter finds bloat); the notes may name the move in a few words.
- Slide 4 "What RAG gives you and what it depends on": each item is one plain statement that continues its column heading, "What it provides: …" and "What to keep in mind: …" (for example "You are limited by how accurate the search is").
- The near miss slide is removed. The motivation for Part 2 (a first RAG is easy; its results are not always the right passage) is one spoken sentence in the Bridge of "Index once, search every time"; the near miss is defined in the Embedding notes. Part 1 has four slides after its divider; the chapter has 27 slides and 4 dividers, Extras 24 to 31.
- Chunking and Embedding each get one short line that methods differ and the choice changes the results, naming no method; the notes say the exercise notebook shows the methods.
- Fewer failed retrievals: the improvement reads as growth. Three bars of the reductions the source states (35%, 49%, 67%), its failure rates under them; nothing derived.
- No customer name on any slide. Every window shows only the blocks its point needs.
- "Three questions decide": no change.

### Slide action points (27 November 2026, user decisions)

- The Extras leave the chapter for an extras file at the end of the deck; the Extras divider is deleted. Their pages and notes are in `extras/`.
- The flowchart "Three questions decide if you need an index" moves to `extras/` too; the other slides of Part 3 stay.
- The testing approach is said only in the Introduction and at the end of the deck: "Test the search on your own closed tickets" is deleted.
- A Source line stays only where the slide shows the source's own numbers, quote or screenshot: removed on slide 3, kept on "One test: two thirds fewer failed retrievals".
- The flow is now 21 slides with 3 dividers, about 33 minutes.

### Redesign of slide 19 (30 November 2026, user decision)

- Slide 19 changes its message and title: "Instructions hold the job, a search the domain" (was "Small, stable documents go in the instructions"). General instructions (role, steps of the job, tone) go in the instructions; domain knowledge (the policies, the past cases) sits behind a search. The idea of stable against changing documents is dropped from the chapter: the Part 3 divider notes, the notes of "What to remember about RAG", the Promise and card 2 of the outline, the chapter divider notes, the RAG row of "When to use what" and the first question of the extras flowchart ("General, for every ticket?") follow it. The Promise above is kept as it was written; the outline holds the new wording.

## The story


**Question.** How does the support agent answer from the store's policies and past cases, when pasting them all in buries the answer?

**Big idea.** RAG brings in only the passages a step needs, each with its source.

**Promise.** You can give an agent one search tool over a large, changing set of documents that returns only the passages a step needs, each with its source; make that search find the right passage and not a near miss, with the creators' rules; and say when the prompt or a plain search is the better choice.

From: when an agent must answer from their own documents, they paste the documents into the prompt or the instructions, or hope the model knows. To: they put the documents behind a search tool that returns a few passages with sources, tune it with the creators' rules, guard who writes to it, test it on their own tickets, and skip the index when the prompt or a plain search is enough. `[added]` (wording)

| Part | Question | GOAL | TRADE-OFF | Slides | Minutes |
| --- | --- | --- | --- | --- | --- |
| The problem | Why does the support agent get this ticket wrong, and why not paste the documents in? | The reply follows this store's policies and the way the team handled such cases before. | The answer is in the policies and the past cases, but they change, grow with every ticket and bury the answer when pasted in whole. | 1 to 4 | 7 |
| How RAG works | What happens between the query and the passages? | Know what the search tool does inside, so you know where it can fail. | A search by meaning finds what the words miss, and finds what is close but wrong. | 5 to 9 | 7 |
| Designing a good RAG | Which components of a RAG can you tune, so the search returns the passage that answers and not a near miss? | The right passage is among the few that reach the window. | Each component you tune adds work at indexing time or at search time. | 10 to 16 | 12 |
| When to use RAG, or not | When is an index the right way to bring documents in, and when are the prompt or a plain search better? | Each set of documents reaches the window the cheapest way that still finds the answer. | An index finds by meaning at any size, but you must build it, keep it current and guard who writes to it. | 17 to 22 | 10 |
| What to remember | What do you take away? | | | 23 | 1.5 |
| Extras | Good slides outside the flow, for the presenter to integrate later. | | | 24 to 31 | |

Each Part opens with a divider ("RAG · Part N of 3"), and an Extras divider precedes the Extras. Each divider is a page with a card of Type "Section divider" (no beat, no headline). No slide shows GOAL and TRADE-OFF (decision of 23 November). Since feedback round 2 the dividers are 5, 10, 17 and 24.

The cards: `outline.md`, one card per slide and per divider. Story changes are logged here and made on the cards.
