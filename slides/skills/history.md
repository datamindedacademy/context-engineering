# Skills: history

What changed in which round and why, per slide.

- 2026-11-29, polish: slides 5, 7, 14 and 21 use the canvas better: a larger logo, illustration and timeline (SkillHistory); the folder tree evenly spaced and the where tags under their columns (SkillFolder); the file text 15px and the drawing centred (SkillRareCases); larger text on the exercise slide (SkillExercise). Words, clicks and layout unchanged. Why: presenter, polish pass after the simplification (empty areas, uneven spacing).

- 2026-11-29, polish, third pass: slide 21 (the exercise) made shorter and more visual, in one form with the RAG exercise slide: the test tickets as ids (their notes in the speaker notes), each step a few words with a small drawing of the chapter, the viewer tag with the path and the command. Why: presenter, fewer words and a family look for the exercise slides.

## 1. Typed from memory

- Round skills-rework-2 fix (23 November 2026): notes define policy against procedure before the runs (Feynman); run connectors end straight on the cards (visual).
- Feedback round 1 (24 November 2026): new example (story change): two colleagues type the procedure from memory; side by side, the typed requests, the resolutions and the replies (SkillTwoColleagues replaces SkillThreeRuns); title "Typed from memory, one ticket ends two ways"; ticket without its order number, no amounts on the slide; files renamed to 01-typed-from-memory.
- Feedback round 2 (24 November 2026): the customer's name removed from the slide (SkillTwoColleagues draws no customer line).
- Feedback round 3, phase 2 (27 November 2026): notes: the exercise data path (`exercises/data/policies/`), and that the agent of the Skills exercise only reads orders and shipments (Skills: correct the notes that contradict the exercise).
- 2026-11-29, simplification: the grey line under each resolution is gone (the notes say what each colleague's words lead to); the resolution is one bold line per column with a large "≠" on the divider between them; the reply row stays. Why: presenter, draft 6 approved with the reply row kept.
- 2026-11-30, redesign: the table became one picture: the ticket forks into two lanes, one per colleague, each ending in a tag with the resolution and the reply, the "≠" between the tags (SkillTwoColleagues). Why: presenter, approved draft.

## 2. The instructions grow

- Round skills-rework-2 fix (23 November 2026): window 290 high with taller procedure slabs (name plus 'procedure'), nearly full; a navy bracket IN THE INSTRUCTIONS marks the procedures as part of the instructions (visual must, Feynman); [verify] for the measured sizes in Open.
- Feedback round 1 (24 November 2026): one-line title "In the instructions, every turn reads all five"; ticket without its order number.
- Feedback round 2 (24 November 2026): window redrawn ("I have no idea what those things are in the context window"): the ticket and the instructions as one block that visibly holds the five procedures; broken item marked at click 1, a bracket on the other four ("read on every turn anyway") at click 2. Tool list, the IN THE INSTRUCTIONS bracket, the "procedure" sub lines and the customer's name dropped. SkillWindow rebuilt (instr, sub, rows, ticket).
- Feedback round 3, phase 2 (27 November 2026): the procedure row "broken item" is now "refund", as the exercise file (Skills: one name for the skill); notes too.
- 2026-11-29, simplification: the grey notes under the two labels removed; one bold line each: "the one this ticket needs" (replaces "refund", which repeated the row) and "the other four, read anyway". The sub line "with five procedures" stays: it says what the rows are.

## 3. One procedure per ticket

- Round skills-rework-2 fix (23 November 2026): same window geometry as slide 2 and less full at every state; the match note quotes the description ('arrived broken, damaged or defective'); caption cut to one line (AGENT SKILLS and the history); notes say years, not months (visual must, Feynman).
- Feedback round 1 (24 November 2026): one-line title "A skill loads only the procedure a ticket needs"; ticket without its order number; the small four moves diagram (DgFourMoves) with load it just in time lit at click 3, named in the notes.
- Feedback round 2 (24 November 2026): the small four moves diagram (DgFourMoves) and its label "Load it just in time" removed (bloat); the notes name the move in one sentence. The window: the instructions block now holds one line per skill; no tool list; no customer name.
- Feedback round 3, phase 2 (27 November 2026): skill `refund`; the match quotes the exercise's first description ("asks for money back"); the call is `get_skill_instructions`, the exercise's tool; the history line under the drawing gave way to one line ("Each procedure waits on disk until a ticket needs it"): the history has its own slide now. Notes rewritten; Bridge to the history slide.
- Review fix (27 November 2026): Bridge leads to the trade-off again ("that sounds free").
- 2026-11-29, simplification: the grey notes removed (the quote of the description, "only for this ticket") and the procedure slab's sub line "steps and reply form"; one bold line each: "its description matches", "only this procedure enters"; the quote and the details stay in the notes. Caption unchanged.

## 4. What you get, what you pay

- Round skills-rework-2 fix (23 November 2026): first GET sub shortened to one line; notes give the refund limit as the step that must always hold, and that every line is paid on every load (Feynman, visual).
- Feedback round 1 (24 November 2026): columns "What it provides" and "What to keep in mind" (the RAG chapter's words), three short items each; title "The team's steps, but the description decides"; SkillTradeOff reads items with an optional sub line.
- Feedback round 2 (24 November 2026): every item rewritten as a plain statement that continues its heading, sub lines folded in ("The description decides" became "You are limited by how well the description matches the ticket"); title "The team's steps load if the description matches"; headings kept (shared with the RAG chapter).
- Feedback round 3, phase 2 (27 November 2026): still slide 4 after the review fix; a strip on top draws the mechanism of the title: the ticket, matches, the description ("… or asks for money back."), loads, the body; the items cut to one line each; the columns at clicks 1 and 2 (SkillTradeOff, flow added) (Skills: add drawings).
- Review fix (27 November 2026): Bridge leads to the history slide.
- 2026-11-29, simplification: the two columns of text tags became a 3 x 2 grid of small drawings with a short bold line each (the form of the RAG trade-off slide, RagGetPay); the items shortened; the grey line "and the reply form" in the strip's body box removed (SkillTradeOff, all SVG).

## 5. Where skills come from

- Feedback round 3, phase 2 (27 November 2026): new slide in the flow (user decision; an approved exception to the brief's rule that history is not a slide of its own): a timeline of four points, years only (2025 the gap, 2025 the folder with two required fields, 2025 other agents and the open standard, 2026 the foundation and more than 70 platforms), the Anthropic logo (from anthropic.com) and the skills illustration on the left, citation line (SkillHistory). Replaces the Extras "Agents needed a portable way to carry expertise" and "One provider's skills became an open standard", whose timeline had the adopters after the standard and the two fields with the standard (Skills: the history of skills at Anthropic).
- Review fix (27 November 2026): moved after "The team's steps load if the description matches", just before the Part 1 divider (files renamed to 05-where-skills-come-from), so it does not split the solution from its trade-off; the first point cut (the first slides show the problem; the quote stays in the notes); three points, the year once per year; title "Skills began at Anthropic, now an open standard" (one line). Bridges fixed.
- 2026-11-29, simplification: the grey note under each point removed (two required fields, open standard the same year, more than 70 platforms: in the notes); one bold line per point; source line kept.

## 6. Part 1 divider (was 5)

- Feedback round 3, phase 2 (27 November 2026): now slide 6; notes say "the refund skill".

## 7. A skill is a folder (was 6)

- Round skills-rework-2 fix (23 November 2026): title order follows the tree (scripts, then references) on card and page; tag mains no longer repeat the file names; references/ turns violet at its click; notes point to ideas, not slides (Feynman must, visual).
- Feedback round 1 (24 November 2026): references/ holds partner-items.md and warranty.md, made up and marked WHAT IF; click 4: where the folder lives, in the repo (project skill) or in your home folder (personal skill), checked against agentskills.io and the coding agent's docs; title "A skill is a folder with a SKILL.md".
- Feedback round 3, phase 2 (27 November 2026): now slide 7; the real folder of the exercise's refund skill (`SKILL.md`, `scripts/refund_facts.py`, `references/item-of-150-euro-or-more.md`), the made-up `partner-items.md`, `warranty.md` and the WHAT IF pill removed; each part's card shows a peek at its real first lines (SkillFolder) (Skills: add drawings, one name, the exercise's reference).
- 2026-11-29, simplification: the peeks at the files' first lines are gone, each card is one bold line level with its part of the tree; the grey notes under "In the repo" and "In your home folder" are gone, three heads and one head say who gets the skill; the notes already say all of it. Why: presenter, draft 7 approved.

## 8. The front matter (was 7)

- Round skills-rework-2 fix (23 November 2026): path above the card in monospace, normal case; blank line cut so the card clears the footer; description lines violet from click 2 to the end, later groups navy; 'subagent runs' replaced by 'and more' in the drawing and plain words in the notes (Feynman, visual).
- Feedback round 1 (24 November 2026): one-line title "SKILL.md opens with a name and a description".
- Feedback round 3, phase 2 (27 November 2026): now slide 8; the real front matter of `exercises/3-skills/skills/refund/SKILL.md` (name refund, the first description), a line from each field to its tag at click 2 (SkillFrontMatter) (Skills: add drawings, one name). Notes: the description is the exercise's starting one, keywords only.
- 2026-11-29, simplification: the grey notes "a short id" and "extensions to the standard" removed; "what it does and when to use it" stays under description (the definition Part 2 builds on).

## 9. Three levels (was 8)

- Round skills-rework-2 fix (23 November 2026): level texts centred on their slabs, the level 2 note dropped, the body slab taller so levels 2 and 3 have room; disk rows for the body and references/scripts in monospace; notes name Part 1's trade-off and tie the 300 tokens to the procedure file (Feynman, visual).
- Feedback round 1 (24 November 2026): one-line title "A skill enters the window in three levels".
- Feedback round 2 (24 November 2026): window: the skill's description is a row inside the instructions block; no tool list.
- Feedback round 3, phase 2 (27 November 2026): now slide 9; the skill tools slab in the window at level 1, "about 800 tokens" in the level note (SkillWindow: tools; SkillThreeLevels) (Skills: show the fixed cost of the skill tools). Notes name the three tools and the measured split.
- Review fix (27 November 2026): the folder card and the folder name dropped from the disk column, cap "THE PARTS, BY LEVEL", so the column does not read as file order; notes say so.
- 2026-11-29, simplification: the grey notes removed ("with the skill tools, about 800 tokens", "a reference, or a script's output"), and the sub lines "with one line per skill", "three definitions" and "the steps"; one cap and one bold line per level.
- 2026-11-30, redesign: the three columns (part on disk, slab, level label) became three moments of the same window side by side, one per level (SkillThreeLevels); the first note paragraph follows. Why: presenter, approved draft.

## 10. A script runs outside the window (was 9)

- Round skills-rework-2 fix (23 November 2026): the script box shows three grey lines of its code; the call arrow turns grey with the call slab at click 2; notes point to ideas, not slides, and follow the real output order (Feynman must, visual).
- Feedback round 1 (24 November 2026): one-line title "Only the script's output enters the window"; the call without the order number, the output cut to two real lines without the order id.
- Feedback round 2 (24 November 2026): the grey window follows "Three levels" (description row inside the instructions, no tool list); notes say "the headphones ticket".
- Feedback round 3, phase 2 (27 November 2026): now slide 10; the call is `get_skill_script(…)`; a note at the body at click 1: step 2 says "run" (SkillScript: step) (Skills: the step must tell the agent to run the script, the tools of the exercise); real code lines; notes: the output as the hints print it, about 60 tokens.
- Review fix (27 November 2026): the skill tools slab in the window, grey, as on "Three levels" (SkillScript: tools).
- 2026-11-29, simplification: the grey notes removed ("the script runs; it is not read", "its code never enters", "a few lines"), and the sub lines "with one line per skill" and "three definitions"; one bold line per label.

## 11. Part 2 divider (was 10)

- Round skills-rework-2 write B (23 November 2026): notes in Mario's divider form (part, minutes, what it does, what to remember).
- Feedback round 3, phase 2 (27 November 2026): now slide 11; notes say "the refund skill".

## 12. What and when (was 11)

- Round skills-rework-2 write B (23 November 2026): new slide. The silent-earbud ticket over two descriptions, a vague one and the real one with WHAT and WHEN brackets; "no sound" lights up in both (SkillWhatAndWhen).
- Round skills-rework-2 fix B (23 November 2026): notes pay the trade-off (the long description is read on every turn), call back the front matter slide, drop the unseen "not for" part; caption "names the customer’s words: “no sound”"; vague box as tall as the good one. From the Feynman and visual reviews.
- Feedback round 1 (24 November 2026): one-line title "Say what the skill does and when to use it".
- Feedback round 2 (24 November 2026): the customer's name removed from the slide and the notes.
- Feedback round 3, phase 2 (27 November 2026): now slide 12; rebuilt (SkillWhatAndWhen): two tickets, the silent earbuds and the sweater; the exercise's first description (keywords only) gets both wrong, the solution's description (WHAT, WHEN, NOT) gets both right; a cross or a tick per ticket (Skills: add the description that loads when it must not). Notes rewritten.
- Review fix (27 November 2026): the part labels WHAT, WHEN, NOT horizontal and larger.

## 13. Only what it can't know (was 12)

- Round skills-rework-2 write B (23 November 2026): new slide. A made-up draft of general advice, struck out, against the real body's steps and reply form (SkillOnlyYourSteps).
- Round skills-rework-2 fix B (23 November 2026): reply lines appear at click 3, not with the steps; draft cap "A FIRST DRAFT" so the verdict waits for its click; headings stay navy; "…" shows the cut steps; notes say why the limits stay in the policies. From the visual and Feynman reviews.
- Feedback round 1 (24 November 2026): one-line title "Write only what the model can't know".
- Feedback round 3, phase 2 (27 November 2026): now slide 13; the real lines of the refund body (steps 4 and 5, "What we do"); notes: the body does name the limits, as the exercise's debrief asks (Skills: correct the notes that contradict the exercise).
- 2026-11-29, simplification: the grey notes under the three captions removed; "cut it", "your steps", "your reply form" stay.

## 14. Rare cases wait outside (was 13)

- Round skills-rework-2 write B (23 November 2026): new slide, a what if. The partner-item case moves from the body to references/partner-items.md; three real tickets read only SKILL.md, the rare one reads the reference (SkillRareCases).
- Round skills-rework-2 fix B (23 November 2026): "never read" gives way to a violet "read / only by the ticket that needs it" at click 3; the WHAT IF pill sits on the rare lines from state 01 and moves with them; rare lines violet, navy, violet; SKILL.md shrinks when they leave; notes say the drawn case is short to fit and move "one level deep" to the end. From the visual and Feynman reviews.
- Feedback round 1 (24 November 2026): one-line title "Move rare cases to references"; notes tie partner-items.md to the folder slide.
- Feedback round 2 (24 November 2026): customer names removed from the notes.
- Feedback round 3, phase 2 (27 November 2026): now slide 14; the exercise's case: step 4 (an item of 150 euro or more) moves to `item-of-150-euro-or-more.md`, the steps under it move up; two ticket tags instead of four (headphones and earbuds, then the vacuum cleaner); the WHAT IF pill removed (SkillRareCases: tail added, pill dropped) (Skills: reduce the ticket boxes, use the exercise's case).
- Review fix (27 November 2026): the solution's SKILL.md (step 2 runs refund_facts.py, as on the script slide); the reference card shows the real first lines of `item-of-150-euro-or-more.md` (refLines); the step's lines fade as they move.
- 2026-11-29, simplification: the grey notes under "not read" and "read" removed; the prices under the tickets stay (they say why only the vacuum cleaner reads the reference).

## 15. Part 3 divider (was 14)

- Round skills-rework-2 write C (23 November 2026): divider notes give the minutes, what the part does and what to remember from it.
- Feedback round 1 (24 November 2026): notes name the new test (one agent builds, another tests).
- Feedback round 2 (24 November 2026): notes name the new slide on MCP server or skill; about 13 min.
- Feedback round 3 (27 November 2026): notes drop the four questions and the test (both left the flow); about 9 min.
- Feedback round 3, phase 2 (27 November 2026): now slide 15; no change.

## 16. Always needed stays put (was 15)

- Round skills-rework-2 write C (23 November 2026): new slide. The window with the short list; what every ticket needs (from the solution's instructions) into the instructions, a skill on disk for what only some tickets need; the question to ask of every line.
- Feedback round 1 (24 November 2026): one-line title "What all tickets need stays in the instructions".
- Feedback round 2 (24 November 2026): window: the five skill lines inside the instructions block, no tool list; the arrow from EVERY TICKET NEEDS goes into the top of the block.
- Feedback round 3, phase 2 (27 November 2026): now slide 16; skill `refund`; "the job, in four steps", as the exercise's instructions; notes too.
- 2026-11-29, simplification: the grey note "read only when a ticket matches" and the window's sub line "with one line per skill" removed.

## 17. A skill may not load (was 16)

- Round skills-rework-2 write C (23 November 2026): new slide on `cracked-vacuum` (189 euro), a what if: the skill does not load, step 6 stays on disk, the refund call goes out, the store's refund tool refuses above 100 euro per ticket (the check in code).
- Round skills-rework-2 fix C (23 November 2026): the refund call drops in coral (the danger), grey after; notes: the vacuum ticket named as the one from the rare cases, "budget" kept for the window only, "hook" explained, the step 5 aside cut. From the Feynman and visual reviews.
- Feedback round 1 (24 November 2026): one-line title "A must-hold step can't depend on a skill"; ticket without its order number; the call "refund(about 190 euro)", the note "above the limit".
- Feedback round 2 (24 November 2026): window as on "One procedure per ticket" (no tool list); the customer's name removed from the slide and the notes; notes point to the trade-off at the start of the chapter; Bridge leads to the new MCP server or skill slide.
- Feedback round 3, phase 2 (27 November 2026): now slide 17; skill `refund`, its step 5 (the refund limit) on the card; notes: step 5, the store's refusal in `support/store.py`, and that the Skills exercise has no refund tool (a what if).
- Review fix (27 November 2026): cap "SUPPOSE IT DOES NOT LOAD"; the card shows steps 4 and 5, which would both stop the vacuum's refund; notes: the ticket matches most of the time, step 5 is the rule that must hold.
- 2026-11-29, simplification: "nothing in the window says stop", "a check in code, on every ticket" and the refusal's "above 100 euro per ticket" are gone (in the notes); the Introduction's code box with an arrow into the refusal shows where the check runs. Why: presenter, draft 8 approved.

## 18. MCP server or skill (was 17)

- Feedback round 2 (24 November 2026): new slide (user decision): an MCP server against a skill that tells the agent to run a CLI or call an API, for the same service; four rows, two per click (the skill wins the window and the setup, the server wins the clients and the sign-in), the takeaway at click 3 (SkillServerOrSkill). Research in `research/E-server-or-skill.md`. The Four questions and every later slide move up one number; the Extras are now 22 to 26.
- Feedback round 3 (27 November 2026): Bridge leads back to the ticket, not to the four questions (moved to the Extras).
- Feedback round 3, phase 2 (27 November 2026): now slide 18; no change.

## 19. Back to the ticket (was 18)

- Round skills-rework-2 write C (23 November 2026): new slide; both tickets side by side, one row per step with the fixture values (skill, facts, resolution, the reply in the team's form).
- Round skills-rework-2 fix C (23 November 2026): replies as two reply cards with four short lines ("Money in 5 working days"), the divider grows with the rows; notes: the earbud ticket named as the one from the rule on descriptions, the three runs come back with a [verify]. From the visual and Feynman reviews.
- Feedback round 1 (24 November 2026): one-line title "Back to the ticket: both follow the procedure"; rounded values (2 weeks and about 1 week after delivery, about 90 and about 60 euro), replies "Refunded in full" and "Money within a week"; notes call back the two colleagues, exact values stay there.
- Feedback round 2 (24 November 2026): the customers' names removed from the slide (SkillBothTickets draws none) and the notes.
- Feedback round 3 (27 November 2026): now slide 18 (files renamed to 18-back-to-the-ticket) after the four questions and the test left the flow; Bridge leads to "What to remember about skills".
- Feedback round 3, phase 2 (27 November 2026): now slide 19; trimmed to three rows (SKILL refund, RESOLUTION, REPLY "the team's four sentences"), shorter tickets, no reply cards and no facts row; the facts stay in the notes (SkillBothTickets rebuilt) (Skills: trim "Back to the ticket").
- Review fix (27 November 2026): the reply row is one line both tickets share, across both columns; taller rows and larger text fill the slide (SkillBothTickets: span).
- 2026-11-30, redesign: the table became one picture: both tickets run into one skill card and come out as their own resolution; a dashed arrow from the skill to the reply line (SkillBothTickets). Why: presenter, approved draft.

## 20. What to remember about skills (was 19)

- Round skills-rework-2 write C (23 November 2026): new slide in Mario's form, four columns, one drawing each from the chapter; Bridge to the medium exercise.
- Round skills-rework-2 fix C (23 November 2026): column 4 keeps only the mini flow, larger and centred; the drawing sits lower; notes ~2 min and the chapter's one line before the Bridge. From the visual and Feynman reviews.
- Feedback round 1 (24 November 2026): notes name the new test.
- Feedback round 3 (27 November 2026): now slide 19 (files renamed to 19-what-to-remember-about-skills); column 4 reads "A skill for some tickets, / the instructions for all, / code for what must hold" ("test on your tickets" dropped with the test slide); notes drop the test.

## 21. Exercise

- Feedback round 3, phase 2 (27 November 2026): new slide, the last of the chapter: the ticket and the four test tickets, the five steps of the exercise one line each, what to watch in the viewer (`runs/view.html`) (SkillExercise) (General: add a short lead-up slide before each exercise).

# Out of the flow

Slides that left the chapter flow on 27 November 2026. Moved slides keep their number from before the move; their files are in `extras/`. Feedback round 3, phase 2 (27 November 2026): the extras say `refund` for the skill and the exercise data path.
- Feedback round 3, phase 2 (27 November 2026): now slide 20; column 4 draws three places for know-how (the instructions at the floor of the window, a skill on disk with a dashed arrow in, a code box) instead of the four questions flow (SkillRemember); Bridge to the exercise slide.
- Review fix (27 November 2026): title "Exercise: the refund procedure as a skill" (one line); the viewer command `uv run python -m support.view` beside runs/view.html.
- 2026-11-29, simplification: the viewer tag's grey line shortened to "the tokens of each block, and what each ticket loads"; the form (a list of steps) unchanged.

## Extras 18. Four questions

- Round skills-rework-2 write C (23 November 2026): new slide in Mario's decision-flow form: must hold (code), every ticket (instructions), exact (a script), steps only some tickets need (a skill), else leave it out.
- Round skills-rework-2 fix C (23 November 2026): questions 2 and 3 swapped (exact before every ticket, so both code answers come first); takeaway line "Most know-how ends up outside a skill." at a fourth click, as on Mario's flows; examples at 14px. From the Feynman and visual reviews.
- Feedback round 1 (24 November 2026): one-line title "Four questions decide if it belongs in a skill".
- Feedback round 3 (27 November 2026): moved out of the flow to `extras/pages/` and `extras/notes/` with the flowcharts of the other chapters (General: move the flowchart slides out of the chapters); file names and `outline: 18` kept, label 'Extras', notes path fixed; notes open on Part 3 of Skills, say "the refund limit of the vacuum ticket", and end on "Where it fits" instead of the Bridge. Card in `extras/outline.md`.

## Deleted: Extras 23. Why skills

- Round skills-rework-2 write X (23 November 2026): new slide; the article's paragraph as an evidence card (SkillScreenshot), the sentence on portable expertise underlined, citation line.
- Round skills-rework-2 fix X (23 November 2026): title is now the claim ("Agents needed a portable way to carry expertise"); second quote cut from the notes (Feynman review).
- Citation pass (24 November 2026): citation line in the one form of the MCP and Subagents chapters ("Source: Anthropic, linked title, Oct 2025"); the screenshot's grey label cut (it said the same as the citation line), SkillScreenshot draws no label now.
- Feedback round 3 (27 November 2026): moved out of the flow to `extras/pages/` and `extras/notes/` (General: remove the extras slides from the chapters); file names and `outline: 23` kept, notes path fixed. Card in `extras/outline.md`. Comes back into the flow in a later step (Skills: the history of skills at Anthropic).
- Feedback round 3, phase 2 (27 November 2026): deleted, page and notes; the history slide of the flow, "Skills began at Anthropic, now an open standard", replaces it. Card removed from `extras/outline.md`.

## Deleted: Extras 24. Where skills come from

- Round skills-rework-2 write X (23 November 2026): new slide; launch, open standard, four providers that document it, one per click (SkillOpenStandard). Years on the slide, months in the notes.
- Round skills-rework-2 fix X (23 November 2026): title is now the claim ("One provider's skills became an open standard", short enough for one line); card note on two lines; months dropped from the notes (course brief: years); Parquet comparison for an open standard added.
- Feedback round 3 (27 November 2026): moved out of the flow to `extras/pages/` and `extras/notes/` (General: remove the extras slides from the chapters); file names and `outline: 24` kept, notes path fixed. Card in `extras/outline.md`. Comes back into the flow in a later step (Skills: the history of skills at Anthropic).
- Feedback round 3, phase 2 (27 November 2026): deleted, page and notes; the history slide of the flow, "Skills began at Anthropic, now an open standard", replaces it. Card removed from `extras/outline.md`.

## Extras 25. Deterministic where you can

- Round skills-rework-2 write X (23 November 2026): new slide; one step run three times in words and three times as refund_facts.py (SkillSameStep). The guide's "Prefer scripts for deterministic operations" checked, its [verify] dropped.
- Round skills-rework-2 fix X (23 November 2026): wrong run moved to RUN 3 to match "Left out or typed in"; the wrong run stays coral after click 2; connectors removed, runs moved left; title "A script gives the same count every run"; notes say "in words in SKILL.md" and call the wrong run an illustration until verified.
- Feedback round 1 (24 November 2026): weeks on the slide (2 weeks; 5 weeks from the order date), no order id; notes no longer call back the three runs of the first slide.
- Feedback round 2 (24 November 2026): the note under the step says "the headphones", not the customer's name; notes too.
- Feedback round 3 (27 November 2026): moved out of the flow to `extras/pages/` and `extras/notes/` (General: remove the extras slides from the chapters); file names and `outline: 25` kept, notes path fixed. Card in `extras/outline.md`.

## Extras 26. Progressive disclosure table

- Round skills-rework-2 write X (23 November 2026): new slide; the provider's table from the engineering article, cropped, full width (SkillScreenshot), citation line.
- Round skills-rework-2 fix X (23 November 2026): title "The provider's numbers for each level" (the term progressive disclosure was never explained); notes explain the term, fix the level 1 sentence, and tie <5k tokens to the 500-line limit.
- Citation pass (24 November 2026): citation line in the one form of the MCP and Subagents chapters ("Source: Anthropic, linked title, Oct 2025"); the screenshot's grey label cut (it said the same as the citation line), SkillScreenshot draws no label now.
- Feedback round 3 (27 November 2026): moved out of the flow to `extras/pages/` and `extras/notes/` (General: remove the extras slides from the chapters); file names and `outline: 26` kept, notes path fixed. Card in `extras/outline.md`.

## Deleted: Test with another agent (was 20)

- Round skills-rework-2 write C (23 November 2026): new slide; a fresh agent with only the skill and a ticket from your own tickets, its steps checked, a guess marks an unclear line, fix and run again.
- Round skills-rework-2 fix C (23 November 2026): the window is the chapter's window (instructions, the one description, tool list, ticket in grey, the SKILL.md body in focus); notes: the fresh agent keeps the instructions and tools, the guessed step points at step 3 of the real skill, Claude A and B introduced. From the visual [must] and the Feynman review.
- Feedback round 1 (24 November 2026): new message (story change): build a skill with one agent from your own tickets, test it with another, fresh agent; where it guesses, fix and run again (SkillBuildTest replaces SkillFreshAgent); title "Build a skill with one agent, test it with another"; no ticket ids; files renamed to 19-test-with-another-agent.
- Feedback round 3 (27 November 2026): deleted, page and notes (Skills: remove "Build a skill with one agent, test it with another"; the testing approach comes up in the Introduction and at the end of the deck). SkillBuildTest stays, unused.

## Deleted: Extras divider (was 22)

- Round skills-rework-2 write X (23 November 2026): section index "Skills · Extras" (as the Introduction's), notes list the four extras.
- Round skills-rework-2 fix X (23 November 2026): notes list the four extras by their new titles.
- Feedback round 3 (27 November 2026): deleted (General: remove the extras slides from the chapters). The Extras live in `extras/`, imported by an extras file at the end of the deck.
