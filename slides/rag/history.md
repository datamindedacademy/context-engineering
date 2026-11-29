
- 2026-11-23, section A (slides 1 to 9), first write: pages, notes and components built from the cards and the writer notes. Ticket `sweater-return`; second policy `return-labels` (the reply needs how the return works); past case `2026-01-18-return-2050` (a return accepted under the 30-day rule). New components: RagTicket, RagGenericReply, RagPasteAll, RagOneSearch, RagGetPay, RagJustATool, RagMeaningWords, RagPipeline (shared), RagNearMiss.
- 2026-11-23, section C (slides 17 to 23), first write: pages, notes and components built from the cards and the writer notes. Small, stable page: the hand-over rules (`policies/escalation.md`, proposed); exact field: order 2050, measured with the exercise's search (88th by meaning); the closed-ticket test measured on the 30 past cases closed in 2026 (22 of 30 in the top 3, the three returns missed). New components: RagPromptOrIndex, RagPlainSearch, RagThreeQuestions, RagBackToTicket, RagTestTickets, RagRemember.
- 2026-11-24, feedback round 2: the near miss slide (was 10) removed with its notes, card and component (RagNearMiss); slides 11 to 32 renumbered to 10 to 31 (Extras now 24 to 31); headings below use the new numbers, entries before this round keep the numbers of their day. The four moves diagram (DgFourMoves) and its label removed from the chapter (slide 3, the only one that showed it). The customer's name removed from slides 1, 2, 3 and 21 ("a customer's ticket" under the quote) and from the notes. Windows checked on every slide: the unlabelled new-past-case slab of slide 2 removed; the tool call slab removed where the search is not the point (25, 28).
- 2026-11-27, slide action points: the Extras divider (was 24) deleted with its notes and card; the Extras (25 to 31) and the flowchart "Three questions decide if you need an index" (20) moved to `extras/pages/` and `extras/notes/` with their numbers kept, their `notes:` paths fixed and their cards in `extras/outline.md`, for an extras file at the end of the deck; "Test the search on your own closed tickets" (was 22) deleted with its notes and card (the testing approach is said only in the Introduction and at the end of the deck); slides 21 and 23 renumbered to 20 and 21, the flow is now 1 to 21. Headings below: slides in the flow use the new numbers, moved slides are under "Moved to extras" with their kept numbers. Source lines: removed on slide 3 (our drawing), kept on slide 16 (the source's own numbers); no other slide in the flow had one. Chapter now about 33 min.
- 2026-11-27, slide action points and exercise review (second pass): new slide 9 "An embedding turns a text into a vector" (RagVector) before "Index once, search every time"; new last slide 23 "Exercise: give the support agent a search" (RagExercise), the lead-up to the exercise; slides 9 to 21 renumbered to 10 to 22 (headings below use the new numbers; entries before keep the numbers of their day). Speaker notes and cards corrected against the exercise (`exercises/1-rag/`, `exercises/data/`, `solutions/1-rag/`): old paths (`store/search.py`, `rag_exercises.md`, `solutions/rag/tools.py`, the fixtures branch) replaced; ranks remeasured on the exercise index, where the archived 14-day returns page is in the policies; "query time" is "search time" everywhere (RagPipeline cap SEARCH TIME). Chapter now about 36 min.

- 2026-11-29, polish: slides 6, 8, 9, 14, 17, 20 and 22 use the canvas better: larger drawings and text, centred between the title and the footer (RagClassic, RagMeaningWords, RagVector, RagEmbedding, RagFailedRetrievals, RagPlainSearch), and the column drawings of the remember slide the same size (RagRemember). Words, clicks and layout unchanged. Why: presenter, polish pass after the simplification (empty areas, uneven spacing).

- 2026-11-29, polish, third pass: slide 23 (the exercise) made shorter and more visual, in one form with the Skills exercise slide: each step a few words with a small drawing of the chapter; the viewer rows became one tag with the path, the command and one grey line; the step details stay in the notes. Why: presenter, fewer words and a family look for the exercise slides.

## 1. The generic reply
- 2026-11-23, section A fixes: the reply drops into the window as a slab, with an arrow to its words (Mario's order); window height 262 like slides 2 and 3; customer line cut to the name (visual and Feynman reviews).
- 2026-11-24, feedback round 1: title cut to one line; notes drop the old 14-day rule; numbers rule applied.
- 2026-11-27, slide action points and exercise review: title "The model knows only its training, not this store": the chapter opens from the Introduction's "A model only writes text"; the Introduction's training slab under the reply at click 1 ("nothing of this store"); THIS STORE moved down to make room; notes open on the limit and frame RAG as the model using your own data, and say what the bare agent did in the trainers' runs.
- 2026-11-29, simplification: the note "nothing of this store" and the two source lines are gone (the notes name both sources); a short arrow joins the training slab to the reply; each store fact is a tag with a doc glyph under the cap THIS STORE'S DOCUMENTS; the past case reads "emails a free return label" so it fits its tag. Why: presenter, draft 3 approved.


## 2. Paste it all in
- 2026-11-23, section A fixes: two grey look-alike rows (archived 14-day page, refused 2024 case) beside the lit passage at click 2; a new past case drops onto the pile at click 3; window height 262; citation line for the exercise sizes (both reviews).
- 2026-11-24, feedback round 1: title cut to one line; look-alikes are the size guide and the holiday returns page (no archived page); about 45 policy pages; exercise citation line deleted.
- 2026-11-24, feedback round 2: the unlabelled slab of a new past case (click 3) removed; at click 3 only the bracket turns violet with its note.
- 2026-11-27, slide action points and exercise review: trimmed: two clicks, no look-alike outlines, no look-alike note, no "read again on every turn" note (said in the notes); size "about 31,000 tokens" (the viewer's count in EX 2, was about 25,000); notes name the old 14-day page among the look-alikes and the README as source (RagPasteAll).
- 2026-11-27, review of the second pass: the documents are drawn inside the instructions slab, which grows at click 1 (as EX 2 does it), not as slabs above the ticket (RagPasteAll).
- 2026-11-29, simplification: the grey lines under the size and under the passage removed (one bold line each; what they said is in the notes).

## 3. One search, two passages
- 2026-11-23, section A fixes: title and headline "One search brings in only the passages this ticket needs"; no query text on the slide (the exercise query returns other pages); labels passage "free, by email" (no second "14 days"); history line shortened (Feynman review).
- 2026-11-24, feedback round 1: title cut to one line; history line replaced by the Source line of Lewis et al. (May 2020), history in the notes; small DgFourMoves with load it just in time lit at click 3.
- 2026-11-24, feedback round 2: small DgFourMoves and "load it just in time" removed (bloat); the notes name the move in one sentence; customer's name replaced by "a customer's ticket".
- 2026-11-27, slide action points: Source line of Lewis et al. removed (the drawing is ours, not the paper's); the notes keep the paper and its link.
- 2026-11-27, slide action points and exercise review: caption line "a search brings in your own documents, the model answers from them" (the frame of the opening); notes say how RAG lets the model use your own data; data paths updated.
- 2026-11-27, review of the second pass: caption line shortened to "the model answers from your own documents" (it wrapped).
- 2026-11-29, simplification: the query sub line in the tool call and "with sources" under "3 passages" removed; the tool call slab is one line.

## 4. What it provides
- 2026-11-23, section A fixes: third gain "Grows without filling the window" replaces "Current answers", which contradicted the index cost; notes define the index and give the third cost an example (Feynman review).
- 2026-11-24, feedback round 1: title "A small window, but the search decides"; columns WHAT IT PROVIDES and WHAT TO KEEP IN MIND, three short items, sub lines optional (RagGetPay).
- 2026-11-24, feedback round 2: title "What RAG gives you and what it depends on"; every item one plain statement that continues its column heading, no sub lines; notes follow the new wording.
- 2026-11-27, slide action points and exercise review: notes: about 31,000 tokens (was 25,000).
- 2026-11-27, review of the second pass: notes map the three points to the parts: the first to Part 2, the second to refining and Part 3, the third to advanced C of the exercise.
- 2026-11-29, simplification: the six sentences became a 3 x 2 grid, each cell a small drawing and one short bold line (component RagGetPay rebuilt in SVG: a small window with two passages; a passage with its source; many documents, the same window; a search that misses a passage; a changed document and its index; a person whose document enters the window, coral); the full sentences are in the notes already. Why: presenter, draft 4 approved (the form for every list of text tags).


## 5. Part 1 divider
- 2026-11-24, feedback round 1: divider notes follow the new Part 1 order, about 9 min.
- 2026-11-27, slide action points and exercise review: notes add the embedding slide and say search time; about 8.5 min.
- 2026-11-27, review of the second pass: notes: Part 1 ends on a first RAG that works; the near miss comes with Embedding in Part 2.

## 6. Retrieve, then generate
- 2026-11-24, feedback round 1: new slide "Retrieve first, then generate": classic RAG with generic labels (new component RagClassic); the 2020 design in the notes.
- 2026-11-29, simplification: the grey labels "with the question" and "from the passages" removed (the notes say both).

## 7. Just a tool
- 2026-11-23, section A fixes: title and headline "To the model, RAG is one more tool: it writes the query and sees only the passages"; source pills 13px; query arrow grey once done; notes drop the Self-RAG quote and the terms explained later (both reviews).
- 2026-11-24, feedback round 1: moved after the classic RAG slide; title "To the model, RAG is just a tool"; notes say the retrieval is hidden behind the tool.

## 8. Meaning, not words
- 2026-11-23, section A fixes: cap then note in both labels; "return" bold at click 2; consultant comparison replaces the clerk (both reviews).
- 2026-11-24, feedback round 1: title cut to one line.
- 2026-11-27, slide action points and exercise review: query box rendered and fixed: it had a smaller height than the passage box, its closing quote touched the right edge, and the arrows left from its corners; now the passage box's height and line, 272 wide, arrows from its right edge (RagMeaningWords); Bridge leads to the embedding slide.
- 2026-11-27, review of the second pass: notes point the near miss to Embedding in Part 2.
- 2026-11-29, simplification: the four grey notes removed ("the query", "policy: returns", "no word in common", "close in meaning"); each search keeps its cap.

## 9. An embedding is a vector (new)
- 2026-11-27, slide action points and exercise review: new slide "An embedding turns a text into a vector": a word, the embedding model and its vector; the notebook's words as points (PCA of the course model, measured); the similarity of three pairs (0.76, 0.51, 0.63, measured with the notebook's function). No candidate figure used: the notebook's own words explain the exercise better (RagVector).
- 2026-11-27, review of the second pass: the plot uses the notebook's 16 words (recomputed PCA); cap "THE NOTEBOOK'S WORDS: CLOSE IN MEANING, CLOSE TOGETHER"; pairs sorted high to low; a grey line says what a low value means (RagVector).
- 2026-11-29, simplification: the grey footnote on low values and the middle pair ("Can I send it back?" · the returns rule) moved to the notes; two pairs left; the map cap cut to "CLOSE IN MEANING, CLOSE TOGETHER"; "a vector of 384 numbers" cut to "384 numbers".

## 10. Index once, search every time
- 2026-11-23, section A fixes: RagPipeline build shows each click's parts violet, navy after; a grey source dot on each passage; notes name the dots in the index and carry the consultant comparison (both reviews).
- 2026-11-24, feedback round 1: title "Index once, search every time".
- 2026-11-24, feedback round 2: the Bridge now says in one sentence that a first RAG is easy but its results are not always the right passage, into Part 2.
- 2026-11-27, slide action points and exercise review: renumbered 9 to 10; cap SEARCH TIME (was QUERY TIME, RagPipeline); notes say search time and point back to the embedding slide for the vector.
- 2026-11-29, simplification: the grey notes beside the row caps removed (page key `pipeline: { indexingNote: '', queryNote: '' }`; RagPipeline unchanged).

## Removed: The near miss (was 10)
- 2026-11-23, section A fixes: the differing words ("14 days", "30 days") bold; "closeness" before each score and explained in the notes; result 1 violet at its click; consultant comparison (both reviews).
- 2026-11-24, feedback round 1: renamed The near miss; the near miss is the size guide (first) against the returns rule (seventh), no scores, no archived page; exercise citation line deleted (RagNearMiss).
- 2026-11-24, feedback round 2: removed (time); its measurement and the near miss definition moved to the Embedding notes and card.

## 11 to 17. Designing a good RAG (section B, was 10 to 16)
- 2026-11-23, section B, first write: divider notes with the part's takeaways; 11 uses RagPipeline large with the four markers one per click; new components RagChunking, RagEmbedding, RagHybridSearch, RagReranking, RagFailedRetrievals. Chunking uses the returns pages of the near miss (cut every 200 characters, then the archived chunk with its context); hybrid search and reranking show lists measured on the exercise index ("final sale"; "how many days to return an item", reranked); 16 redraws the creators' four steps (5.7, 3.7, 2.9, 1.9%). "Search with a question" sits in the embedding notes, "filter by status" in the chunking and reranking notes (writer notes).

## 11. Part 2 divider
- 2026-11-24, feedback round 1: divider notes use the general component names and the slide pattern.
- 2026-11-27, slide action points and exercise review: notes: the filter on a field next to reranking; about 12.5 min.
- 2026-11-27, review of the second pass: notes: testing sentences removed.

## 12. The components you can tune
- 2026-11-23, section B fixes: the pipeline returns grey (a callback), each component violet at its click, grey after; the notes no longer say the first RAG had hybrid search and reranking (both reviews).
- 2026-11-24, feedback round 1: title cut to one line; the pipeline says "search method" and "refining"; notes use the general names (RagPipeline).
- 2026-11-24, feedback round 2: notes no longer refer to the near miss slide.
- 2026-11-27, slide action points and exercise review: notes: refining is a filter on a field and reranking; the way to test a component comes from advanced D, not the notebook; search time.
- 2026-11-27, review of the second pass: notes: the testing sentence (advanced D) removed.
- 2026-11-29, simplification: the grey notes beside the row caps removed, as on slide 10 (page key only).

## 13. Chunking
- 2026-11-23, section B fixes: notes cut the SEC-filing example (a parallel example) and define front matter (Feynman review).
- 2026-11-24, feedback round 1: title "Chunking: one idea per chunk"; new first band on why chunk at all; the context example is a size guide chunk, not the archived page; 4 clicks (RagChunking).
- 2026-11-24, feedback round 2: one grey line at click 3, "Chunking methods differ, and so do the results."; notes say the exercise notebook shows the methods.
- 2026-11-27, slide action points and exercise review: notes: step 1 of the notebook shows three chunking methods; `HeadingChunking` named as the exercise index's chunking.
- 2026-11-27, review of the second pass: the methods line moved under "the rule stays whole", at body contrast, one line; the last band moved down; context line "From the size guide;"; testing sentence removed from the notes (RagChunking).
- 2026-11-29, redrawn: why chunk, as points on a vector plane (the question; the whole page one blurred point far from it; the chunks as separate points, the answering one next to the question), the page that splits into chunks, and two small neutral choices: where to cut (fixed size, by heading) and what the search returns (the chunk, or its document). The 200-character cut, the cross and tick, and the context line left the slide; notes rewritten for the new clicks (the contextual chunk stays in the notes); notes of the Part 2 divider and "One test" no longer point to the context line on this slide. Why: presenter, draft 2 of the chunking redraft approved.

## 14. Embedding
- 2026-11-23, section B fixes: note "An embedding places by topic. 14 and 30 days sit together."; rule adds "Check dates and status in code"; notes drop the claim that nothing after the embedding can find a far chunk (false with hybrid search) and shorten "search with a question"; the query point sits next to the returns pages (both reviews).
- 2026-11-24, feedback round 1: title cut to one line; the map shows the query nearer the size guide than the returns rule; rule tag without the date check (RagEmbedding).
- 2026-11-24, feedback round 2: the rule tag says "Models differ, and so do the results: choose for your language, and test it."; notes introduce the query and define the near miss (the slide that did is gone) and say the notebook shows a few models.
- 2026-11-27, slide action points and exercise review: ranks remeasured on the exercise index with the archived page in it: size guide 2nd, returns 8th (were 1st and 7th, archived page left out); the notes say the archived 14-day page is 1st and point to refining; the notes no longer say the notebook compares embedding models.
- 2026-11-27, review of the second pass: a small grey point "old page · 1st" shows the first result; the rule tag ends at "choose for your language"; testing sentences removed from the notes (RagEmbedding).
- 2026-11-29, simplification: the two-line note beside the map removed (what the model decided is in the notes); the rule tag cut to "Models differ: choose for your language." and moved up; clicks unchanged (click 2 turns the near miss coral).
- 2026-11-29, polish, second pass: the rule tag reads "Same texts, another model: another similarity." (was "Models differ: choose for your language."); the notes of click 3 say that each model gives its own similarity for the same two texts, because of its training data and its languages. Why: presenter, the old line did not say what differs.

## 15. Search method
- 2026-11-23, section B fixes: the exact-words hit is violet at its click; "+" and "=" on the caps line draw the merge; the two source lists dim at click 3; notes say why the slide leaves the sweater ticket (both reviews).
- 2026-11-24, feedback round 1: renamed Search method; title "Search method: combine meaning and words"; three beats with what each finds and misses; keyword search named; exercise citation line deleted (RagHybridSearch renamed RagSearchMethod).
- 2026-11-27, slide action points and exercise review: notes: the exercise searches by meaning and advanced D switches to hybrid; search time.
- 2026-11-29, simplification: the grey "finds / misses" notes under the caps, "both lists, merged by rank" and "no other chunk holds them" are gone (the notes say what each method finds and misses); the three ranked lists moved up and are larger. Why: presenter, draft 5 approved.
- 2026-11-29, rank wording: the list numbers are written as ranks (1st, 2nd, 3rd) left of the rows; the columns are 280 wide. Why: presenter, ranks as ranks on every RAG slide.


## 16. Refining
- 2026-11-23, section B fixes: click 4 added: the archived page among the kept turns coral, with "still archived: filter it in code"; "was 26" violet at click 3 (visual review); notes refer to chunking by idea.
- 2026-11-24, feedback round 1: renamed Refining; the example is the new near miss, measured with a small open reranker (returns rule from seventh to third); the archived beat removed, 3 clicks; exercise citation line deleted (RagReranking renamed RagRefining).
- 2026-11-27, slide action points and exercise review: the archived 14-day returns page is first in the wide list (coral), and a new click filters it out on its status field before the reranker (4 clicks); kept ranks "was 2, 4, 8" (remeasured on the exercise index, the archived page dropped, the other 19 reranked); notes: the filter is what EX 5 does, the old page as a failure (RagRefining).
- 2026-11-27, review of the second pass: "clothing sizes" renamed "size guide", the one name on every slide.
- 2026-11-29, simplification: the grey notes under SEARCH WIDE, KEEP THE BEST FEW and the reranker removed; only "was 8" kept beside the kept rows; the filter note cut to "dropped: archived".
- 2026-11-29, rank wording: the wide list reads 1st, 2nd, 3rd, 4th, 8th and the kept row "was 8th" (was "was 8"). Why: presenter.

## 17. Fewer failed retrievals
- 2026-11-23, section B fixes: title and headline "On one provider's test, these components cut failed retrievals by two thirds" (the provider created contextual retrieval, not RAG); done bars grey, not navy; notes name ideas, not slides (both reviews).
- 2026-11-24, feedback round 1: title cut to one line; Source line in Mario's form; bar notes name keyword search and refining.
- 2026-11-24, feedback round 2: redrawn as three growing bars of the reductions the source states (35%, 49%, 67% fewer failed retrievals than search by meaning alone), each with its stated failure rate under it (3.7%, 2.9%, 1.9%) and the start (5.7%) above; nothing derived; notes follow.
- 2026-11-27, slide action points: Source line kept (the bars are the source's own numbers); notes no longer say that Part 3 ends with the test.
- 2026-11-27, review of the second pass: the numbered markers under the bars removed (unexplained); labels centred on the bars; testing sentence removed from the notes (RagFailedRetrievals).
- 2026-11-29, simplification: the start line, the definition of a failed retrieval and the failure rate under each bar moved to the notes; the cap names the starting point ("... THAN WITH SEARCH BY MEANING ALONE"); bars taller.

## 18. Part 3 divider
- 2026-11-27, slide action points: notes drop the flowchart and the test; about 6 min.
- 2026-11-27, review of the second pass: notes say "instructions", not "prompt".

## 19. The prompt instead
- 2026-11-23, section C fixes: notes say the 200,000-token bar would admit the store's 25,000 tokens and why fitting is not enough; "prompt" defined as the instructions; why line "every ticket checks it" (Feynman review).
- 2026-11-24, feedback round 1: title cut to one line.
- 2026-11-27, slide action points and exercise review: notes: about 31,000 tokens; the exercise's instructions hold one store rule, as in its debrief.
- 2026-11-27, review of the second pass: title "Small, stable documents go in the instructions" (was "... in the prompt"); cap IN THE INSTRUCTIONS; notes say "instructions" only.
- 2026-11-29, simplification: the page note ("one page: the 100 euro limit") removed; the two grey why lines on each side cut to one bold line ("short, rarely changes", "large, changes often").
- 2026-11-30, redesign: new message and title, "Instructions hold the job, a search the domain" (was "Small, stable documents go in the instructions"): general instructions (role, steps of the job, tone) into the instructions, domain knowledge behind the search (RagPromptOrIndex); the stable-against-changing idea, the why lines and the hand-over page are gone; notes rewritten. The same change in the Part 3 divider notes, the notes of 22, the outline (card 19, Promise, card 2), the chapter divider notes, the RAG row of "When to use what" and the first question of the extras flowchart. Why: presenter, approved draft.

## 20. A plain search instead
- 2026-11-23, section C fixes: note "the number is a field, not in the text"; notes give the customer's reason to ask for order 2050; the meaning arrow ends on a bracket around the list, not on one row (both reviews).
- 2026-11-24, feedback round 1: title cut to one line; only the asked-for order number stays on the slide; rank shown as about 90th; exercise citation line deleted.
- 2026-11-27, slide action points: Bridge goes straight back to the ticket (the three questions moved to extras).
- 2026-11-27, slide action points and exercise review: rank remeasured on the exercise index: about 60th (57th of 203, was about 90th); top three are three price drops; old script paths removed; the meaning note says "a number carries little meaning" (the order number is in the indexed text since the exercise's `support/store.py`, so "not in the text" was wrong).
- 2026-11-29, simplification: the four grey notes (under the query, both caps and the plain result) removed; the notes say all four.
- 2026-11-29, rank wording: the rows read "1st · price drop" and "1st · return · order 2050" (were bare numbers). Why: presenter.

## Moved to extras: 20. Three questions decide
- 2026-11-23, section C fixes: fourth way "the agent searches the files itself", turn by turn, told apart from the plain search in the notes; notes drop "the order of cost"; drawing raised 14px so the line clears the footer (both reviews).
- 2026-11-24, feedback round 1: title cut to one line; example "a past case by its number" instead of an order number.
- 2026-11-27, slide action points: moved to `extras/` (flowchart slides at the end of the deck), number kept; label 'Extras'; notes open on "When to use RAG, or not, in three questions" and end on where it fits instead of a Bridge.

## 21. Back to the ticket (was 21, then 20)
- 2026-11-23, section C fixes: notes say the orders tool has no delivery date (order 5011 introduced), why the tuned search changes the result, and drop the claim that the window stayed small; the agent glyph turns navy with the reply (both reviews).
- 2026-11-24, feedback round 1: title cut to one line; notes explain the tuned search with the new near miss; no order number on the slide.
- 2026-11-24, feedback round 2: customer's name removed; the missing fact reads "when was the order delivered?".
- 2026-11-27, slide action points: renumbered 21 to 20; Bridge goes to What to remember (the test slide was deleted).
- 2026-11-27, slide action points and exercise review: renumbered 20 to 21; shows the repair of the exercise, not a reranker: the query of the repaired tool ("return window for clothing") and a date on each passage; notes describe EX 5 (description and result) and advanced A, with the solution path.
- 2026-11-27, review of the second pass: redrawn as what the solution's tools really return: click 1 the policy search ("return window for clothing": the returns page of January 2026 and four more current pages), click 2 the past case search ("sweater too small, return": three cases of 2024 and 2025 under the 14-day rule; the policy wins, the reply keeps their form), click 3 the reply, click 4 the missing facts (4 clicks); wider window so the queries read at 14px; notes follow (RagBackToTicket).
- 2026-11-29, simplification: each tool call and result one line (the tool names and "and 4 more policy pages" removed; the past case result reads "3 past cases · 14 days"); the click 1 note lines cut to two; the IN NO DOCUMENT boxes shortened to "the delivery date" and "sending the label".

## Removed: Test it on your own tickets (was 22)
- 2026-11-23, section C fixes: column caps come with their clicks; EXPECTED POLICY with "policy: payments" etc. in the normal font; notes say "policy" throughout and call the tested search the first build of the exercise, before the tuning (both reviews).
- 2026-11-24, feedback round 1: title cut to one line; score shown as 3 in 4; trap paragraph without the 14-day page; exercise citation line deleted.
- 2026-11-27, slide action points: deleted with its notes and card (testing only in the Introduction and at the end of the deck); component RagTestTickets kept, now unused.

## 22. What to remember about RAG (was 23, then 21)
- 2026-11-23, section C fixes: rank digits 1 and 2 beside the near miss; notes say "prompt" like the slides (both reviews).
- 2026-11-24, feedback round 1: near miss drawing: size guide 1, returns 7; notes use the general component names.
- 2026-11-27, slide action points: renumbered 23 to 21; the fourth takeaway (the test) and the third drawing (the three questions) left as they are, open on the card.
- 2026-11-27, slide action points and exercise review: renumbered 21 to 22; no takeaway names the test and no drawing shows the three questions: takeaway 3 is now "An old page looks like the answer: filter it in code" (drawing: the archived page struck out, the current one kept), takeaway 4 "An index only when ..." (drawing: three ways in, the index lit); near miss ranks 2 and 8; Bridge goes to the exercise lead-up (RagRemember).
- 2026-11-27, review of the second pass: column 4 says "instructions", not "prompt" (text and drawing).
- 2026-11-29, rank wording: column 2 reads "2nd" and "8th" beside the near miss and the answer (were bare numbers). Why: presenter.

## 23. Exercise lead-up (new)
- 2026-11-27, slide action points and exercise review: new last slide "Exercise: give the support agent a search": the ticket and what makes it hard (14 to 30 days, the old page still in the documents), the five steps of the exercise, what to watch in the viewer (`runs/view.html`) (RagExercise).
- 2026-11-29, simplification: the tag cut to one bold line, "An old page still says 14 days" (the grey line and the 14-to-30 change are in the notes).

## Removed: Extras divider (was 24)
- 2026-11-23, Extras written: notes list the seven Extras slides; no Bridge (the slides stand alone).
- 2026-11-27, slide action points: deleted with its notes and card; the Extras moved to `extras/`.

## Moved to extras: 25. Answer only from the passages
- 2026-11-23, Extras written: Visual line chosen (example: the window and three instruction lines); notes from the model provider's hallucination guide; notes end on where the slide fits instead of a Bridge.
- 2026-11-24, Extras fixes: grey notes under the first two rules removed (word budget, visual review); only the third rule keeps its note.
- 2026-11-24, feedback round 2: tool call slab removed from the window (not the point of the slide).
- 2026-11-27, slide action points: moved to `extras/`, number kept, `notes:` path fixed.

## Moved to extras: 26. Check the draft against its passages
- 2026-11-23, Extras written: Visual line chosen (mechanism on the cracked vacuum ticket of the exercises); Self-RAG and CRAG in the notes only.
- 2026-11-24, Extras fixes: the second claim is now "You can keep the vacuum cleaner.", which the first passage limits to items under 150 euro (order 5150: 189 euro), so the second search follows from the gap and finds the rule for items of 150 euro or more (both reviews; Feynman's version chosen over a "when" query, which would find the refund timing page); the first tick turns grey and the reply line appears at the last click (visual review).
- 2026-11-24, feedback round 1: ticket without the order number; price about 190 euro.
- 2026-11-27, slide action points: moved to `extras/`, number kept, `notes:` path fixed.

## Moved to extras: 27. Rewrite the query
- 2026-11-23, Extras written: Visual line chosen (contrast: the ticket as the query against the rewritten query, from the exercise text and notebook step 3).
- 2026-11-24, Extras fixes: the rewritten query's result shows the archived 2024 returns page first, then the current one, as the exercise's trainer table measures (Feynman review); title shortened to "Rewrite the ticket into a query before you search" (visual review, wrap); citation line removed (no published picture or value); Open closed against the trainer table.
- 2026-11-24, feedback round 1: no archived page: the ticket finds another customer's sweater case, the rewritten query finds the returns policy (measured 24 November).
- 2026-11-27, slide action points: moved to `extras/`, number kept, `notes:` path fixed.

## Moved to extras: 28. Compress a passage
- 2026-11-23, Extras written: Visual line chosen (example: the current returns passage, two of six lines kept); RECOMP's 6% in the notes only.
- 2026-11-24, Extras fixes: the passage shows the policy's four lines as whole blocks, not wrap lines (visual review); the packaging line is kept, three of four (Feynman review: it is a condition of the reply); the window gets the tool call slab; the notes name the window before the first click.
- 2026-11-24, feedback round 2: tool call slab removed from the window; the arrow meets the cut passage.
- 2026-11-27, slide action points: moved to `extras/`, number kept, `notes:` path fixed.

## Moved to extras: 29. Search a page as an image
- 2026-11-23, Extras written: Visual line chosen (contrast plus the published score, 81.3 against 67.0, with a citation line); the scanned size table is a what if.
- 2026-11-24, Extras fixes: the page as an image is the same page, small, under the patch grid (visual review); the text lane's dashes are the table's cells in one row, header first; "ranks the right page" instead of "finds" (Feynman review: nDCG@5 measures rank).
- 2026-11-24, feedback round 1: Source line in Mario's form.
- 2026-11-27, slide action points: moved to `extras/`, number kept, `notes:` path fixed.

## Moved to extras: 30. A long window against RAG
- 2026-11-23, Extras written: Visual line chosen (evidence: three bars from Self-Route table 1, one model); numbers checked on the paper's HTML; plain RAG's token share kept off the slide.
- 2026-11-24, Extras fixes: a TOKENS column with a gauge per row replaces the grey cost lines (visual review: the cost in the title was not seen); the reference line reaches the route row only at its click.
- 2026-11-24, feedback round 1: Source line in Mario's form.
- 2026-11-27, slide action points: moved to `extras/`, number kept, `notes:` path fixed.

## Moved to extras: 31. Guard who writes
- 2026-11-23, Extras written: Visual line chosen (example: the exercise's fake past case into the window and the reply); PoisonedRAG's 90% in the notes only; the Open item on customer text checked against the fixtures.
- 2026-11-24, Extras fixes: the customer and the search are said before the first click (visual review); at the guard's click the arrow ends on the guard, a cross follows, and the tool result, the reply and their arrows turn grey (both reviews); guard cap WHO MAY WRITE; takeaway cut to one line; notes say "every closed ticket"; Open notes the reply is drawn.
- 2026-11-27, slide action points: moved to `extras/`, number kept, `notes:` path fixed.
