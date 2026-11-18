# Context engineering: RAG

Outline of the RAG chapter only. The other chapters have their own owners. One `## N.` block per slide; the page for block N is `pages/NN-slug.md` with `outline: N`, and its speaker notes are `notes/NN-slug.md`, the only copy of what the speaker says (the blocks have no Narrative since 2026-11-18). The chapter divider (title slide and the owner's notes) is `parts/06-rag.md`, which imports `rag/slides.md`.

Restructured on 2026-11-17 (round 2) to the approved story `.rework/running-example/rag-r2/restructure/story.md` and the user's decisions 25 to 29 in `.rework/running-example/decisions-r1.md`; where they differ, the decisions win. Decisions 37 to 41 (2026-11-18) reworked knob 1 (tokenization, chunking, indexing time), knob 2 (query time), the percentages (only the evidence slide keeps them) and the agentic example (a custom retrieval tool in the harness). Merge sources that left the chapter are in `rag/backups/` (files starting `cut-`), as a parts bin.

## The story

**Question.** How does the trip planner answer from the traveller's own documents, with the correct passages and their sources?

**GOAL** (block 2, the end of its notes): the correct passages, each with its source, enter the window when a step needs them.

**TRADE-OFF** (block 2, right after the goal): a wider search finds the right passage more often, and it also lets more in: more near misses, and more budget spent. Knob 3 handles this trade-off in the open (said in the notes of "Keep only the relevant passages", block 9): the wide search finds the right passage more often, and only a few passages reach the window.

**Promise.** After this chapter a participant can draw a RAG pipeline, say where a wrong answer starts (the search brought the wrong passage, or the model made bad use of the right one), name the knob that repairs it, and give an agent a search tool over its own documents that returns only the passages it needs, each with its source.

The spine follows the speaker's own RAG architecture deck (its structure and ideas only; no client name, no cloud vendor, no product names, no screenshots of it, on slides or in notes): the core idea is easy, a useful version is hard; two challenges (the retriever must find the most relevant passages, the generator must make good use of them); one pipeline with five numbered knobs; one slide per knob with the pipeline small in the corner; agentic RAG with the search as one custom tool in the harness; poisoning (a few texts in the index can change the answer). The architecture deck's goal slide is left out (user decision of 2026-11-18; see "Backups and cut slides").

## Section shape

| Part | Question | Slides | Minutes |
| --- | --- | --- | --- |
| The problem | Why can't the trip planner answer from the traveller's own files, and why not put them all in? | 1 to 2 | 3.5 |
| The core idea | What is RAG, and why is a plain version not enough? | 3 to 6 | 6 |
| Five knobs | Where do you tune it, so the right passages arrive and the model uses them well? | 7 to 12 | 8.5 |
| In the agent | How does the trip planner use it, and what can a poisoned text do? | 13 to 15 | 5 |
| Course close | What is the one rule? | 16 | 1.5 |

About 25 minutes, 16 slides. Beats: what can go wrong (1, 2; GOAL and TRADE-OFF are said once, at the end of the notes of 2), under the hood (3, 4), what can go wrong (5), under the hood (6 to 12; 10 is the published evidence for knobs 1 to 3), solved (13), what can go wrong (14), solved (15), remember (16). Block 16 is the one remember slide, with three lines.

## Voice

The Introduction's voice (`introduction/outline.md`, Voice): spoken, plain, short sentences, second person. A term is defined in the sentence that first uses it. Numbers are said the way a speaker says them; exact values go in Linked content. Notes never say slide numbers or draft ids; they name the idea. Each slide's notes end where the next slide starts, with no label. The model is the component the room builds with, never a colleague. No questions to the room.

Decision 2 of round 1 holds for all notes: no AI writing patterns from `.rework/running-example/writing/ai-phrases.md`. No "not X, Y" contrasts, no "Remember the X?" callbacks, no signpost lines ("That is the point"), no "Think of / Picture" lead-ins, no "Let's". When a picture returns, the notes say so plainly ("The trip window comes back, in grey"). A question that the next slide answers bridges a few slides only (here: only the bridge into "Five texts among millions"); all other notes end on a plain sentence. The "Which city? Which trip?" card on knob 1 is a question drawn on the slide, and the speaker answers it at once.

## The running example

The trip planner of `slides/RUNNING-EXAMPLE.md`: read it for the agent, the trip request and the lexicon. The trip request, word for word: "Plan a 4-day trip to Lisbon in May for two people, for at most 1,500 euro." The money is "the 1,500 euro"; "budget" means only the context window. "Instructions" is the word for what some call the system prompt.

**What the agent already has when this chapter starts**: the shortlist and the trip file `trip.md` with a file tool (Introduction), the planning skill `trip-planning/` with the budget check script (Skills), one subagent per search for flights, hotels and activities, each returning a shortlist (Subagents), and the providers as MCP servers: flights, hotels, calendar, weather, maps (MCP). It gets one new tool here, `search_travel_documents(query)`: a custom tool in the harness that does the retrieval and returns only the relevant passages (decision 41; no MCP server for it).

**The two questions** (decision 26 of round 1):

- The visa question: "Can I travel to Japan with my passport?" The traveller is thinking about a later trip, to Japan; the question is separate from the Lisbon trip request. The rule comes from the traveller's saved guide, so no slide or note claims it is Japan's real rule.
- The itinerary question, for the Lisbon trip: "Give me an itinerary that fits my preferences from my past trips." The preferences in the instructions say vegetarian and walks a lot; the past trips say more (which area, what kind of hotel).

**The near miss** of the Introduction ("Almost right is the worst noise": a passage that looks like the answer and is not) is the old passport inside a search. It lands inside the top-3 circle on 4 while the current passport sits just outside, it gives the wrong answer on 5, and knobs 3 and 5 each catch it (9, 12).

**Both questions run through the chapter:**

| Slide | Visa question | Itinerary question |
| --- | --- | --- |
| 1 | asked, general guess | asked |
| 4 | lands among the passports; the old passport inside the circle, the current one just outside | |
| 5 | wrong passage: "Your passport expired in 2024." (fails in the search) | one search, can't chain (fails after the search) |
| 7, knob 1 | | the castle card gets its context |
| 8, knob 2 | split into passport and entry rules; routed | splits, but the second search needs the area from the first: the chain waits for the agent |
| 9, knob 3 | current passport reranked up, old one dropped | a long trip note compressed to the castle line |
| 11, knob 4 | the passport scan read as an image; sources named | |
| 12, knob 5 | the "expired" claim has no current source: search again | needs the loop: its second search waits for the area the first finds |
| 13 | | chained: past trips, guides, hotel search; day 2 swapped |
| 15 | answered with two sources | hotel row "below the castle" |

**The invented documents, fixed word for word for every slide:**

- Passport, current: a scanned page, "Date of expiry 14 MAR 2031"; said as "valid until March 2031".
- Passport, old: "Date of expiry 02 JUN 2024", replaced in 2024. Its card label: "passport · old".
- Visa papers from an earlier trip to another country: same subject, no answer. Label "visa · earlier trip".
- Saved guide, entry rules for Japan: "Your passport must be valid for three months after the day you leave." Label "saved guide · entry rules"; as a point in the space "entry rules · Japan".
- Saved guide: "Passport control at arrivals can be slow." (shares a word with the visa question; point label "passport control is slow"), and "tram routes".
- Trip file of the last Lisbon trip: "We loved the area below the castle." and "Small family hotel, we walked everywhere." Notes from an earlier trip: "too many hills".
- From the providers, not travel documents: hotel reviews and map reviews (2; paid off in the notes of 14).

**The pill.** One "what if" pill in the chapter, on block 1, drawn as pattern 13 in `introduction/patterns.md`. Nowhere else.

**No illustrative notes** (decision 31 of round 1): everything in the course is illustrative, so no slide carries a grey note that says illustrative or invented. The one "what if" pill on block 1 marks the trip planner as hypothetical.

The trip planner is hypothetical. No number, fact or quote about it is ever said as measured. If the speaker has built or measured a part of it, that slide gets a `[speaker: …]` placeholder and a `[verify]` TODO.

## Everyday comparisons (one world, carried forward)

The Introduction's desk world, extended by one object per new idea. The filing cabinet next to the desk is the traveller's own data (Introduction). The librarian is the retriever (3), and the one person in the desk world (decision 28): the plain pipeline is the generalist librarian, one lookup for every request, done the same way each time (3, 5); the specialist knows the collection, chains lookups and decides where to look next (5, paid off on 12 and 13). The librarian turns a request into the words of the catalogue and walks to the right drawer (8), and reads each card next to the request (9). The cabinet sorted by subject is an embedding (4). Index cards are chunks, with the trip written on each card for context per chunk (7). A highlighter is compression (9). The note on the desk is the instructions; a photocopy against retyping is the page image (11). Rereading the answer against the cards is self-reflection (12). A stranger slipping folders into the cabinet is poisoning (14). Comparisons live in the notes; slides draw the literal thing.

"Generator" is the role name of the model in the pipeline, defined on 3. In agentic retrieval the same model also decides the searches (said on 3, paid off on 12 and 13).

## The anchor: `RagPipe`

One shared component, `slides/components/RagPipe.vue` (decision 29; owned by the RAG writer). Pages use it and never copy its SVG. Its geometry is the anchor of the chapter: it returns large on 3, 5 and 6 and small, top right, on every knob slide (7 to 12), same geometry each time, only the highlight moves.

The drawing, labels word for word: a "question" box on the left; the navy slab "retriever"; under the retriever the doc stack "travel documents", with a down arrow "find the k closest" and an up arrow "top-k passages"; the arrow from the retriever to the generator carries a small stack "passages"; the navy agent glyph "generator"; the arrow out to "answer"; a top arc "question" from the question box straight to the generator. Under the drawing, three grey caps "Retrieve · Augment · Generate". The two half caps: "FIND THE MOST RELEVANT PASSAGES" over the question-retriever half and "MAKE GOOD USE OF THEM" over the generator half. The five knobs are numbered circles: 1 on the travel documents "easy to search", 2 on the arrow question → retriever "the right direction", 3 on the arrow retriever → generator "only relevant passages", 4 at the generator's top-right corner, 8 units clear, "the right goal" (the top arc ends on the left third of the generator's top edge), 5 under the arrow generator → answer, centred on it, "a relevant answer" under the answer box (round 2 visual review; in the corner version knob 5 stays on its arrow).

Props:

- `knob` (0 to 5, default 0): the knob drawn violet, the one being said. 0: none.
- `lit` (0 to 5): how many knobs are drawn, knobs 1 to `lit`; drawn knobs other than `knob` are navy in large mode, grey in small mode. Default 0 in large mode, 5 in small mode.
- `small` (boolean): the corner version, about 220 × 80, all grey, knob numbers only (no knob labels, no caps, no arrow labels), only the active knob violet. Placed top right, clear of the title, the citation line bottom left and the footer. Without `small`: the large version with every label, sized by its wrapper (about 620 wide on 3 and 6, at the top of 5).
- `stage` (0 to 3, default 3, large only): the build on 3. 0: question → generator → answer. 1: plus the retriever, the travel documents and their two arrows. 2: plus the passages stack and the top arc "question". 3: plus the caps "Retrieve · Augment · Generate".
- `halves` (boolean or `'violet'`, large only): show the two half caps; `'violet'` at the click where they are said.
- `bare` (boolean, large only): no arrow labels, no arc label, no "Retrieve · Augment · Generate" caps, and the drawing ends under the doc stack; boxes, arrows, box labels and half caps stay. For the smaller callback on 5.
- `grey` (boolean, large only): the boxes, arrows and labels grey, as a callback; knobs keep their colours.

Uses: 3 `<RagPipe :stage="$clicks" />`; 5 `<RagPipe grey bare :halves="$clicks >= 2 ? 'violet' : false" />` (640 wide); 6 `<RagPipe grey halves :lit="$clicks" :knob="$clicks" />`; 7 to 9, 11 and 12 `<RagPipe :knob="N" small />`; 10 `<RagPipe :knob="$clicks" small />`. On 12 the centre drawing bends the pipeline into a loop; the corner stays straight. On 13 the anchor hands over to the course's own picture, the loop of the Introduction.

## The pictures that come back

Each returns grey, with only the new part in colour; the notes say so plainly.

| Picture | From | Returns on |
| --- | --- | --- |
| two of the loop's tags, "Doesn't know your data" and "Keeps no memory" | Introduction, the loop | 1 |
| the trip file the agent wrote | Introduction, "Shortlist and trip file" | 1 notes, 7, 13, 15 |
| the trip window with its slabs | Introduction | 2 |
| the near miss | Introduction, "Almost right is the worst noise" | 2 notes (reviews), 5 (old passport), 9 |
| the pipeline, `RagPipe` | 3 | 5 (large, grey), 6 (with knobs), 7 to 12 (corner) |
| the space and the "shares a word" point | 4 | 8 notes (exact words) |
| the tokens, pieces of words | Introduction, "The window has a fixed size" | 7 |
| the old passport card | 4, 5 | 9, 12, 15 notes |
| the generalist and the specialist librarian | 3, 5 | 8 notes, 12, 13 |
| the hotel and map reviews | 2 | 13 notes (left behind by the hotel-search subagent) |
| the middle is read worst | Introduction | 11 notes |
| the loop | Introduction | 12 (the arrow back), 13 |
| the MCP servers outside the harness, one client each ("Host, client, server"); the ticket | MCP chapter | 13; 14 notes |
| the kit row and the two questions | 1 | 15 |
| the trip request card and the itinerary card | pattern 13 | 5 (full-size cut-out: cap and hotel row), 15 (0.8 scale), 16 |
| "Four chapters, one window" | Introduction, last slide | 16 notes |

## Colours

Navy: the system (model, instructions, tools, code, the pipeline). Violet: look here now, what is new at this click. Grey: context, done, a callback. Coral: danger, used once in the chapter, on "Five texts among millions" (14): the five poisoned texts and the 90%. No coral row on the itinerary card in this chapter.

## Names

- Allowed on slides as terms: retriever, generator, knob, token, tokenization, chunk, embedding, indexing time, query time, top-k, query rewriting, routing, hybrid search, keyword search, reranking, compression, corrective retrieval, fine-tuning, self-reflection, agentic RAG, MCP server, skill, subagent. RAG is the chapter's name and appears with "Retrieve · Augment · Generate" on 3.
- The one tool name of the chapter: `search_travel_documents(query)`.
- Country and city names of the example (Japan, Lisbon) are allowed. No real brand names for providers.
- Product, vendor and organisation names never on slides, except in the citation line and as published inside the one evidence screenshot (10). In the notes only where a source needs naming.
- Citations: a slide with a sourced fact carries one citation line, bottom left, `<p class="sm-src">Authors or organisation, short title, year</p>`, real source, short. No line where there is no source, and no generic label that looks like a citation. The URL stays in the notes and in Linked content. Lines used: 2, 7, 10 `Anthropic, Introducing Contextual Retrieval, 2024`; 3 `Lewis et al., Retrieval-Augmented Generation, NeurIPS 2020`; 9 `Anthropic, Introducing Contextual Retrieval, 2024 · Yan et al., Corrective Retrieval Augmented Generation, 2024`; 11 `Anthropic, Prompting best practices, 2026 · Faysse et al., ColPali, ICLR 2025`; 12 `Asai et al., Self-RAG, 2023`; 14 `Zou et al., PoisonedRAG, USENIX Security 2025`.
- The trip planner's words come from the lexicon of `RUNNING-EXAMPLE.md`, with no synonyms: traveller, trip request, itinerary, search result, shortlist, trip file, preferences, planning procedure, budget check, provider, travel documents, instructions.

## The divider notes

The HTML comment in `parts/06-rag.md`, word for word:

Owner: Ege. Talk time: about 25 minutes.
Chapter 5: RAG, the last chapter, 16 content slides.
Line of argument: the trip planner can't answer two questions from the traveller's own documents, and putting all of them in the window stops working as the history grows. The goal: the correct passages, each with its source, enter the window when a step needs them; a wider search finds the right passage more often, and lets more in. The core idea is easy: a retriever finds the closest passages by meaning, and the generator answers from them. A plain version fails on both questions, which gives two challenges: find the most relevant passages (the visa question fails there), and make good use of them (the itinerary question fails there). Five knobs on the pipeline answer them, one slide each, with one evidence slide after the third knob (the published contextual-retrieval test). Then the pipeline becomes one custom tool in the harness that returns only the relevant passages, the agent decides when to search, a published poisoning attack shows that five texts among millions can change the answer, both questions are answered with their sources, and the course closes on its one rule.
Running example: the trip planner arrives from the MCP chapter with the shortlist and the trip file, the planning skill with the budget check, one subagent per search, and the providers as MCP servers. None of them holds the traveller's own files: the passport, visa papers, saved guides, and the trip files of past trips. Those are the travel documents. The visa question is about a later trip to Japan; the itinerary question is about the Lisbon trip. The "what if" pill is on the first slide only.
No questions to the room in this chapter.
The slides that were cut, and the backups, are listed in `rag/outline.md`, under "Backups and cut slides".
Bridge: "The traveller now asks the trip planner about their own papers and past trips."

## Backups and cut slides

**Cut on 2026-11-18** (user decision: "No authorization talk, just remove the slide."):

- Two goals (was 3): page `rag/backups/cut-two-goals.md`, block in `rag/backups/outline-blocks.md`. Its second goal came from the architecture deck, where it meant authorization; this chapter leaves authorization out, so that goal left the whole chapter with the slide. The chapter's goal (the correct passages, each with its source, when a step needs them) and the trade-off of a wider search are now said at the end of the notes of "Why not put it all in". The gate card left with it, and its callback on the poisoning slide too. The slides after it moved up by one.

**Backups** (pages kept, not in the talk):

- B-1 One space for images and text (current 10): a second image idea next to the scanned page; knob 4 keeps one image idea, the passport scan. CLIP and the patches of an image encoder leave the talk with it.
- B-2 Where information goes (current 15): the Introduction ends on "Four chapters, one window", which already shows where each chapter puts information; a second table at the end repeats it. Its rows become one sentence each in the notes of the last slide.

**Merges and splits in this restructure** (current slide → where it went, and why; the targets use today's numbering):

- Current 1 "The model has never seen the travel documents" → 1: the visa and itinerary questions replace the two earlier questions; the RAG name and its paper move to 3, where the pipeline is drawn.
- Current 2 "All the travel documents, or three chunks" → 2: the window and the 200,000-token advice stay, with the providers' reviews as the bloat; the three-chunk window leaves (chunks are not defined yet); GOAL and TRADE-OFF are said at the end of its notes (their own slide was cut on 2026-11-18).
- Current 3 "Each text becomes a list of numbers" + current 4 "Close in meaning, close in space" → 4: one idea, a text becomes a point and the retriever returns the closest points.
- Current 5 "Chunk size is a trade-off" → 7, the chunking click: chunking is one technique of knob 1; the 8/16/40 chunker leaves, chunk size goes to the notes.
- Current 6 "Index once, search on every question" → split: the query row becomes the pipeline of 3, the index row becomes the indexing click of 7.
- Current 7 "What the model receives" → 11: the prompt is knob 4.
- Current 8 "Fewer failed retrievals" → 10: the same chart, now after the three knobs that produce its steps; since decision 40 the knob slides carry no numbers, and this slide holds the whole path.
- Current 9 "The number of chunks is a budget decision" → 9: the top-20 result and the takeaway are the last click of knob 3.
- Current 11 "Embed the page as an image" → 11, the images click: the scanned passport is read as a page.
- Current 12 "The agent decides when to search" → 13: the 2-step row leaves (knob 5 already bent the pipeline into a loop); the itinerary chain replaces the hotel-area line.
- Current 13 "The two questions, answered" → 15: the new answers and their sources.
- Current 14 "Five texts among millions" → 14: poisoning, as a general risk, under this title again since 2026-11-18.
- Current 16 "Right information, right time, right amount" → 16: line 1 says each passage comes with its source.
- New: 5, 6, 8, 9 and 12 (and "Two goals", cut on 2026-11-18). All `[added]` in the story, approved by the user on 2026-11-17 (decision 25).

**Earlier cuts** (draft ids of the one-file chapter, with where the point lives now, in brackets):

- Promise and "You can now" close (A2): removed by author decision, 17 November. The course statement is the last slide. No slide mentions the exercises for now.
- Draft R-04 · RAG retrieves the relevant passages and adds them to the window: the pipeline drawing makes the point; the Lewis paper is the citation line. [The core idea is easy]
- Draft R-05 · Five terms describe every RAG pipeline: a definitions table; each term is defined on the slide that first uses it. [The core idea is easy; The retriever searches by meaning; Make the documents easy to search]
- Draft R-07 · One question travels through the whole pipeline: a second pass over the same diagram; the visa question runs through every knob instead. [Five knobs and the knob slides]
- Draft R-09 · Which two of these sentences are closest together: no questions to the room; the "shares a word" point makes the same comparison. [The retriever searches by meaning]
- Draft R-12 · Embeddings miss exact terms such as codes and names: now the hybrid search click (a passport number, a country name). [Search in the right direction]
- Draft R-13 · The embedding model is a choice between quality, cost and speed: the table was an empty placeholder; one sentence in the notes says the same model embeds documents and questions. [Search in the right direction]
- Draft R-14 · A document is split into chunks before it is embedded: the chunking click. [Make the documents easy to search]
- Draft R-16 · Start with fixed-size chunks and change with evidence: one line of advice in the notes. [Make the documents easy to search]
- Draft R-17 · A chunk can lose the context that gives it meaning: the castle card and its repair. [Make the documents easy to search]
- Draft R-18 · The vector store keeps the vector, the chunk text and a link: the indexing click; the fields are one sentence in Linked content. [Make the documents easy to search]
- Draft R-19 · An approximate index keeps search fast on millions of vectors: left the talk in the knobs rework (2026-11-18).
- Draft R-22 · Retrieval fails in two ways: the two challenges replace it. [A useful version is hard]
- Draft R-23 · Keyword search finds the exact terms that embeddings miss: the hybrid search click. [Search in the right direction]
- Draft R-24 · Context added to each chunk reduced failed retrievals: the context-per-chunk note of the chunking click, and the evidence slide. [Make the documents easy to search; Fewer failed retrievals]
- Draft R-25 · A reranker reads the question and a chunk together: the reranking click. [Keep only the relevant passages]
- Draft R-27 · A small set of questions with known answers shows if a change helped: one line in the notes. [Five knobs; Keep only the relevant passages]
- Draft R-28 · The type of data decides the pipeline: the images click. [Give the generator the right goal]
- Draft R-30 · An image embedding is built from patches: left the talk with backup B-1.
- Draft R-31 · A document page is text and layout at the same time: the images click and its notes. [Give the generator the right goal]
- Draft R-33 · The model cannot tell a retrieved instruction from a real one: the poisoning click. [Five texts among millions]
- Draft R-34 · A poisoning attack has two steps: in the notes. [Five texts among millions]
- Draft R-36 · Three kinds of attack use the retrieval path: in the notes. [Five texts among millions]
- Draft R-37 · Defence starts before a document enters the index: in the notes. [Five texts among millions]
- Draft R-38 · A fixed pipeline retrieves once, before the model sees the question: the itinerary column. [A useful version is hard; The agent decides when to search]
- Draft R-40 · The pipeline you built becomes a tool that the agent calls: the tool slab "the five knobs, inside". [The agent decides when to search]
- Draft R-41 · Plain search is enough for small, structured sources such as code: one line in the notes. [The agent decides when to search]
- Draft R-42 · An MCP server gives the agent the search tool, and a skill tells it when to search: the skill is drawn; the search tool is a custom tool in the harness (decision 41). [The agent decides when to search]
- Draft R-43 · Search results are tool results, so they use the budget too: the last click. [The agent decides when to search]
- Draft R-44 · Each technology in this course controls one part of the budget: one sentence per part in the notes. [Right information, right time, right amount]

## 1. Two questions the trip planner can't answer

- **Section**: The problem
- **Title**: Two questions the trip planner can't answer
- **Beat**: what can go wrong
- **Visual**: `clicks: 4`. The "what if" pill of pattern 13 at the top right (x 784 to 868, y 0 to 24), the only pill of the chapter. No illustrative note (decision 31). Left column (x 0 to 520) is the conversation, right column (x 556 to 868) the documents; block 16 reuses this geometry. State 01: the navy agent glyph at the top left with the grey note "trip planner" under it; to its right one row of four small grey tags (ix-tag, ix-done), the kit: "shortlist · trip file", "planning skill", "subagents", "MCP servers" (124 wide); room for a second row of tags under it, empty here. Click 1: under the kit, the head glyph "traveller" and a pale tag (ix-tag with the ix-bar) holding the question in bold over two lines, "Can I travel to Japan" / "with my passport?"; under it a white box "It depends on your nationality." / "Check the entry rules." and the grey note "a general guess, from training". Click 2: in the right column, level with the question, two doc glyphs with bold labels, "passport" and "saved guide · entry rules", and one grey note under them, "never seen in training". Click 3: the first question, the guess and the two glyphs turn grey; under the guess a second pale tag in bold, "Give me an itinerary that fits" / "my preferences from my past trips."; in the right column, level with it, the doc glyph "trip files of past trips" with the grey note "never seen in training". Click 4: the second question and its glyph turn grey; at the bottom a row of two tags with violet bars (pattern 1, as on the loop): "Doesn't know your data" and "Keeps no memory". No citation line.
- **Linked content**: None; the trip planner and its documents are invented (`slides/RUNNING-EXAMPLE.md`).
- **TODO**: Round 3 (narrative): "Two tags from the loop" became "Tags from the loop" (no counted signpost); the page stands on its own, whatever the MCP bridge says. Round 2 review: kit tag "providers" renamed "MCP servers" (also on 16); illustrative note removed; the notes now say the traveller has been to Lisbon before, and the trip file the agent writes for this trip joins the past trips when the trip is over (decision 4 of round 1, Feynman review round 2). The kit geometry is shared with block 16 (one pattern, copied).

## 2. Why not put it all in

- **Section**: The problem
- **Title**: Why not put it all in
- **Beat**: what can go wrong
- **Visual**: `clicks: 3`. No pill. No illustrative note (decision 31). State 01: the trip window of the Introduction (the white window frame, callback, grey slabs bottom to top): "instructions", "tool list", "skill description", "trip request", "shortlists"; the grey cap "CONTEXT" / "WINDOW" on two lines left of the frame, at its foot (under the frame it hit the citation line). Click 1: two violet slabs on top, together 60 high, "hotel reviews" and "map reviews", with the grey note "from the hotels and maps providers". Click 2: the two review slabs turn grey; a tall violet slab "all the travel documents" pushes past the top edge of the window: its lower 40 px sit inside the frame, and the frame is drawn again (no fill) over the slab so its top edge crosses it; the grey note "every question pays for all of it". Click 3: the document slab turns grey; to the right of the window the violet serif line "Under about 200,000 tokens," / "skip retrieval." and under it the grey serif line "Above it, search." Citation line: `Anthropic, Introducing Contextual Retrieval, 2024`.
- **Linked content**: [Introducing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval) (Anthropic, 2024: "If your knowledge base is smaller than 200,000 tokens (about 500 pages of material), you can just include the entire knowledge base in the prompt that you give the model"; prompt caching cuts the cost). Wording checked on the article page on 2026-11-17.
- **TODO**: Goal cut (2026-11-18): the notes end on the chapter's goal (the correct passages, each with its source, when a step needs them) and the trade-off of a wider search, both carried over from the cut slide; the last line "Start with the simplest search." leads into "The core idea is easy". Round 3 (narrative): the reviews are named as near misses for the itinerary question (N1); click 3 opens with the turn "For a small set of documents, putting it all in is still the right call." (S8). Round 2 review: the notes say that 200,000 tokens is a whole window of the Introduction's size, so the advice fits a small set of documents (Feynman); "Put all of it in the window" replaces "Put everything in the prompt"; the "CONTEXT WINDOW" cap is added; the illustrative note and the sizes sentence leave. The slide says no page count: the Introduction's scale says 200,000 tokens is about 200 pages, and the article says about 500; the notes say neither.

## 3. The core idea is easy

- **Section**: The core idea
- **Title**: The core idea is easy
- **Beat**: under the hood
- **Visual**: `clicks: 3`. No pill. Centre, `<RagPipe :stage="$clicks" />` large, about 620 wide. State 01 (stage 0): "question" → the navy agent glyph "generator" → "answer". Click 1 (stage 1): the navy slab "retriever" between question and generator; under it the doc stack "travel documents"; a down arrow "find the k closest" and an up arrow "top-k passages". Click 2 (stage 2): the small stack "passages" on the arrow from retriever to generator; the top arc "question" from the question straight to the generator. Click 3 (stage 3): three grey caps under the drawing, "Retrieve · Augment · Generate", with "RAG" in bold violet left of them. The part added at each stage is violet at its click and navy at the next (the component does this). Citation line: `Lewis et al., Retrieval-Augmented Generation, NeurIPS 2020`.
- **Linked content**: [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401) (Lewis et al., NeurIPS 2020: the name and the retrieve-then-generate pattern). [Retrieval-Augmented Generation for Large Language Models: A Survey](https://arxiv.org/abs/2312.10997) (Gao et al., 2023: "Naive RAG", with the steps indexing, retrieval and generation).
- **TODO**: Round 3 (narrative): opens "Draw it on its own for now" (S2). Round 2 review: the notes open by taking the pipeline on its own, outside the trip planner, and say it becomes one of its tools later (Feynman); "RAG" moved 24 units left, off "RETRIEVE" (in `RagPipe`). Decision 28: the generator and the generalist librarian are set up here.

## 4. The retriever searches by meaning

- **Section**: The core idea
- **Title**: The retriever searches by meaning
- **Beat**: under the hood
- **Visual**: `clicks: 3`. No pill. No illustrative note (decision 31). State 01, a row at the top: a pale box with the entry rule over two lines, "Your passport must be valid for three months" / "after the day you leave.", an arrow to the navy slab "embedding model", an arrow out to "0.021, −0.047, 0.113, …". Click 1: the top row turns grey; under it a grey L-shaped axis (bottom edge at y 362, ending at x 818) and small pale grey background dots; three grey cluster caps, "ENTRY AND PAPERS" (raised to y 112, clear of the circle), "PAST TRIPS", "GETTING AROUND"; navy labelled points, each label with a white halo: in ENTRY AND PAPERS "entry rules · Japan", "passport · current", "passport · old", "visa · earlier trip"; in PAST TRIPS "the area below the castle", "too many hills", "small family hotel"; in GETTING AROUND "passport control is slow" (label above its dot, clear of the dashed line), "tram routes". Click 2: a violet point "question" lands in ENTRY AND PAPERS; a grey dashed line from it to "passport control is slow" with the grey note "shares a word, lands far away". Click 3: a dashed violet circle (r 115) around the question holding "entry rules · Japan", "passport · old" and "visa · earlier trip", each label set towards the centre so it stays inside; "passport · current" sits outside the circle, its label about 25 px clear of the line; beside it "top-k = 3" in bold violet, clear of the circle. No citation line.
- **Linked content**: None. The shared embedding model is a general fact of the method.
- **TODO**: Round 3 (narrative): "A chunk that a search returns is a passage." joins the two terms (N3). `[verify]` (decision 20, story open question 14): the speaker runs the question, the entry rule and "Passport control at arrivals can be slow." through a current embedding model; the question must sit nearer the entry rule than the passport-control line. If not, change the guide line. The positions of the two passports are drawn for the example: the slide claims nothing measured about them. Round 2 visual review: larger circle, labels inside it, axis shortened and raised.

## 5. A useful version is hard

- **Section**: The core idea
- **Title**: A useful version is hard
- **Beat**: what can go wrong
- **Visual**: `clicks: 2`. No pill. No illustrative note (decision 31). State 01: at the top right, `<RagPipe grey bare :halves="$clicks >= 2 ? 'violet' : false" />` large, 640 wide from x 228 (callback; `bare` hides the arrow labels, the arc label and the R·A·G caps, keeps boxes, arrows, box labels and half caps); under it two columns. Left column (x 0 to 340): the pale question tag "Can I travel to Japan with my passport?" in bold; under it three cards stacked, "passport · Date of expiry 02 JUN 2024" first (violet outline), then "saved guide · entry rules" and "visa · earlier trip" (navy); under them a white box "Your passport expired in 2024." Click 1: the left column turns grey; right column (x 388 to 868): the pale question tag "Give me an itinerary that fits" / "my preferences from my past trips." in bold; the grey note "one search"; three straight cards from the past trips, "the area below the castle", "small family hotel", "too many hills"; beside them a full-size cut-out of the itinerary card of pattern 13 (280 wide, x 588 to 868): the cap "ITINERARY" and one row, "hotel", with the dashed empty line. Click 2: the right column turns grey; the two half caps appear on the pipeline in violet, "FIND THE MOST RELEVANT PASSAGES" over the retriever half and "MAKE GOOD USE OF THEM" over the generator half; the cap "TWO CHALLENGES" at the top left, in violet. No lines from the columns to the halves. No citation line.
- **Linked content**: None. The generalist and the specialist librarian come from the speaker's own architecture deck (an idea, no source to cite).
- **TODO**: Round 3 (narrative): no echo of the last line of the space slide at the start; the fourth-place line is cut (N2); click 2 says which failure belongs to which challenge (M2). `[added]` new slide. Round 2 visual review: `RagPipe` gets the `bare` prop (labels at about 11 px left the slide); the half-scale itinerary card becomes a full-size cut-out (decision 32, pattern 13 geometry); the cards are straight. Decision 28: the librarian and the generator point at agentic retrieval here.

## 6. Five knobs

- **Section**: The core idea
- **Title**: Five knobs
- **Beat**: under the hood (the chapter's map)
- **Visual**: `clicks: 5`. No pill. Centre, `<RagPipe grey halves :lit="$clicks" :knob="$clicks" />` large, 700 wide. State 01: the pipeline grey, with the two half caps "FIND THE MOST RELEVANT PASSAGES" and "MAKE GOOD USE OF THEM" in grey. One numbered knob per click, violet at its click and navy after, each with its short label: click 1, knob 1 on the travel documents, "easy to search"; click 2, knob 2 on the arrow question → retriever, "the right direction"; click 3, knob 3 on the arrow retriever → generator, "only relevant passages"; click 4, knob 4 at the top-right corner of the generator, 8 units clear, "the right goal" (the top arc ends on the left third of the generator's top edge); click 5, knob 5 under the arrow generator → answer, centred on it, "a relevant answer" under the answer box. From click 1 the arrow labels "find the k closest", "top-k passages", "passages", the arc "question" and the three caps hide, so the knob labels have room. The half-cap rules split at x 470 and 492, so knob 3 sits under "FIND THE MOST RELEVANT PASSAGES". After click 5 this drawing, small, is the anchor of the knob slides. No citation line.
- **Linked content**: None. The five knobs and the ceiling argument come from the speaker's own architecture deck.
- **TODO**: Round 3 (narrative): the opening picks up "five places" without repeating it, no count signpost; "before any question is asked" is said once, in the bridge. `[added]` new slide. Round 2 visual review: knobs 4 and 5 moved off the generator and the answer box (in `RagPipe`). The knob-to-trade-off mapping is the last click of "Keep only the relevant passages". `[verify]` the `[speaker: …]` line with the speaker, or drop it (story open question 12).

## 7. Make the documents easy to search

- **Section**: Knob 1
- **Title**: Make the documents easy to search
- **Beat**: under the hood
- **Visual**: `clicks: 3`. No pill. `<RagPipe :knob="1" small />` top right. One path from left to right in three columns under the anchor, caps at y 104; each cap is violet at its click, and its column dims (dg-dim) at the next click. State 01: only the title and the anchor. Click 1, cap "TOKENIZATION" (x 0 to 214): the castle line of the trip file as eight token slabs on two rows, "We", "loved", "the", "area" / "below", "the", "castle", "." (violet at this click, the slabs of the Introduction's token picture); the grey note "tokens: pieces of words"; in bold "chunk size is" / "counted in tokens". Click 2, cap "CHUNKING" (x 262 to 590): a grey arrow from the tokens; the trip file of the last Lisbon trip as a page, cut by two violet dashed lines; the index card "We loved the area below the castle." (violet left bar) and under it the violet serif "Which city? Which trip?"; under that one short note, the same card with "From the trip file of the last Lisbon trip:" in bold violet in front of its text, and the grey note "context per chunk". Click 3, cap "INDEXING TIME" (x 630 to 868): a navy arrow from the card into a vertical row of navy slabs "chunk", "embed", "store", joined by arrows; right of it the violet serif "once," and in bold violet "at indexing time", with the grey note "when a document" / "is added". No indexing fields, no knowledge graph, no percentage. Citation line from click 2: `Anthropic, Introducing Contextual Retrieval, 2024`.
- **Linked content**: [Introducing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval) (Anthropic, 2024: a model writes 50 to 100 tokens of context per chunk, embedded with the chunk; the measured gain is on "Fewer failed retrievals"). [Chunking strategies](https://www.pinecone.io/learn/chunking-strategies/) (Pinecone: start with fixed-size chunks with overlap; test sizes from 128 or 256 to 512 or 1,024 tokens). Token scale (a page of text is about 1,000 tokens): the Introduction's slide "The window has a fixed size" and its source. Left the slide (decision 38): the store can also keep fields with each chunk, such as source, type and date, so a search can leave out a replaced passport, and a knowledge graph can link trips, cities and areas for questions with several steps.
- **TODO**: Knobs rework (2026-11-18, decisions 38 and 40): rebuilt around three steps, one per click, as one path a document takes before any question: tokenization (the Introduction's tokens come back; chunk sizes are counted in tokens), chunking with context per chunk as one short note (the evidence slide labels a bar "knob 1 · context per chunk"), and indexing time (each chunk embedded and stored once, when a document is added). The indexing fields, the date field on the old passport and the knowledge graph left the slide; the old passport is now caught by knobs 3 and 5, and "The two questions, answered" names those two. The percentage left the slide and the notes. "The same embedding model" moved to knob 2, with query time. Round 3 (narrative): the indexing click says whatever is indexed can reach the window, which sets up the poisoning slide (S3, user decision: poisoning stays general). Not split (user decision, round 2). `[verify]` the Pinecone range on the page if it goes back into the notes.

## 8. Search in the right direction

- **Section**: Knob 2
- **Title**: Search in the right direction
- **Beat**: under the hood
- **Visual**: `clicks: 3`. No pill. `<RagPipe :knob="2" small />` top right. Centre: the "question" box with the visa question "Can I travel to Japan with my passport?" and its arrow to the navy "retriever" slab (about 300 × 166, top right of the drawing); above the question box the violet serif "every time," with the grey note "at query time" (the serif turns grey at click 1); caps violet at their click, grey after. Click 1, cap "QUERY REWRITING": the question splits into two violet tags, "current passport, date of expiry" and "entry rules for Japan". Click 2, cap "ROUTING" in the gap between the two tags and the retriever box, between the two arrows: the tags turn navy; three small doc glyphs "identity papers", "past trips", "saved guides"; violet arrows from the two tags to "identity papers" and "saved guides"; "past trips" stays grey; under the box the grey note "or a provider, over MCP". Click 3, cap "HYBRID SEARCH", under the rewritten tags: two bars, "by meaning" and "by exact words", merging into one list; right of the list the grey note "a passport number," / "a country name". No percentage. No citation line (no sourced fact is left on the slide).
- **Linked content**: [Introducing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval) (Anthropic, 2024, background: BM25 finds exact matches of unique identifiers or technical terms; the measured step of adding it is on "Fewer failed retrievals").
- **TODO**: Knobs rework (2026-11-18, decisions 39 and 40): state 01 says this is query time: the traveller's message is embedded every time a question comes in, with the same embedding model as the documents, set against indexing once on knob 1 ("every time, at query time" on the slide); the percentage, its notes sentence and the citation line left. Round 3 (narrative): opens on the question before the search (S1). `[added]` new slide. Round 2: the itinerary split now says the second search needs the area from the first, so the chain waits for the agent (Feynman); the ROUTING cap moved (visual).

## 9. Keep only the relevant passages

- **Section**: Knob 3
- **Title**: Keep only the relevant passages
- **Beat**: under the hood
- **Visual**: `clicks: 4`. No pill. `<RagPipe :knob="3" small />` top right. At the top, a short strip: the navy "retriever" slab, the arrow with a stack of passages, the generator glyph at x 420; caps violet at their click, grey after. Click 1, cap "RERANKING": many thin grey cards narrow to two violet ones, "passport · current" on top and "saved guide · entry rules"; "passport · old" falls under a dashed cut line; the grey note "reads the question and each passage together";. From click 2 the reranking panel dims (dg-dim). Click 2, cap "COMPRESSION": one long note "trip file · last Lisbon trip" with one line marked in violet, "We loved the area below the castle."; it dims from click 3. Click 3, cap "CORRECTIVE RETRIEVAL": the card "saved guide · tram routes" gets a violet cross; a violet dashed arrow back to the retriever, with the grey note "every grade low: search again" above the dashed line at x 300 to 520; cross and arrow turn grey at the next click. Click 4: under the drawing the violet serif takeaway "Search wide, pass on few." Citation line from click 1: `Anthropic, Introducing Contextual Retrieval, 2024`, with ` · Yan et al., Corrective Retrieval Augmented Generation, 2024` added at click 3.
- **Linked content**: [Introducing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval) (Anthropic, 2024: reranked contextual embeddings and contextual BM25 the top 150 chunks reranked, the top 20 kept; "Passing the top-20 chunks to the model is more effective than just the top-10 or top-5"; the metric is 1 minus recall@20, failed retrievals, not answer quality; the measured step of reranking is on "Fewer failed retrievals"). [Corrective Retrieval Augmented Generation](https://arxiv.org/abs/2401.15884) (Yan et al., 2024, arXiv: a lightweight retrieval evaluator scores the retrieved documents and returns a confidence degree that triggers different retrieval actions; large-scale web searches extend poor results).
- **TODO**: Knobs rework (2026-11-18, decision 40): the percentage left the slide and the notes; "Even without the date field" left with the date field. Round 3 (narrative): opens on "that list" (S1); the reranker catches the old passport even without the date field (S6); the list of all five knobs at the end became one sentence on knob 3 and the trade-off (S5); since the goal cut (2026-11-18) that sentence picks up the trade-off said at the end of "Why not put it all in". `[added]` new slide; current 9's takeaway and top-20 result merge here. Round 2 fixes: the corrective note no longer contradicts the reranking click ("every grade low: search again"; Feynman must); the reranking panel dims, the corrective step is violet, the strip is shorter (visual). `[verify]` Corrective RAG against the paper (story open question 9): the abstract, read on 2026-11-17, describes the evaluator and the web-search extension; the "search somewhere else" line in the notes rests on that. Departure from the story: the takeaway reads "Search wide, pass on few.", because `ai-phrases.md` flags the three-part line.

## 10. Fewer failed retrievals

- **Section**: Knobs 1 to 3
- **Title**: Fewer failed retrievals
- **Beat**: under the hood (published evidence)
- **Visual**: `clicks: 3`. No pill (published evidence). `<RagPipe :knob="$clicks" small />` top right: no knob violet in state 01, then knob 1, 2 and 3 at each click. Left (66 %), the evidence card (`ix-ev` figure) with the cropped original chart `/images/rag/contextual-retrieval-results.png`, large: inner viewBox `320 46 1570 840`, cut at the bar baseline so the chart's own axis labels (about 7 px) leave; the two bars after the first veiled white, and a violet ring that moves to the bar being said (493,116 · 1250,372 · 1485,481 · 1720,596). Caption under it: "failed retrievals: the right passage is not in the top 20". Right, below the anchor, one number per click in serif, violet while it is said and grey after, each with a grey label: state 01 "5.7%" / "embeddings alone"; click 1 "3.7%" / "knob 1 · context per chunk"; click 2 "2.9%" / "knob 2 · + keyword search"; click 3 "1.9%" / "knob 3 · + reranking". Citation line: `Anthropic, Introducing Contextual Retrieval, 2024`.
- **Linked content**: [Introducing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval) (Anthropic, 2024: failure rate of top-20 retrieval 5.7% with embeddings, 3.7% with contextual embeddings, 2.9% with contextual embeddings and contextual BM25, 1.9% with reranking added; 35%, 49% and 67% fewer failed retrievals than embeddings alone).
- **TODO**: Decision 40 (2026-11-18): the only slide of the chapter that keeps the improvement percentages; the knob slides carry no numbers. Round 3 (narrative): opens on what the provider measured, with no echo of "the same published test". Decision 27: one evidence slide after knob 3, the whole path, the cropped original chart. Round 2: the crop ends at the bar baseline and the figure is 66 % wide (visual must); the notes open on the provider's test without a signpost. The in-bar values of the published chart stay small; the right column carries the numbers.

## 11. Give the generator the right goal

- **Section**: Knob 4
- **Title**: Give the generator the right goal
- **Beat**: under the hood
- **Visual**: `clicks: 4`. No pill. No illustrative note (decision 31). `<RagPipe :knob="4" small />` top right. Centre: the navy generator glyph and, left of it, the window it receives, with the grey cap "WINDOW" above it; caps violet at their click, grey after. Click 1, cap "INSTRUCTIONS": at the bottom of the window the navy slab with three lines, "Answer from the passages." / "If they don't hold the answer, say so." / "Name the source of each claim." Click 2: above it two passage slabs with small source tags, "passport · current" and "saved guide · entry rules"; on top the violet slab "question" with the grey note "last, after the passages"; the slab turns navy at the next click. Click 3, cap "IMAGES": the current passport as a scanned page (drawn frame, the grey cap "PASSPORT" in its header, "Date of expiry 14 MAR 2031"), with an arrow straight into the generator. No score on the slide (decision 35). Click 4, cap "FINE-TUNING" under the scan: a grey slab with the grey note "training on your domain: rarely first". Citation line from click 2: `Anthropic, Prompting best practices, 2026`, with ` · Faysse et al., ColPali, ICLR 2025` added at click 3.
- **Linked content**: [ColPali: Efficient Document Retrieval with Vision Language Models](https://arxiv.org/abs/2407.01449) (Faysse et al., ICLR 2025: ViDoRe, average nDCG@5 81.3 for ColPali against 67.0 for the best text pipeline, table 2; the score measures finding the right page). [Prompting best practices, long context prompting](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) (Anthropic docs, read 2026-11-17: "Place your long documents and inputs near the top of your prompt, above your query, instructions, and examples."; "Queries at the end can improve response quality by up to 30 percent in tests"). The middle is read worst: the Introduction's slide of that name and its source.
- **TODO**: Round 3 (narrative): the images click reads the page for the generator first, then the search gain (S7); the fine-tuning reason that repeated the first slide is cut, on the slide too (N7). Merge: the prompt of current 7 and the page image of current 11; the ColPali screenshot leaves (drawn scan instead). Round 2: 0.81 and 0.67 left the slide (decision 35, Feynman); since the knobs rework (2026-11-18, decision 40) they left the notes too and stay in Linked content; the citation line names the prompting advice too (visual). The architecture deck says "goal and skills"; in this course a skill is a procedure file, so the slide says "goal". Fine-tuning is one grey click (story default, open question 10).

## 12. Check the answer

- **Section**: Knob 5
- **Title**: Check the answer
- **Beat**: under the hood
- **Visual**: `clicks: 3`. No pill. `<RagPipe :knob="5" small />` top right. Centre: the end of the pipeline drawn large, a navy "retriever" slab, an arrow to the navy generator glyph, an arrow out to an "answer" box; caps violet at their click, grey after. The drawing sits about 40 px lower than in round 1, so nothing reads as the caption of the corner anchor. Click 1, cap "SELF-REFLECTION": in the answer box the draft "Your passport expired in 2024."; above it the passage card "passport · old", with the grey note "its only source" to the left of the card; a grey cross on the draft. Click 2: under the draft a small checklist, "After each search: relevant? enough to answer?" / "If not: what is missing? Search again." Click 3, cap "AGENTIC RAG": the checklist turns grey; a violet arrow from the answer back to the retriever, with "again" in violet serif: the straight pipeline bends into a loop. Citation line: `Asai et al., Self-RAG, 2023`.
- **Linked content**: [Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection](https://arxiv.org/abs/2310.11511) (Asai et al., 2023, arXiv: one language model decides when to retrieve passages and uses reflection tokens to assess the retrieved passages and its own output). The checklist and "better to search twice" are the speaker's architecture deck, paraphrased; no source to cite.
- **TODO**: Knobs rework (2026-11-18): the date field left knob 1, so the card reads "passport · old" (as on the space and on knob 3) and the notes say the old passport expired that year. Round 3 (narrative): opens "Knob five sits between the draft and the traveller." (S1); click 3 sets the model's searches against corrective retrieval's fixed step (N5), drops "the pipeline becomes a tool" (N4) and picks up the itinerary chain (M2). `[added]` new slide. Round 2: click 1 says how self-reflection differs from corrective retrieval (Feynman nice). `[verify]` Self-RAG against the paper (story open question 9); the abstract was read on 2026-11-17; check whether the citation line should name the peer-reviewed venue (the arXiv page lists none). Decision 28: the librarian and the generator pay off here and on the next slide.

## 13. The agent decides when to search

- **Section**: In the agent
- **Title**: The agent decides when to search
- **Beat**: solved
- **Visual**: `clicks: 4`. No pill. State 01, the loop of the Introduction (callback, grey): the head glyph "traveller", "trip request" and "itinerary" to and from the agent glyph "model", the top arc "asks for a tool", the bottom arc "tool result", the grey serif "again" / "and again" between the arcs, the dashed frame with the cap "HARNESS" (x 340 to 580). Inside the harness, grey slabs for what earlier chapters gave the agent: "file tool", "runs code", "subagents", and "clients" with a grey line out to a grey dashed outline outside the harness, cap "MCP SERVERS", holding "flights · hotels · calendar" / "weather · maps" (the providers, as the MCP chapter's "Host, client, server" draws them). Click 1: inside the harness, under "subagents", the violet slab `search_travel_documents` / `(query)` (navy from click 2); a grey line to the grey note "a custom tool," / "the five knobs inside" right of the harness; under the harness the grey note "returns only the relevant passages", with "relevant" in bold violet (navy from click 2). No MCP server, client or server for this tool. Click 2: lower left of the model a violet doc glyph "planning skill" (labels left of it) with the grey note "when to search", and an arrow to the lower left corner of the model. Click 3: the skill glyph turns navy; right of the harness, under the note, three numbered calls in violet, "1 past trips: what we liked", "2 saved guides: that area", "3 hotel search, in that area". Click 4: the calls turn grey; at the bottom left in bold violet "Search results are tool results." / "They spend budget too." No citation line.
- **Linked content**: [Retrieval](https://docs.langchain.com/oss/python/deepagents/retrieval) (LangChain docs, deep agents). [Why grep beat embeddings in our SWE-bench agent](https://jxnl.co/writing/2025/09/11/why-grep-beat-embeddings-in-our-swe-bench-agent-lessons-from-augment/) (Jason Liu, 2025, lessons from Augment): plain text search, the kind coding agents run over files, works well for code with exact names, and less well for prose. [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) (Anthropic, 2025-09-29: agents can load data just in time with tools). The host, client and server roles of the providers' MCP servers: the MCP chapter, "Host, client, server" (`parts/05-mcp.md`).
- **TODO**: Knobs rework (2026-11-18, decision 41): search_travel_documents is a custom tool in the harness that does the retrieval; the MCP server outline, its cap and the new client left the drawing and the notes, and the workshop pointer no longer names an MCP server; the providers' MCP servers stay grey as earlier tools. The tool returns only the relevant passages (a grey note with "relevant" in violet, one sentence in the notes); the budget click opens on "Even relevant passages add up". The knowledge-graph link left the chain with knob 1's graph. Round 3 (narrative): the bridge asks in general what happens when a stranger can add documents to an index, since poisoning stays general (user decision). Round 2: the hotel and map reviews pay off at click 4; "This is the specialist librarian." is cut; the bridge leads to poisoning. `[verify]` the plain-text-search line in Linked content against the jxnl article. `[verify]` the workshop pointer with the speaker or drop it (story open question 13). The five searches of 20 passages are an example, said as one.

## 14. Five texts among millions

- **Section**: In the agent
- **Title**: Five texts among millions
- **Beat**: what can go wrong
- **Visual**: `clicks: 3`. No pill. State 01: under the title, left, a grid of small pale grey dots with the bold label "an index" and the grey note "millions of texts"; a grey arrow to a window frame (cap "WINDOW") holding grey slabs "instructions", "passage", "passage". Click 1: five dots of the grid turn coral; right, "5 poisoned texts" in bold dark coral with the grey note "for one target question". Click 2: a coral slab "poisoned text" enters the window on top; right, "90%" in large dark coral serif with "attack success rate" in bold. Click 3: the coral elements fade to 50% opacity (still coral); under the drawing the violet serif line "A poisoned text reaches the window like any other passage." Citation line from click 1: `Zou et al., PoisonedRAG, USENIX Security 2025`. The only coral of the chapter.
- **Linked content**: [PoisonedRAG](https://arxiv.org/abs/2402.07867) (Zou et al., USENIX Security 2025: 5 malicious texts per target question injected into a knowledge database of millions of texts, about 90% attack success rate). [RAG data poisoning](https://www.promptfoo.dev/blog/rag-poisoning/) (Promptfoo: three kinds of attack; further reading only).
- **TODO**: Goal cut (2026-11-18, user decision): the title "Only approved information" became "Five texts among millions", the slide's earlier title; the gate card callback left state 01, and the drawing moved 36 units up with the last line at y 312; the slide is a general risk with no goal attached. The notes and the last line claim only what the slide shows: the poisoned text reaches the window like any other passage, and the model reads it next to the real ones; the notes do not end on the title. The defence sentences left with the goal. The page file keeps its slug `14-only-approved-information.md`, so `rag/slides.md` stays unchanged. Round 3 (narrative): state 01 names the index and the window, with no echo of the bridge. No split (user decision). The callbacks to the MCP chapter's ticket and to the Skills slide "Read a skill before you install" assume those stay in their chapters.

## 15. The two questions, answered

- **Section**: In the agent
- **Title**: The two questions, answered
- **Beat**: solved
- **Visual**: `clicks: 2`. No pill. No illustrative note (decision 31). The geometry of the first slide, grey (callback): the agent glyph "trip planner" and its kit row (with "MCP servers"), the traveller glyph and the two question tags at the same places; the guess, the doc glyphs and the two tags of the loop are not drawn. State 01: in the second row of the kit, one new violet tag `search_travel_documents`. Click 1: the new tag turns navy; under the visa question, where the guess was, a white box with the violet answer "Yes. Your passport is valid until March 2031." / "The guide asks for three months after you leave." and two small grey source tags, "passport · current" and "saved guide · entry rules". Click 2: the first answer turns navy; in the right column the itinerary card of pattern 13 at 0.8 scale (`translate(606 84) scale(0.8)`, the pattern's rows and rule, text at 16 px so it renders near 13 px), cap "ITINERARY": "flights" a short navy bar, "hotel" in violet with "below the castle", "day 1" to "day 4" short navy bars, "total cost" a short navy bar; no amounts; under the card the source tag "trip file · last Lisbon trip" with a violet bar; a thin violet line from the itinerary question to the hotel row. No citation line.
- **Linked content**: None. The answers and their sources are the invented documents of the header.
- **TODO**: Knobs rework (2026-11-18): the date field left knob 1, so the visa answer names two knobs that could each stop the old passport, the reranker and the check on the draft. Goal cut (2026-11-18): click 2 says both answers come from current passages and name their sources, with no goal talk. Round 3 (narrative): the last line is the filled itinerary, so the course rule is said once, on the next slide (S9). Round 2: kit tag "MCP servers"; the itinerary card follows pattern 13's geometry, scaled uniformly (decision 32), so the source tag moves under the card; "One sentence holds the whole course." is cut (Feynman). Kit geometry copied from block 1.

## 16. Right information, right time, right amount

- **Section**: Course close
- **Title**: Right information, right time, right amount
- **Beat**: remember
- **Visual**: `clicks: 3`. No pill. No illustrative note (decision 31). State 01, the callback of pattern 13, grey: left, the head glyph "traveller" and the trip request card, "Plan a 4-day trip to Lisbon in May" / "for two people, for at most 1,500 euro."; right, the itinerary card of pattern 13 with its exact geometry (x 550, y 40, w 280, h 300, rows at y 106 to 266, rule at 290, total at 320), complete: "flights", "hotel" with "below the castle", "day 1" to "day 4" as short bars, under the rule "total cost" with "within 1,500 euro"; the small grey cap "REMEMBER" under the trip request card. Each line sits under the cap, violet at its click and grey at the next. Click 1: the hotel row turns violet; left of the card (x 372 to 542, y 150) the small source tag "trip file · last Lisbon trip" with a thin grey line to the hotel row; line 1 "Right information: what answers, with its source." Click 2: the hotel row and line 1 turn grey; under the first tag (y 180) a small violet tag "planning skill: search first" with a thin grey line to the hotel row; line 2 "Right time: when the step needs it." Click 3: that tag and line 2 turn grey; the flights and hotel rows and the total line turn violet; line 3 "Right amount: what the answer needs, no more." No citation line.
- **Linked content**: [Context Engineering for AI Agents: Lessons from Building Manus](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus) (Manus, 2025-07-18: the closing thought).
- **TODO**: Round 3 (narrative): the opening is plain (N6); the chapter recap moved to state 01, where the complete itinerary is shown, in course order with the Introduction's shortlist and trip file (S10). `[verify]` the closing words of the Manus article ("the agentic future will be built one context at a time") and that the URL is the article the notes mean. The rows of "Where information goes" (backup B-2) are now one sentence each in the notes. Departure from the story: the three remember lines are shorter ("what answers, with its source" since the goal cut of 2026-11-18; "when the step needs it"; "what the answer needs, no more"), to stay near the 20-word budget and drop the three-part list "passages, options and lines". The page ends on the Manus line; "That is the end of the course. Questions are welcome." leaves (flagged in `ai-phrases.md`); the speaker closes in their own words.
