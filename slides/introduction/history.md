# Introduction: history

- 2026-11-23, intro rework 2, section A (slides 1 to 5): built from the new cards. Shared window DgWindow (components/dg). Slides 2 to 5 drawn as IntroModelAlone, IntroToolFunction, IntroResultsStay, IntroOrderHistory; notes in the form of Mario's chapters with the consultant-and-folder comparison; ticket values from the writer notes; Sources added to cards 2 to 5 (provider docs read 2026-11-23).

- 2026-11-24, feedback round 1: the presenter's decisions of 24 November 2026 (story.md). New slide 5 (the support agent); slides 5 to 23 moved one number up; "Do in code what needs no model" now before "Four moves shape the window" (12 and 13). Headings below use the new numbers; older lines keep the numbers of their day.

- 2026-11-24, feedback round 1, Part 3 second pass: the four moves slide shows all four moves on the ticket and is the heart of Part 3; "One order, not the history" and "The case notes" move to the Extras (18 and 19); Back to the ticket, the measure slide, What to remember and the Extras divider move to 14, 15, 16 and 17. Headings below use the new numbers.

- 2026-11-24, feedback round 2: the presenter's feedback of 24 November 2026 (story.md, feedback round 2). New order: Part 1 (limits, the new Instructions slide, tool, whole window), Part 2 (quality drops), Part 3 (right context, four moves, then the two practices titled "For every move: ..."), then the example block behind its own divider (support agent, the whole order history, the reply, back to the ticket), What to remember, Extras without AGENTS.md. Slides before the example use general labels; no customer name on slides; windows checked for blocks the point does not need. Headings below use the new numbers; older lines keep the numbers of their day.
- 2026-11-24, feedback round 2, follow-up: the example block is introductory (the agent, then its problem). "The tool returns every order" and "The reply comes last" merge into slide 15; "Back to the ticket" moves to the Extras (18) without the four moves diagram; What to remember is 16, the Extras 17 to 25. Headings below use these numbers.
- 2026-11-27, extras to the end of the deck: the Extras leave the chapter flow, which now ends at What to remember (16). Pages and notes 18 to 25 (Back to the ticket, One order not the history, The case notes, Context compaction, How much an agent reads, Attention is shared, The middle is read worst, More tools worse choices) moved unchanged to `extras/pages/` and `extras/notes/`, with their `notes:` paths fixed; their cards moved to `extras/outline.md`. The Extras divider (17) is deleted. Why: General action point "Remove the extras slides from all chapters".

- 2026-11-27, feedback round 2, Introduction action points: the Part 1 divider ("What the agent sees") leaves the flow; its page and notes are deleted and the part name stays the label of slides 1 to 4. Slides 2 to 15 move one number down (pages and notes renamed). New slide 15, "Each later chapter repairs one part of this window", after "Every order goes in, the reply comes last"; What to remember stays 16. Headings below use these numbers; older lines keep the numbers of their day. Why: General action point "Reduce the opening slides", action point "Introduction".

- 2026-11-29, polish: slide 13 (IntroSupportAgent) centred between the title and the footer, the ticket's words 16px. Words, clicks and layout unchanged. Why: presenter, polish pass after the simplification (empty areas, uneven spacing).

- 2026-11-30, presenter decision (reorder): the map of the course ("Each later chapter repairs one part of this window", was 15) and What to remember (was 16) move before the example: new order 11 measure the change, 12 the map, 13 What to remember, 14 the example divider, 15 the support agent, 16 every order goes in. The chapter ends on the problem slide; the next slide in the deck is the Workshop setup divider. Pages and notes renamed, `outline:` and `notes:` keys, slides.md, the outline cards and the day 2 recap's import updated. Headings below use these numbers; older lines keep the numbers of their day. Why: presenter decision, 30 November 2026.

## Part 1 divider (was 1, removed)
- 2026-11-27, feedback round 2, Introduction action points: removed from the flow, page and notes deleted; the first slide's notes take over its text. Why: General action point "Reduce the three opening slides to one".

## 1. A model only writes text (was 2)
- 2026-11-23, intro rework 2, section A fixes: title was "The model sees only its window", which the picture (training plus window) contradicted (visual review). Window moved to x=60 to match the next slide. Window note "what the harness puts in"; notes drop "LLM" (Feynman review).
- 2026-11-24, feedback round 1: title was "Training and a window, nothing else"; now three limits, one per click, each on its object (can't act: the text output; knows only its training; predicts: likely next words). The window stays on the slide. Notes say the third limit with care (the step in code is exact; the call is still a prediction). Why: presenter's decision 1 (each limit leads to a tool).
- 2026-11-24, feedback round 2: notes only: general examples for the limits (a record, an email; your company, your customers), since the example now comes after Part 3; the Bridge leads to the new Instructions slide.
- 2026-11-27, feedback round 2, Introduction action points: number only (the Part 1 divider left the flow). Notes open with what the divider said: Part 1 of 3, what the agent sees, about 7 min, no divider, its name the label of its slides. Why: General action point "Reduce the opening slides".
- 2026-11-27, review of the Introduction: label now "Part 1 of 3 · What the agent sees" (slides 1 to 4), so the Part 2 divider's "Part 2 of 3" follows a named Part 1. Why: review finding 5 (the smaller fix).
- 2026-11-29, simplification: the grey line under each limit was removed, then put back the same day: the slide is again as committed (each limit with its line). Why: presenter, the lines carry the point of the limits.

## 2. Instructions tell the model its job (was 3)
- 2026-11-24, feedback round 2: new slide (IntroInstructions), a light reminder before the tool: the instructions are the system prompt (role, rules, tone and format); AGENTS.md files in the home folder, the repo and a subfolder add to them; read at every turn. Replaces the AGENTS.md extra. Why: feedback B.

- 2026-11-24, feedback round 2, third follow-up: one instructions block with two rows inside, system prompt and AGENTS.md (AGENTS.md was a separate slab, "the system prompt" a sub line); the chips point at the system prompt row, the files at the AGENTS.md row; notes, card and voice rule say the instructions are made of the system prompt and files such as AGENTS.md. Why: presenter.
- 2026-11-27, feedback round 2, Introduction action points: number only.
- 2026-11-27, review of the Introduction: label "Part 1 of 3 · What the agent sees". Why: review finding 5.
- 2026-11-29, simplification: the grey line under each AGENTS.md level is gone ("every project", "this project", "that folder"); the cards show the level only; the notes already say what each covers.
- 2026-11-30, redesign: the three AGENTS.md cards became one folder tree (home folder, repo, subfolder, each with its AGENTS.md), a bracket over the files and one arrow into the AGENTS.md row (IntroInstructions); notes say what the tree shows. Why: presenter, approved draft.

## 3. A tool does what the model can't (was 4, earlier 3)
- 2026-11-23, intro rework 2, section A fixes: the ticket is in the window from the start, so the tool call has a reason (Feynman review); slab order instructions, tool list, ticket, tool call, tool result. Tool call slab 22px / 14px as on the next slide. Notes open on "the model still only writes text" and map the assistant to the harness.
- 2026-11-24, feedback round 1: title was "A tool is a function"; click 1 adds three chips in the function (act, look up, compute), the answers to the three limits; clicks 2 to 4 as before (description, call, result); function slab wider. Notes: the step in code is exact, the call is a prediction. Why: presenter's decision 2.
- 2026-11-24, feedback round 2: click 5: the model's reply to the user drops in on top of the tool result, so the window sequence ends on the answer (the presenter: it looked unfinished). Notes: general examples (send an email, your records). Why: feedback C, G.
- 2026-11-27, feedback round 2, Introduction action points: number only.
- 2026-11-27, review of the Introduction: label "Part 1 of 3 · What the agent sees". Why: review finding 5.
- 2026-11-29, simplification: the grey lines "the harness runs it" (under the function, now centred in its slab) and "read at every step" (under the dashed arrow) are gone; the notes already say both.

## 4. The whole window is reread every turn (was 5, earlier 4)
- 2026-11-23, intro rework 2, section A fixes: arrow label "reads" (was "reads it all", repeated at click 4); cut "nothing leaves on its own", centred "reread every turn" on the bracket; loop arrows violet at click 1 (visual review). Notes define a turn (Feynman review).
- 2026-11-24, feedback round 1: title was "Results stay in the window"; component IntroResultsStay replaced by IntroWholeWindow. The ticket is marked as the user's message; each turn marks the tool call as written by the model and the tool result as returned by the tool; the reply drops in last, written by the model; click 4 lights the whole window and says the model keeps nothing between calls. Two turns instead of three. Why: presenter's decision 3 (the main point of Part 1).
- 2026-11-24, feedback round 2: redrawn as three context windows side by side (turn 1, turn 2, turn 3), each fuller than the last, with what the model writes on top of each; click 4: a violet bracket beside what each one reads and one line, "Every turn, the model reads the whole window again." The loop drawing and the who-wrote-it notes are gone. Bridge leads to Part 2. Why: feedback D.
- 2026-11-27, feedback round 2, Introduction action points: number only.
- 2026-11-27, review of the Introduction: label "Part 1 of 3 · What the agent sees". Why: review finding 5.
- 2026-11-29, simplification: the captions under the three windows ("writes a tool call", "writes the reply") are gone, since the slab on top of each window shows what the model writes; the line under the drawing moved up; the notes already say it.

## 5. Part 2 divider (was 6, earlier 7)
- 2026-11-23, intro rework 2, section B fixes: the notes say "when it writes the reply", not "where in its window" (the reply is late in time, not in a weak place). Why: Feynman review.
- 2026-11-24, feedback round 2: notes: Part 2 is now one slide (about 3 min); the reply slide moved to the example. Why: feedback A.
- 2026-11-27, feedback round 2, Introduction action points: number only; the divider stays.

## 6. Quality drops as the window fills (was 7, earlier 8)
- 2026-11-23, intro rework 2, section B: built from the card. IntroQualityDrops redraws the GPT-5.4 MRCR v2 (8 needles) scores as one line (x labels are the top of each length range); the test sits in a tag from the start; citation line at click 1. Notes carry the look-alike quote, the newest model's flat scores (GPT-6 Astra) and LOCA-bench.
- 2026-11-23, intro rework 2, section B fixes: notes open with the answer instead of asking the part's question again, explain the tick labels at click 1, say 79 up to 256K (the chart puts 79 at the 256K tick), place the support agent's 15,000 tokens near the left of the line; the test tag moved down below the 50% line; the points fade in as the line reaches them. Why: Feynman and visual review.
- 2026-11-24, citation pass: citation line in the one form of the MCP and Subagents chapters ("Source: Author, linked title, Month Year"); the benchmark detail (MRCR v2, 8 needles) left to the card and the notes.
- 2026-11-24, feedback round 2: notes only: no support agent (the scale line is gone); one line on look-alikes in any agent's window; the Bridge leads to Part 3. Why: feedback G.
- 2026-11-27, feedback round 2, Introduction action points: number only.

## 7. Part 3 divider (was 8, earlier 10)
- 2026-11-24, feedback round 1: was slide 9. Notes: the new order of the part (do in code, then the four moves in one picture, then the repairs with their move lit), about 13 min. Why: presenter's decision 6.
- 2026-11-24, feedback round 1, evaluation: notes name the new last slide of the part (test each change on your own tickets), about 14.5 min. Why: presenter's request on evaluation.
- 2026-11-24, feedback round 1, Part 3 second pass: notes: the new part (the four moves on the ticket at its heart), about 12 min.
- 2026-11-24, feedback round 2: notes: the goal, the four moves, then the two practices for every move (about 9 min). Why: feedback A.
- 2026-11-27, feedback round 2, Introduction action points: notes: after the part, an example applies it to the agent of this course. Why: action point "Introduction" (link the context engineering part and the example).

## 8. The right context at the right time (was 9, earlier 11)
- 2026-11-23, intro rework 2, section C fixes: the left window shows three turns (tool call and tool result), as the earlier windows do; the right window adds one tool call under the result; "just this step's result" under it; the rule says "the step needs" (one wording with the remember slide); windows 10 shorter so the rule line sits clear of the captions. Notes: the trade-off follows the rule and the consultant, the sources and the history move to the end, "attention budget" cut. Why: visual and Feynman reviews.
- 2026-11-24, feedback round 1: was slide 10. Notes: Bridge to do in code (the next slide now). Why: presenter's decision 6.
- 2026-11-24, feedback round 2: the contrast is general: a window filled with "everything available" beside one with "what this step needs" and free space; no tool call or tool result slabs; the floor says user message; the captions under the windows are gone. Why: feedback E, G, J.
- 2026-11-27, feedback round 2, Introduction action points: number only.

## 9. Four moves shape the window (was 10, earlier 13)
- 2026-11-23, intro rework 2, section C fixes: notes only. One consultant line per move; "isolate" says whose window; "the first two, and the third in passing" (the case notes slide shows shrink); new Bridge to "do in code". Why: Feynman review.
- 2026-11-24, feedback round 1: was slide 11, "Four moves", words only; moved after do in code. Now the shared diagram DgFourMoves (components/dg): one window, four marks on fixed sides, one move per click, each move animates its change. Notes tie each move to what the room saw; isolate is drilled down in a later chapter. Why: presenter's decisions 6 and 7.
- 2026-11-24, feedback round 1, numbers rule: notes only: "about 90 orders" (was 91). Why: presenter, round numbers.
- 2026-11-24, feedback round 1, Part 3 second pass: the diagram fills the slide in a new slide form of DgFourMoves (prop `ticket`; the small form is unchanged): larger words, marks further from the window; per click the move's name, its line and what it does on the ticket (the tool returns one order; the facts go to the case notes; old turns are cleared; a side task reads the whole history); the window changes with each move (a slab comes in, leaves to the case notes, the turns press into one, a slab comes back from the side window). Notes about 4 min, one paragraph per move, click 1 names do in code. Why: presenter, no flow after the four moves.
- 2026-11-24, feedback round 2: general labels (all the data, only what's needed, notes, side task result, user message); the third line of each move (what it does on the ticket) is gone; notes without the ticket. Why: feedback F, G.
- 2026-11-27, feedback round 2, Introduction action points: notes: the line that said each later chapter shows the picture small is gone (they no longer do); it now says the example shows which chapter repairs which part, with which move. Why: action point "Introduction".
- 2026-11-27, review of the Introduction: from click 2 the loaded slab ("only what's needed") stays in the window, grey and narrower, its label on two lines, with a short line to the write arrow; before, it left at write, and from click 3 the load and write arrows pointed at empty space. The isolate arrow passes beside it. Drawn in IntroFourMoves on top of DgFourMoves (the shared component is unchanged). Notes: the facts go to the notes, the piece stays; the picture comes back after the example and at the end of the course. Why: review finding 4.

## 10. For every move: do in code what needs no model (was 11, earlier 12)
- 2026-11-23, intro rework 2, section C fixes: the two lane captions appear at their clicks; "only the output costs tokens" moved 24 lower, clear of "same result"; the rows and the sorted rows have one height. Notes: the code is a tool that the harness runs; the consultant replaces the spreadsheet comparison. Why: visual and Feynman reviews.
- 2026-11-24, feedback round 1: moved before the four moves. Notes call back the third limit of the model and the care point (the step in code is exact, the call is not). Why: presenter's decision 6.
- 2026-11-24, feedback round 1, Part 3 second pass: notes only: the Bridge says the first move uses this principle (the orders tool finds the order in code). Why: presenter, an explicit link to the four moves.
- 2026-11-24, feedback round 2: now after the four moves; title starts "For every move:" so it reads as a practice for all four; floor says user message; notes say how it holds for each move. Why: feedback A, G.
- 2026-11-27, feedback round 2, Introduction action points: number only.
- 2026-11-29, simplification: the lane names moved above the windows (under them they touched the bottom edge); the windows are shorter; "read and written" and "costs tokens" are gone, "same result, every time" is one line, both lines stack under the code box; the notes already say all of it. Why: presenter, draft 9 approved.

## 11. For every move: measure the change (was 12, earlier 15 and 17)
- 2026-11-24, feedback round 1, evaluation: new slide after "Back to the ticket" (presenter's request): the same five tickets of the exercise run before and after the change, a tick or a cross per run (one ticket breaks), the right replies counted as ticks, and one line to the agent evaluation course by its role. Component IntroMeasureChange. Notes in Mario's form, 3 clicks: the marks are an illustration; compare the reply and the tokens; the evals guide quote with its URL; `[speaker: name of the agent evaluation course]`. Slide 16's Bridge now leads to it. What to remember and the Extras move one number up (pages and notes renamed). Why: presenter, 24 November 2026.
- 2026-11-24, feedback round 1, Part 3 second pass: renumbered; notes name the four moves as the change. Why: the new Part 3.
- 2026-11-24, feedback round 2: title was "One ticket is not proof: measure the change"; now before the example, so the rows are general (the task you fixed, task 2 to 5), the count row says right answers; notes without tickets; Bridge opens the example. Why: feedback A, G.
- 2026-11-27, feedback round 2, Introduction action points: the only place in the chapter that states the testing approach; slide unchanged. Notes: "each later chapter ends with this test" replaced by "the end of the course comes back to this test"; the Bridge says the example applies Part 3. Why: General action point on testing, action point "Introduction".
- 2026-11-29, simplification: the line "The agent evaluation course goes deeper." is gone (the notes already point to the later course); the rule line has more space under the count row.
- 2026-11-30, redesign: the table of five named rows became one picture: the stack of tasks runs twice through the agent, a row of ticks and crosses per run, a bar that counts the right answers (IntroMeasureChange); notes follow the new clicks. Why: presenter, approved draft.
- 2026-11-30, presenter decision (reorder): slide unchanged. Notes: the Bridge leads to the map of the course, now the next slide.

## 14. Example divider (was 12, earlier 13)
- 2026-11-24, feedback round 2: new divider "Before we move on: an example" (section index "Introduction · An example"), so the example block opens after the concepts. Why: feedback A.
- 2026-11-24, feedback round 2, follow-up: notes: the block is the agent and its problem, about 4 min.
- 2026-11-27, feedback round 2, Introduction action points: title was "Before we move on: an example"; now "Context engineering on the support agent". Notes: Part 3 applied to the agent, about 6 min, with the new slide on which chapter repairs each part. Why: action point "Introduction".
- 2026-11-30, presenter decision (reorder): now 14, after What to remember; the example ends the chapter. Notes: about 4 min, the agent and its problem; it is the window of the map of the course.

## 15. The support agent answers the store's tickets (was 13, earlier 14 and 5)
- 2026-11-24, feedback round 1: new slide (IntroSupportAgent): the store, the support agent, a ticket, what the agent does for it, its one tool. Why: presenter's decision 4 (the agent gets its own slide before its first ticket).
- 2026-11-24, feedback round 1, numbers rule: the call reads `read_orders(customer)` (was `customer_id`), the same shape as the later slides; notes say the exercise's argument is the customer id. Why: presenter, no ids in the example.
- 2026-11-24, feedback round 2: moved into the example block after Part 3 (label An example); notes refer to the loop of Part 1. Why: feedback A.
- 2026-11-24, feedback round 2, follow-up: no change on the slide.

- 2026-11-24, feedback round 2, second follow-up: the ticket card shows the ticket's words (refund for the broken headphones bought last month); the card grows with its lines.
- 2026-11-27, feedback round 2, Introduction action points: number only (slide on the do-not-change list).
- 2026-11-30, presenter decision (reorder): now 15; slide and notes unchanged.

## 16. Every order goes in, the reply comes last (was 14, earlier 15, 16, 6 and 9)
- 2026-11-23, intro rework 2, section A fixes: title was "The whole order history", a topic, not a claim (Feynman review). "the other 90 stay" moved into the history bracket (visual review). Notes name the orders tool, say what the support agent and the dashed line are, and open the real case with "Here it all fits" (Feynman review).
- 2026-11-24, feedback round 1: was slide 5. Notes: the agent is introduced on the slide before, so the opening no longer explains it. Why: presenter's decision 4.
- 2026-11-24, feedback round 1, numbers rule: no ids or dates on the slide: "a long-time customer" (was since 2019), `read_orders(customer)`, "about 90 orders" (was 91), "last month's order" (was order 4417), "the other orders stay" (was the other 90). Notes say the same words; exact values in one line at the end. Why: presenter, numbers add cognitive load.
- 2026-11-24, feedback round 2: moved into the example block; the customer's name is gone from the slide ("a long-time customer") and from the notes except the exact values line; the Bridge calls back Part 2. Why: feedback A, I.
- 2026-11-24, feedback round 2, follow-up: one slide for the problem (IntroWrongReply replaces IntroOrderHistory and IntroReplyLast): the call and the whole order history drop in with its size, last month's order is marked, and the reply is added last at the top of the full window, from the 2022 order. Three clicks. Notes merge both slides and say in one sentence that the next chapters solve this. Why: presenter, the two slides made one point.
- 2026-11-24, feedback round 2, second follow-up: no label under the ticket quote. New ticket words, "I want a refund for the broken headphones I bought last month.", and a reply that is wrong at first sight, "These headphones were already refunded in December 2022.", taken from a look-alike entry (coral, "a 2022 order: refunded"); last month's order is outlined in grey. Two clicks (the history; the reply and its entry): the separate click on last month's order and the other look-alike outlines are gone. `[verify]` the fixtures show order 1794 as delivered, not refunded. Why: presenter, the old reply read as a reasonable mix-up.
- 2026-11-27, feedback round 2, Introduction action points: number only (slide on the do-not-change list). Notes: the Bridge leads to the new slide (the same window with the four moves on it). Why: action point "Introduction".
- 2026-11-30, presenter decision (reorder): now 16, the last slide of the chapter; slide unchanged. Notes: the problem is said as the one the map's chapters repair; the Bridge leads to the workshop setup, then RAG.

## 16b. The reply comes last (was 16, earlier 9; merged into the problem slide, now 16)
- 2026-11-23, intro rework 2, section B: built from the card. IntroReplyLast is a grey callback of IntroOrderHistory (same geometry) with the reply mark from the Subagents chapter (coral line at the window top); the wrong reply uses order 1794, one of three look-alike rows (rows 2, 4, 10; order 4417 on row 7).
- 2026-11-23, intro rework 2, section B fixes: the notes no longer put the agent at the right end of the test's line (its window is near the left) and say "when the window is fullest" instead of "where the model reads worst"; the drawing label says the same; the notes state that today's date is in the instructions; a coral connector joins the reply mark to the reply's words, and order 1794 in the reply turns coral at click 2. Why: Feynman and visual review.
- 2026-11-24, feedback round 1, numbers rule: the reply now says "the headphones you bought in December 2022" against the ticket's "last month"; "December 2022" turns coral at click 2 (new `hit:` key in IntroReplyLast, replacing the order-number match); labels "last month's order" and "the 2022 order, an older look-alike"; no customer year, no ids. Exact values in one notes line. Why: presenter, no order ids.
- 2026-11-24, feedback round 2: moved into the example block; no customer name on the slide; notes call back the test of Part 2. Why: feedback A, I.
- 2026-11-24, feedback round 2, follow-up: page, notes and card removed; merged into 15.

## 12. Each later chapter repairs one part of this window (was 15)
- 2026-11-27, feedback round 2, Introduction action points: new slide after "Every order goes in, the reply comes last" (component IntroChapterRepairs): the support agent's full window from slide 14 (no reply mark, a dashed slot at the top for the store's rules), and one tag per click joined to the part each later chapter repairs: RAG the store's rules, MCP the tool list, Skills the instructions (load it just in time), Subagents the order history (isolate it). Each tag holds the small four moves diagram with the chapter's move lit. Notes say what each chapter repairs, where the two other moves come back, and the consultant comparison. Why: action point "Introduction" (make the link between the context engineering part and the example agent clear; decided form: keep the slide order, one new slide).
- 2026-11-27, review of the Introduction: agrees with the deck's final recap (FrameRecap): the slots on top are passages, procedure, findings; the moves per technology are the recap's (Skills: write it outside, load it just in time). MCP now joins the tool list and the order history ("one order, not the history", the direct repair of this ticket); Subagents joins the findings slot, framed as work that reads many records, not this lookup; RAG joins the passages slot, Skills the procedure slot. The small four moves diagrams in the tags are gone (too small to read); each tag names its moves in violet. The support agent moved to the bottom right. Notes rewritten to match. Why: review findings 1, 2 and 3.
- 2026-11-29, simplification: the two grey lines in each tag are gone (the notes say what each chapter repairs); the tags are 60 high and sit level with their part of the window. Why: presenter, draft 2 approved.
- 2026-11-30, presenter decision (reorder): now 12, the last slide of Part 3 (label Context engineering), before What to remember and the example; slide unchanged. Notes: the window is the agent of this course, met in a few minutes; read it as any agent's full window; the MCP repair points to the example; the Bridge leads to What to remember. Open: the drawing names example terms before the example (support agent, ticket, read_orders(customer), order history); proposal in card 12.

## 13. What to remember about context engineering (was 16, earlier 18)
- 2026-11-23, intro rework 2, section C fixes: the drawings' violet parts dim with their column; cards taller, labels top-aligned, drawings 16 lower. Why: visual review.
- 2026-11-24, feedback round 1: was slide 16. Column 3 draws the small four moves diagram (load it just in time and write it outside lit, navy once done) instead of its own small window; notes say so. Why: the four moves slide it refers to changed (presenter's decision 6).
- 2026-11-24, feedback round 1, Part 3 second pass: drawing unchanged; the notes say the two lit moves are the ones the agent keeps (the orders tool and the case notes), not "the two this chapter showed". Why: the chapter now shows all four.
- 2026-11-24, feedback round 2: number only.
- 2026-11-24, feedback round 2, follow-up: column 3 lights all four moves (no repair in the chapter); notes and Bridge hand over to RAG for the solutions.
- 2026-11-27, feedback round 2, Introduction action points: slide unchanged. Notes: the testing paragraph is gone (the chapter states it once, on "For every move: measure the change"); the four moves line points to the slide before. Why: General action point on testing.
- 2026-11-30, presenter decision (reorder): now 13, before the example; slide unchanged. Notes: the reply-last takeaway points to the example that follows; the four moves line points to the map; the Bridge leads into the example (was: to RAG). The day 2 recap (`parts/04-recap.md`) imports the page by its new path.

## 17 to 25. Extras (were 19 to 26, earlier 17 to 25)
- 2026-11-23, intro rework 2, section X: the Extras divider notes and six Extras slides written, each standing alone (pages, notes, components IntroCompaction, IntroAgentsFile, IntroReadWrite, IntroAttentionShared, IntroMiddleWorst, IntroToolChoice). Sources added to the cards; numbers checked at the source (Liu et al. tables read in the PDF; Manus, agents.md, Anthropic and RAG-MCP pages fetched). Slide 23 shows two bars, not a curve: no curve was found. Why: the user asked for the Extras slides to give feedback on.
- 2026-11-24, feedback round 1: moved one number up with the new support agent slide; nothing else changed except context compaction.
- 2026-11-24, feedback round 1, Part 3 second pass: the divider is 17 and lists eight slides, with the two close-ups first.
- 2026-11-24, feedback round 2: the AGENTS.md slide left the Extras (the new Instructions slide replaces it, page, notes and IntroAgentsFile removed); the divider lists seven slides.
- 2026-11-24, feedback round 2, follow-up: the divider lists eight slides, back to the ticket first.

## 18. Back to the ticket (was 17, earlier 14 and 16)
- 2026-11-23, intro rework 2, section C fixes: the repaired window holds the case notes with order 4417 in them, not a separate order slab, so it matches the end of the case notes slide; the left window is drawn as the reply slide's window (monospace call, outlined look-alike rows, the reply as a grey line at the top). Notes: say how the order got into the case notes, and pay off the "too little" half of the trade-off. Why: visual [must], Feynman review.
- 2026-11-24, feedback round 1: was slide 15; no change.
- 2026-11-24, feedback round 1, numbers rule: "reply from the 2022 order", the case notes hold "last month's order", the reply "uses last month's order, the one the ticket needs" (was order 4417, date, price); `read_orders(customer)`; the left window 10 wider so the call fits. Exact values in one notes line. Why: presenter, no ids.
- 2026-11-24, feedback round 1, evaluation: Bridge now leads to the new slide "One ticket is not proof: measure the change" (does the change help on the other tickets?). Why: presenter's request on evaluation.
- 2026-11-24, feedback round 1, Part 3 second pass: the repaired window now holds the side task's result too, as the four moves slide leaves it; the notes open from the four moves slide and no longer point to the close-up slides. Why: it follows the four moves slide now.
- 2026-11-24, feedback round 2: last slide of the example block. The repaired window holds the ticket and the case notes (the side task result is gone); the small four moves diagram with the three moves used lit (load it just in time, write it outside, shrink what is there), since the four moves slide no longer shows the ticket; the reply's note moved under the window. Notes name each move on the ticket, call back measure the change, and Bridge to What to remember and the store's rules. Why: feedback A, J.
- 2026-11-24, feedback round 2, follow-up: moved to the Extras, first after the divider (label Extras); the small four moves diagram and its captions are gone; notes stand alone. Why: presenter, the repair was hard to understand and does not belong in an introductory example.

## 19. One order, not the history (was 20, earlier 18 and 14)
- 2026-11-23, intro rework 2, section C fixes: the arrow into the tool appears with the tool (click 2), not before it; the result is the history's document with one row; the old call text is grey. Notes: the date comes before the month that depends on it. Why: visual and Feynman reviews.
- 2026-11-24, feedback round 1: was slide 13. Click 4: the small four moves diagram top right, load it just in time lit; the history's size moved down beside the document to make room. Notes name do in code at the code step. Why: presenter's decision 6.
- 2026-11-24, feedback round 1, numbers rule: calls `read_orders(customer)` and `read_orders(customer, item, month)`; call tags 34 wider and the tool box 20 narrower so the longer call fits; "about 90 orders"; the result says "one order, last month's order" (was order 4417, date, price). Exact values in one notes line. Why: presenter, no ids, fewer numbers.
- 2026-11-24, feedback round 1, Part 3 second pass: moved to the Extras (label Extras); notes stand alone, say where it fits (after the four moves) and end without a Bridge to a neighbour. Why: the four moves slide shows the move.
- 2026-11-24, feedback round 2: notes: fits in the example, before back to the ticket; no customer name.
- 2026-11-24, feedback round 2, follow-up: notes: it belongs with back to the ticket.

## 20. The case notes (was 21, earlier 19 and 15)
- 2026-11-23, intro rework 2, section C fixes: the case notes carry the doc glyph of the remember slide; at click 2 the cleared turns show as dashed outlines, gone at click 3. Notes: "a longer ticket"; clearing the old turns is named shrink what is there, beside write it outside. Why: Feynman [must] (the slide did a move it did not name) and visual review.
- 2026-11-24, feedback round 1: was slide 14. Click 4: the small four moves diagram top right, write it outside and shrink what is there lit; the case notes card 50 lower to make room; the read-back arrow turns navy after its click. Why: presenter's decision 6.
- 2026-11-24, feedback round 1, numbers rule: the order slab says "last month's order"; the case notes hold three short facts in words (last month's order, headphones, arrived broken), centred in the card (IntroCaseNotes centres 3 or 4 rows). Exact values in one notes line. Why: presenter, no ids, fewer numbers.
- 2026-11-24, feedback round 1, Part 3 second pass: moved to the Extras (label Extras); notes stand alone, say where it fits (after the four moves) and end without a Bridge to a neighbour. Why: the four moves slide shows both moves.
- 2026-11-24, feedback round 2: notes: fits in the example, before back to the ticket.
- 2026-11-24, feedback round 2, follow-up: notes: it belongs with back to the ticket.

- 2026-11-24, feedback round 2, second follow-up: a fourth fact, wants a refund; notes match the refund ticket. The notes of back to the ticket and one order, not the history, too.
## 21. Context compaction (was 22, earlier 20)
- 2026-11-23, intro rework 2, section X fixes: Headline now says the turns become a summary and a new window starts from it (the ticket stays); caption "many turns later, near the limit"; both windows shorter so the long one is filled almost to the top. Notes: the new window is said at the click where it appears; the consultant throws out the old letters (not the case notes' notepad). Why: Feynman [must] (headline against the picture, "ticket" used for two things) and visual review.
- 2026-11-24, feedback round 1: was slide 18. Click 3: the small four moves diagram bottom right, shrink what is there lit; the free bracket is violet only at its click. Why: presenter's mechanics note (the compaction extra is shrink what is there).
- 2026-11-24, feedback round 1, numbers rule: the summary says "last month's order, broken" (was order 4417). Why: presenter, no ids.
- 2026-11-24, feedback round 1, Part 3 second pass: notes only: the Bridge says it fits after the four moves slide. Why: the case notes left the flow.

## 22. How much an agent reads (was 23, earlier 22)
- 2026-11-23, intro rework 2, section X fixes: the grid and caps 20 higher, clear of the citation line. Notes: "read many times" instead of "paid for", and the cache said in plain words. Why: visual and Feynman reviews ("budget" is the window only).
- 2026-11-24, citation pass: citation line in the one form of the MCP and Subagents chapters ("Source: Author, linked title, Month Year"); full article title.

## 23. Attention is shared (was 24, earlier 23)
- 2026-11-23, intro rework 2, section X fixes: windows, bars and captions 10 higher. Notes: "six more tool results around the order" (matches the drawing); a trained model weights what matters but every piece still takes a share; "n² pairwise relationships" kept in the card, said in plain words. Why: visual [must], Feynman review.

## 24. The middle is read worst (was 25, earlier 24)
- 2026-11-23, intro rework 2, section X fixes: the curve and its middle points turn navy after their click, so the no-documents line is the only violet at the last click; the 80% gridline ends at the test tag. Notes: the "so what" (a long window has a long middle). Why: visual [must], Feynman review.
- 2026-11-24, citation pass: citation line in the one form of the MCP and Subagents chapters ("Source: Author, linked title, Month Year"); the "20 documents" detail left to the test tag and the notes.

## 25. More tools, worse choices (was 26, earlier 25)
- 2026-11-23, intro rework 2, section X fixes: each bar is violet at its own click. Notes: the second condition is a search-picked list, not only a shorter one; "fewer tokens" cut (no source); the move named. Open: `[verify]` the size of the full tool list. Why: Feynman [must] (two claims the source does not support), visual review.
- 2026-11-24, citation pass: citation line in the one form of the MCP and Subagents chapters ("Source: Author, linked title, Month Year").
- 2026-11-24, feedback round 2: notes: the Bridge names the tool slide by its new title.

## Context engineering and What to remember, feedback round 1 (then 11 to 16 and 18, earlier 10 to 16)
- 2026-11-23, intro rework 2, section C: built from the new cards. Components IntroRightContext, IntroFourMoves, IntroCodeStep, IntroOneOrder, IntroCaseNotes, IntroBackToTicket, IntroRemember, all on DgWindow. Notes in Mario's form, the consultant comparison carried on; ticket values from the writer notes; Sources added to cards 10 to 14 (research C.md, and two quotes of the Anthropic context-engineering guide checked on 23 November 2026). Divider 9 notes written.

## AGENTS.md (was 21, removed)
- 2026-11-23, intro rework 2, section X fixes: four clicks instead of three; the turns drop in at click 2, the file and its note "read again at every turn" turn violet alone at click 3; the load arrow turns grey after its click. Notes: where the file's text sits against the harness's instructions; the last rule named load it just in time. Why: visual [must] (two violet foci at one click), Feynman review.
- 2026-11-24, feedback round 2: removed from the Extras; its idea and source moved to the new Instructions slide (3). Why: feedback B.
- 2026-11-27, presenter decision: the example divider is titled "Context engineering on an example agent" (it must say that the agent is an example).
