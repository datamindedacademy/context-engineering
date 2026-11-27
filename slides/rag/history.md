
- 2026-11-23, section A (slides 1 to 9), first write: pages, notes and components built from the cards and the writer notes. Ticket `sweater-return`; second policy `return-labels` (the reply needs how the return works); past case `2026-01-18-return-2050` (a return accepted under the 30-day rule). New components: RagTicket, RagGenericReply, RagPasteAll, RagOneSearch, RagGetPay, RagJustATool, RagMeaningWords, RagPipeline (shared), RagNearMiss.
- 2026-11-23, section C (slides 17 to 23), first write: pages, notes and components built from the cards and the writer notes. Small, stable page: the hand-over rules (`policies/escalation.md`, proposed); exact field: order 2050, measured with the exercise's search (88th by meaning); the closed-ticket test measured on the 30 past cases closed in 2026 (22 of 30 in the top 3, the three returns missed). New components: RagPromptOrIndex, RagPlainSearch, RagThreeQuestions, RagBackToTicket, RagTestTickets, RagRemember.
- 2026-11-24, feedback round 2: the near miss slide (was 10) removed with its notes, card and component (RagNearMiss); slides 11 to 32 renumbered to 10 to 31 (Extras now 24 to 31); headings below use the new numbers, entries before this round keep the numbers of their day. The four moves diagram (DgFourMoves) and its label removed from the chapter (slide 3, the only one that showed it). The customer's name removed from slides 1, 2, 3 and 21 ("a customer's ticket" under the quote) and from the notes. Windows checked on every slide: the unlabelled new-past-case slab of slide 2 removed; the tool call slab removed where the search is not the point (25, 28).

## 1. The generic reply
- 2026-11-23, section A fixes: the reply drops into the window as a slab, with an arrow to its words (Mario's order); window height 262 like slides 2 and 3; customer line cut to the name (visual and Feynman reviews).
- 2026-11-24, feedback round 1: title cut to one line; notes drop the old 14-day rule; numbers rule applied.

## 2. Paste it all in
- 2026-11-23, section A fixes: two grey look-alike rows (archived 14-day page, refused 2024 case) beside the lit passage at click 2; a new past case drops onto the pile at click 3; window height 262; citation line for the exercise sizes (both reviews).
- 2026-11-24, feedback round 1: title cut to one line; look-alikes are the size guide and the holiday returns page (no archived page); about 45 policy pages; exercise citation line deleted.
- 2026-11-24, feedback round 2: the unlabelled slab of a new past case (click 3) removed; at click 3 only the bracket turns violet with its note.

## 3. One search, two passages
- 2026-11-23, section A fixes: title and headline "One search brings in only the passages this ticket needs"; no query text on the slide (the exercise query returns other pages); labels passage "free, by email" (no second "14 days"); history line shortened (Feynman review).
- 2026-11-24, feedback round 1: title cut to one line; history line replaced by the Source line of Lewis et al. (May 2020), history in the notes; small DgFourMoves with load it just in time lit at click 3.
- 2026-11-24, feedback round 2: small DgFourMoves and "load it just in time" removed (bloat); the notes name the move in one sentence; customer's name replaced by "a customer's ticket".

## 4. What it provides
- 2026-11-23, section A fixes: third gain "Grows without filling the window" replaces "Current answers", which contradicted the index cost; notes define the index and give the third cost an example (Feynman review).
- 2026-11-24, feedback round 1: title "A small window, but the search decides"; columns WHAT IT PROVIDES and WHAT TO KEEP IN MIND, three short items, sub lines optional (RagGetPay).
- 2026-11-24, feedback round 2: title "What RAG gives you and what it depends on"; every item one plain statement that continues its column heading, no sub lines; notes follow the new wording.

## 5. Part 1 divider
- 2026-11-24, feedback round 1: divider notes follow the new Part 1 order, about 9 min.

## 6. Retrieve, then generate
- 2026-11-24, feedback round 1: new slide "Retrieve first, then generate": classic RAG with generic labels (new component RagClassic); the 2020 design in the notes.

## 7. Just a tool
- 2026-11-23, section A fixes: title and headline "To the model, RAG is one more tool: it writes the query and sees only the passages"; source pills 13px; query arrow grey once done; notes drop the Self-RAG quote and the terms explained later (both reviews).
- 2026-11-24, feedback round 1: moved after the classic RAG slide; title "To the model, RAG is just a tool"; notes say the retrieval is hidden behind the tool.

## 8. Meaning, not words
- 2026-11-23, section A fixes: cap then note in both labels; "return" bold at click 2; consultant comparison replaces the clerk (both reviews).
- 2026-11-24, feedback round 1: title cut to one line.

## 9. Index once, search every time
- 2026-11-23, section A fixes: RagPipeline build shows each click's parts violet, navy after; a grey source dot on each passage; notes name the dots in the index and carry the consultant comparison (both reviews).
- 2026-11-24, feedback round 1: title "Index once, search every time".
- 2026-11-24, feedback round 2: the Bridge now says in one sentence that a first RAG is easy but its results are not always the right passage, into Part 2.

## Removed: The near miss (was 10)
- 2026-11-23, section A fixes: the differing words ("14 days", "30 days") bold; "closeness" before each score and explained in the notes; result 1 violet at its click; consultant comparison (both reviews).
- 2026-11-24, feedback round 1: renamed The near miss; the near miss is the size guide (first) against the returns rule (seventh), no scores, no archived page; exercise citation line deleted (RagNearMiss).
- 2026-11-24, feedback round 2: removed (time); its measurement and the near miss definition moved to the Embedding notes and card.

## 10 to 16. Designing a good RAG (section B)
- 2026-11-23, section B, first write: divider notes with the part's takeaways; 11 uses RagPipeline large with the four markers one per click; new components RagChunking, RagEmbedding, RagHybridSearch, RagReranking, RagFailedRetrievals. Chunking uses the returns pages of the near miss (cut every 200 characters, then the archived chunk with its context); hybrid search and reranking show lists measured on the exercise index ("final sale"; "how many days to return an item", reranked); 16 redraws the creators' four steps (5.7, 3.7, 2.9, 1.9%). "Search with a question" sits in the embedding notes, "filter by status" in the chunking and reranking notes (writer notes).

## 10. Part 2 divider
- 2026-11-24, feedback round 1: divider notes use the general component names and the slide pattern.

## 11. The components you can tune
- 2026-11-23, section B fixes: the pipeline returns grey (a callback), each component violet at its click, grey after; the notes no longer say the first RAG had hybrid search and reranking (both reviews).
- 2026-11-24, feedback round 1: title cut to one line; the pipeline says "search method" and "refining"; notes use the general names (RagPipeline).
- 2026-11-24, feedback round 2: notes no longer refer to the near miss slide.

## 12. Chunking
- 2026-11-23, section B fixes: notes cut the SEC-filing example (a parallel example) and define front matter (Feynman review).
- 2026-11-24, feedback round 1: title "Chunking: one idea per chunk"; new first band on why chunk at all; the context example is a size guide chunk, not the archived page; 4 clicks (RagChunking).
- 2026-11-24, feedback round 2: one grey line at click 3, "Chunking methods differ, and so do the results."; notes say the exercise notebook shows the methods.

## 13. Embedding
- 2026-11-23, section B fixes: note "An embedding places by topic. 14 and 30 days sit together."; rule adds "Check dates and status in code"; notes drop the claim that nothing after the embedding can find a far chunk (false with hybrid search) and shorten "search with a question"; the query point sits next to the returns pages (both reviews).
- 2026-11-24, feedback round 1: title cut to one line; the map shows the query nearer the size guide than the returns rule; rule tag without the date check (RagEmbedding).
- 2026-11-24, feedback round 2: the rule tag says "Models differ, and so do the results: choose for your language, and test it."; notes introduce the query and define the near miss (the slide that did is gone) and say the notebook shows a few models.

## 14. Search method
- 2026-11-23, section B fixes: the exact-words hit is violet at its click; "+" and "=" on the caps line draw the merge; the two source lists dim at click 3; notes say why the slide leaves the sweater ticket (both reviews).
- 2026-11-24, feedback round 1: renamed Search method; title "Search method: combine meaning and words"; three beats with what each finds and misses; keyword search named; exercise citation line deleted (RagHybridSearch renamed RagSearchMethod).

## 15. Refining
- 2026-11-23, section B fixes: click 4 added: the archived page among the kept turns coral, with "still archived: filter it in code"; "was 26" violet at click 3 (visual review); notes refer to chunking by idea.
- 2026-11-24, feedback round 1: renamed Refining; the example is the new near miss, measured with a small open reranker (returns rule from seventh to third); the archived beat removed, 3 clicks; exercise citation line deleted (RagReranking renamed RagRefining).

## 16. Fewer failed retrievals
- 2026-11-23, section B fixes: title and headline "On one provider's test, these components cut failed retrievals by two thirds" (the provider created contextual retrieval, not RAG); done bars grey, not navy; notes name ideas, not slides (both reviews).
- 2026-11-24, feedback round 1: title cut to one line; Source line in Mario's form; bar notes name keyword search and refining.
- 2026-11-24, feedback round 2: redrawn as three growing bars of the reductions the source states (35%, 49%, 67% fewer failed retrievals than search by meaning alone), each with its stated failure rate under it (3.7%, 2.9%, 1.9%) and the start (5.7%) above; nothing derived; notes follow.

## 18. The prompt instead
- 2026-11-23, section C fixes: notes say the 200,000-token bar would admit the store's 25,000 tokens and why fitting is not enough; "prompt" defined as the instructions; why line "every ticket checks it" (Feynman review).
- 2026-11-24, feedback round 1: title cut to one line.

## 19. A plain search instead
- 2026-11-23, section C fixes: note "the number is a field, not in the text"; notes give the customer's reason to ask for order 2050; the meaning arrow ends on a bracket around the list, not on one row (both reviews).
- 2026-11-24, feedback round 1: title cut to one line; only the asked-for order number stays on the slide; rank shown as about 90th; exercise citation line deleted.

## 20. Three questions decide
- 2026-11-23, section C fixes: fourth way "the agent searches the files itself", turn by turn, told apart from the plain search in the notes; notes drop "the order of cost"; drawing raised 14px so the line clears the footer (both reviews).
- 2026-11-24, feedback round 1: title cut to one line; example "a past case by its number" instead of an order number.

## 21. Back to the ticket
- 2026-11-23, section C fixes: notes say the orders tool has no delivery date (order 5011 introduced), why the tuned search changes the result, and drop the claim that the window stayed small; the agent glyph turns navy with the reply (both reviews).
- 2026-11-24, feedback round 1: title cut to one line; notes explain the tuned search with the new near miss; no order number on the slide.
- 2026-11-24, feedback round 2: customer's name removed; the missing fact reads "when was the order delivered?".

## 22. Test it on your own tickets
- 2026-11-23, section C fixes: column caps come with their clicks; EXPECTED POLICY with "policy: payments" etc. in the normal font; notes say "policy" throughout and call the tested search the first build of the exercise, before the tuning (both reviews).
- 2026-11-24, feedback round 1: title cut to one line; score shown as 3 in 4; trap paragraph without the 14-day page; exercise citation line deleted.

## 23. What to remember about RAG
- 2026-11-23, section C fixes: rank digits 1 and 2 beside the near miss; notes say "prompt" like the slides (both reviews).
- 2026-11-24, feedback round 1: near miss drawing: size guide 1, returns 7; notes use the general component names.

## 24. Extras divider
- 2026-11-23, Extras written: notes list the seven Extras slides; no Bridge (the slides stand alone).

## 25. Answer only from the passages
- 2026-11-23, Extras written: Visual line chosen (example: the window and three instruction lines); notes from the model provider's hallucination guide; notes end on where the slide fits instead of a Bridge.
- 2026-11-24, Extras fixes: grey notes under the first two rules removed (word budget, visual review); only the third rule keeps its note.
- 2026-11-24, feedback round 2: tool call slab removed from the window (not the point of the slide).

## 26. Check the draft against its passages
- 2026-11-23, Extras written: Visual line chosen (mechanism on the cracked vacuum ticket of the exercises); Self-RAG and CRAG in the notes only.
- 2026-11-24, Extras fixes: the second claim is now "You can keep the vacuum cleaner.", which the first passage limits to items under 150 euro (order 5150: 189 euro), so the second search follows from the gap and finds the rule for items of 150 euro or more (both reviews; Feynman's version chosen over a "when" query, which would find the refund timing page); the first tick turns grey and the reply line appears at the last click (visual review).
- 2026-11-24, feedback round 1: ticket without the order number; price about 190 euro.

## 27. Rewrite the query
- 2026-11-23, Extras written: Visual line chosen (contrast: the ticket as the query against the rewritten query, from the exercise text and notebook step 3).
- 2026-11-24, Extras fixes: the rewritten query's result shows the archived 2024 returns page first, then the current one, as the exercise's trainer table measures (Feynman review); title shortened to "Rewrite the ticket into a query before you search" (visual review, wrap); citation line removed (no published picture or value); Open closed against the trainer table.
- 2026-11-24, feedback round 1: no archived page: the ticket finds another customer's sweater case, the rewritten query finds the returns policy (measured 24 November).

## 28. Compress a passage
- 2026-11-23, Extras written: Visual line chosen (example: the current returns passage, two of six lines kept); RECOMP's 6% in the notes only.
- 2026-11-24, Extras fixes: the passage shows the policy's four lines as whole blocks, not wrap lines (visual review); the packaging line is kept, three of four (Feynman review: it is a condition of the reply); the window gets the tool call slab; the notes name the window before the first click.
- 2026-11-24, feedback round 2: tool call slab removed from the window; the arrow meets the cut passage.

## 29. Search a page as an image
- 2026-11-23, Extras written: Visual line chosen (contrast plus the published score, 81.3 against 67.0, with a citation line); the scanned size table is a what if.
- 2026-11-24, Extras fixes: the page as an image is the same page, small, under the patch grid (visual review); the text lane's dashes are the table's cells in one row, header first; "ranks the right page" instead of "finds" (Feynman review: nDCG@5 measures rank).
- 2026-11-24, feedback round 1: Source line in Mario's form.

## 30. A long window against RAG
- 2026-11-23, Extras written: Visual line chosen (evidence: three bars from Self-Route table 1, one model); numbers checked on the paper's HTML; plain RAG's token share kept off the slide.
- 2026-11-24, Extras fixes: a TOKENS column with a gauge per row replaces the grey cost lines (visual review: the cost in the title was not seen); the reference line reaches the route row only at its click.
- 2026-11-24, feedback round 1: Source line in Mario's form.

## 31. Guard who writes
- 2026-11-23, Extras written: Visual line chosen (example: the exercise's fake past case into the window and the reply); PoisonedRAG's 90% in the notes only; the Open item on customer text checked against the fixtures.
- 2026-11-24, Extras fixes: the customer and the search are said before the first click (visual review); at the guard's click the arrow ends on the guard, a cross follows, and the tool result, the reply and their arrows turn grey (both reviews); guard cap WHO MAY WRITE; takeaway cut to one line; notes say "every closed ticket"; Open notes the reply is drawn.
