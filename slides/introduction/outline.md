# Context engineering: Introduction

Outline of the Introduction chapter only. The other chapters have their own owners. One `## N.` card per slide; the page for card N is `pages/NN-slug.md` with `outline: N`, and its speaker notes are `notes/NN-slug.md`, the only copy of what the speaker says. The chapter divider (the title slide and the owner's notes) is `parts/01-introduction.md`, which imports `introduction/slides.md`. The part dividers (Parts 2 and 3) and the example divider are cards with `**Type**: Section divider` and pages in `pages/`, so the deck shows them in order; they have no Beat and no Headline. The story and its decision log are in `story.md`; what changes on a slide, and why, goes to `history.md`. The extras (slides outside the flow) are in `extras/`, with their own `extras/outline.md`; a separate extras file at the end of the deck imports them (since 27 November 2026).

## The story

**Question.** What does the model read at each step, and how do you keep only what that step needs?

**Big idea.** The right context at the right time: keep only what the step needs in the window.

**Promise.** After the Introduction, you can look at an agent's window at one step, say what that step needs, and keep the rest out: in code, in a smaller tool result, or in notes outside the window.

From: they give the agent a tool that returns all the data and trust the big window. To: they ask of each piece in the window "does this step need it?".

The Introduction is introductory. It does not follow the pattern of the technology chapters. Since feedback round 2 (24 November 2026) it gives the concepts first, in general terms, and the example after them. Three parts; Parts 2 and 3 have a divider in the form of Mario's chapters ("Introduction · Part N of 3"); Part 1 has none since 27 November 2026 (the opening of the deck is reduced: the chapter divider leads straight into the first slide); its slides carry the label "Part 1 of 3 · What the agent sees", so the Part 2 divider's "Part 2 of 3" follows a named Part 1. Part 3 ends on the map of the course, "Each later chapter repairs one part of this window": an agent's window with the methods of Part 3 on it and the later chapter that repairs each part. Then "What to remember". Then, as the last block of the chapter, the example with its own divider ("Context engineering on an example agent"): what the agent is and what the problem is, on one ticket (no repair: the later chapters bring the solutions). The chapter ends on the problem slide; the next slide in the deck is the "Workshop setup" divider (presenter decision, 30 November 2026: before, the map and What to remember came after the example). The extras are not in the chapter: good slides outside the flow, for the presenter to integrate later, in `extras/` and shown at the end of the deck.

The four methods are shown in full once, on one slide, with the shared diagram `DgFourMoves` (`components/dg/`): one context window, and a mark on a fixed side for each method. It is the heart of Part 3 and shows the four methods in general terms, one per click, each with its name and its one line; the window changes with each method. No slide per method. The technology chapters do not show the diagram (feedback round 2); slide 12 names each later chapter's methods in words, as the deck's final recap does. Two practices follow it and hold for every method, with titles that say so: "For every method: do in code what needs no model" and "For every method: evaluate performance after changes" (run the same set of your own tasks before and after a change to the context, and compare; it points to the agent evaluation course by its role). The testing approach is stated once in the chapter, on "For every method: evaluate performance after changes"; What to remember does not repeat it (General action point: testing in the Introduction and at the end of the deck only). No example slide shows the four methods diagram; slide 12 names the methods in words. "Back to the ticket" (the repair with three methods) and its two close-ups ("One order, not the history" and "The case notes") are extras (`extras/`).

## Section shape

| Section | Part | Question | GOAL | TRADE-OFF | Slides | Minutes |
| --- | --- | --- | --- | --- | --- | --- |
| What the agent sees | 1 of 3: What the agent sees | What does the model have to work with at each step? | Know what is in the window at each step. | Tools let the model act, look up and compute, and everything stays in the window for every later turn. `[added]` | 1 to 4 | 7 |
| Why more context makes answers worse | 2 of 3: Why more context makes answers worse | It all fits, so why not give the model everything? | Answers that stay right for the whole task. | Each piece you add may help one step, and it is one more thing to mix up at every later step. | 5 to 6 | 3 |
| Context engineering | 3 of 3: Context engineering | What belongs in the window, and how do you keep the rest out? Which later chapter repairs which part? | The right context at the right time. | Too little and the model guesses; too much and it gets lost. `[added]` What you keep out must be easy to bring back. | 7 to 12 | 11 |
| What to remember | none | What do you take away? | | | 13 | 2 |
| An example | none (its own divider) | What is the agent, and what is its problem? | See the problem on one ticket. | | 14 to 16 | 4 |

Dividers: 5 (Part 2), 7 (Part 3), 14 (the example). Part 1 has no divider since 27 November 2026 (General action point: reduce the opening slides); "What to remember" has no divider, as in Mario's chapters.

## Voice

Spoken, plain, short sentences, second person. A term is defined in the sentence that first uses it. Numbers are said the way a speaker says them; exact values go in the notes with their source.

The room is data engineers. They know agent, harness and tool from the precursor course. The model is described as what it is, the component they build with, never as a colleague or a new hire.

One word, one meaning. The terms come from `slides/RUNNING-EXAMPLE.md`, word for word: model, harness, agent, tool, tool result, context window, context, budget, instructions, ticket, reply, resolution, order history, case notes. "Budget" is the context window only, never money. Say "instructions". The instructions are made of the system prompt and files such as AGENTS.md (user, feedback round 2); the Instructions slide names both, everywhere else "instructions".

The method names, the same in every chapter and in the notes: load it just in time, write it outside, shrink what is there, isolate it. "Load it just in time" is a tool or search that brings in only what the step needs. "Shrink what is there" cuts what is already in the window. Other names (write, select, compress) are not used, also not in the notes.

Notes follow the form of Mario's chapters: the minutes first ("~2 min."), `[click]` where the speaker clicks, the point of the slide, and a last line "Bridge:" to the next slide. Notes never say slide numbers. One everyday comparison per idea, spoken in the notes and carried to the slides that build on it.

## The running example

The store's customer support agent, as `slides/RUNNING-EXAMPLE.md` describes it. It is hypothetical.

- Concepts first, example after (feedback round 2, 24 November 2026): Parts 1 to 3 and the two practices use general labels only (user message, tool, tool call, tool result, data, notes, task). The example terms (store, ticket, order, order history, orders tool, case notes) appear only in the example block, in What to remember, and in the extras. `[open]` Since the reorder of 30 November 2026, slide 12 (the map of the course) comes before the example and still shows example terms (support agent, ticket, `read_orders(customer)`, order history): see card 12.
- The example block, the last of the chapter (since 30 November 2026): the support agent on its own short slide (the store, the agent, its one tool that reads the customer's orders: the orders tool); then one problem slide: its first ticket, the whole order history in the window, and the reply added last. The map of the course (slide 12, before What to remember) shows an agent's window with the later chapter that repairs each part (RAG the passages, MCP the tool list and the order history, Skills the procedure, Subagents the findings), with its methods, as in the deck's final recap.
- The ticket and its values come from the exercise fixtures (writer notes, 23 November 2026). No other number about the ticket or the order history is invented on a slide. The ticket on the slides: "I want a refund for the broken headphones I bought last month." (feedback round 2). The slides show the quote alone, with no label under it and no customer name; the fixture's name stays in the notes' exact values only.
- The problem: for a ticket about one order, the orders tool returns the whole order history. All of it stays in the window, and the reply, added last, closes the request with a fact from a look-alike entry: "These headphones were already refunded in December 2022." `[verify]` the fixtures show no refunded 2022 order (see card 16).
- No repair in the Introduction (feedback round 2, follow-up): the later chapters bring the solutions. The repair (the orders tool returns one order, the case notes, the old turns cleared) is an extra, "Back to the ticket" (`extras/`).
- At the end of the chapter the agent still has the problem, and it does not know this store's rules. The Bridge on the problem slide hands over to the workshop setup, then RAG.
- `[verify]` `RUNNING-EXAMPLE.md` and the other chapters may expect the agent to leave the Introduction with the one-order tool and the case notes; that repair is now only an extra.

## Names

- No product, vendor or organisation names on slides. Generic labels: model provider, chat client, coding agent, database.
- Allowed on slides as terms: model, tool, harness, context window, context, budget, instructions, tool list, tool call, tool result, user message, reply, and the four method names; from the example divider on, also ticket, order history, orders tool and case notes.
- `AGENTS.md` (the name of the file convention) and "system prompt" are allowed on the Instructions slide.
- MCP, RAG, Skills and Subagents appear on one slide only, slide 12, which names the chapter that repairs each part of the support agent's window (decided form of the action point "Introduction", 27 November 2026). No other links between chapters on the slides. The notes may say that later chapters go deeper into each method, at goal level only.
- Source names (authors, companies) appear in the card's Sources, in the notes, and on the slide only in the citation line: `<p class="sm-src">Source: Author, <a href="URL">Title</a>, Month Year</p>` (the form of the MCP and Subagents chapters; the year alone when the month is unknown), bottom left, only for a published source behind a number, a chart, a quote or a screenshot on that slide. No citation for the presenters' own data or the course exercise.

## 1. The limits of a model
- **Title**: A model only writes text
- **Section**: What the agent sees
- **Beat**: under the hood
- **Headline**: A model can't act, knows only its training, and predicts, so an exact answer can be wrong.
- **Visual**: mechanism: the model and the context window it reads; three limits appear one per click, each on its object: it only writes text, so it can't act; its training, up to a date and nothing of yours; it predicts the next word, so an exact answer can be wrong.
- **Sources**: https://platform.claude.com/docs/en/build-with-claude/context-windows (context window vs training data; read 2026-11-23). Predicting, and exact steps in code: Anthropic, Equipping agents for the real world with Agent Skills, 2025-10-16 ("sorting a list via token generation is far more expensive than simply running a sorting algorithm"; "the deterministic reliability that only code can provide"): https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills

## 2. Instructions
- **Title**: Instructions tell the model its job
- **Section**: What the agent sees
- **Beat**: under the hood
- **Headline**: The instructions are made of the system prompt (role, rules, tone and format) and files such as AGENTS.md, and the model reads them at every turn.
- **Visual**: mechanism, a light reminder: one instructions block at the floor of the window, with two rows inside: system prompt and AGENTS.md. Three chips (role, rules, tone and format) point at the system prompt row; the AGENTS.md files as one folder tree (the home folder, the repo in it, a subfolder in that, each with its AGENTS.md; what each covers is in the notes), a bracket over the three files and one arrow into the AGENTS.md row: they join into one text (redesign, 30 November 2026); the whole block is "read at every turn". No third row (feedback round 2: AGENTS.md belongs inside the instructions).
- **Sources**: agents.md ("a README for agents"; nested files per package; "The closest AGENTS.md to the edited file wins"; "used by over 60k open-source projects"; fetched 2026-11-24): https://agents.md/. Home-folder level and the joined chain, root down to the working folder, read once at start (one coding agent's docs, fetched 2026-11-24): https://learn.chatgpt.com/docs/agent-configuration/agents-md
- **Open**: `[added]` the title and the three chips are the implementer's words. The home-folder file is a feature of some coding agents, not of the agents.md format: the notes say "one coding agent".

## 3. A tool
- **Title**: A tool does what the model can't
- **Section**: What the agent sees
- **Beat**: under the hood
- **Headline**: A tool is a function the harness runs: it lets the model act, look up what it was not trained on, and compute exactly.
- **Visual**: mechanism: a tool as a box with an input and an output, no code; inside the function, what it adds (act, look up, compute); its description sits in the window, in the tool list, its result enters the window, and the model's reply to the user comes last (feedback round 2).
- **Sources**: https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview (the model picks a tool by its description; your code runs the call and sends back the result); https://platform.claude.com/docs/en/build-with-claude/context-windows (tool definitions and tool results count toward the window; read 2026-11-23)

## 4. The whole window, every turn
- **Title**: The model rereads the whole window every turn
- **Section**: What the agent sees
- **Beat**: under the hood
- **Headline**: The model keeps nothing between calls, so every turn it rereads the whole window: the user message, its own tool calls and reply, and every tool result.
- **Visual**: mechanism: three context windows side by side, turn 1, turn 2 and turn 3, each fuller than the last; on top of each, what the model writes at that turn (a tool call, a tool call, the reply); then a violet bracket beside what each window's model reads, and one line: every turn, the model reads the whole window again (feedback round 2).
- **Sources**: https://platform.claude.com/docs/en/build-with-claude/context-windows ("previous turns are preserved completely"; tool results count toward the window; read 2026-11-23)

## 5. Part 2 divider
- **Title**: Why more context makes answers worse
- **Section**: Why more context makes answers worse
- **Type**: Section divider

## 6. Quality drops as the window fills
- **Title**: Quality drops as the window fills
- **Section**: Why more context makes answers worse
- **Beat**: under the hood
- **Headline**: Given more to read, the same model does the same task worse.
- **Visual**: evidence: the published scores redrawn as one falling line, 97% at 4K to 8K tokens down to 37% at 512K to 1M, source cited.
- **Sources**: OpenAI, Introducing GPT-5.4, March 2026, MRCR v2 with 8 needles: https://openai.com/index/introducing-gpt-5-4 (scores 97.3, 91.4, 97.2, 90.5, 86.0, 79.3, 57.5, 36.6 from 4K-8K to 512K-1M tokens; details in `research/B-alternatives.md`). Notes only: LOCA-bench (ICML 2026), 72.0 at 8K down to 21.3 at 256K on agent tasks (`research/B.md`).
- **Open**: the task hides 8 identical requests in a long chat; the speaker says the look-alike point here ("easily misled by subtle differences", OpenAI); the reply slide of the example calls it back. Notes must say that the newest model scores 96 to 100 on this test and that the agent benchmark still shows the drop. `[verify]` the page date of the newest model's release page (GPT-6 Astra, https://openai.com/index/gpt-6-astra/; `research/B-alternatives.md` could not confirm it); the notes give no date.

## 7. Part 3 divider
- **Title**: Context engineering
- **Section**: Context engineering
- **Type**: Section divider

## 8. The right context at the right time
- **Title**: Context engineering: keep only what is needed
- **Section**: Context engineering
- **Beat**: goal
- **Headline**: Context engineering keeps only what the step needs in the window.
- **Visual**: contrast, in general terms: a window filled with everything available beside one that holds only what this step needs, the rest free. No tool-specific labels (feedback round 2).
- **Sources**: Anthropic, Effective context engineering for AI agents, 2025-09-29 (definition, smallest set of high-signal tokens, attention budget): https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents. History: Dex Horthy, 12-factor-agents commit bc4fa56, 2025-03-31: https://github.com/humanlayer/12-factor-agents/commit/bc4fa56. Title phrase: Philipp Schmid, 2025: https://www.philschmid.de/context-engineering (`research/C.md`, C1).
- **Open**: history line in the notes only, none on the slide. [verify] the wording of the Lütke and Karpathy posts on X before quoting them (`research/C.md`).

## 9. Four methods
- **Title**: Four methods control what is in the window
- **Section**: Context engineering
- **Beat**: under the hood
- **Headline**: Four methods decide what enters the window, what leaves it, and when.
- **Visual**: mechanism, in general terms: the shared four methods diagram (`DgFourMoves`, its slide form) fills the slide: one context window, a mark on a fixed side for each method, and the window changes with each method. State 01: the window a few turns into a task (instructions, tool list, user message, the turns so far). One method per click, each with its name and its one line, no third line. 1 load it just in time: one slab comes in from all the data. 2 write it outside: a copy goes to the notes and the loaded slab stays in the window, grey, so the load and write arrows end on it (review, 27 November 2026). 3 shrink what is there: the turns press into one slab, the notes read back. 4 isolate it: a side task reads all the data in its own window, one slab comes back. The lit method violet, the earlier ones navy, their marks grey. Feedback round 2 (24 November 2026): general labels; the example comes after Part 3.
- **Sources**: "just in time" approach: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents (quote checked 2026-11-23). Structured note-taking and tool result clearing: the same guide (quotes checked 2026-11-23). Isolate: the same guide's sub-agent architectures ("each subagent might explore extensively ... but returns only a condensed, distilled summary of its work"; quote checked 2026-11-24).

## 10. Do in code what needs no model
- **Title**: For every method: do in code what needs no model
- **Section**: Context engineering
- **Beat**: under the hood
- **Headline**: In every method, a step with one right answer runs in code, not in the model.
- **Visual**: contrast: one step done by the model, in tokens, and by code, where only the output costs tokens. The lane names stand above the two windows; each note is one bold line, no grey line under it (simplification, 29 November 2026).
- **Sources**: Anthropic, Equipping agents for the real world with Agent Skills, 2025-10-16: https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills. Skill authoring best practices ("Only the script's output consumes tokens"): https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices (`research/C.md`, C2).

## 11. Measure the change
- **Title**: For every method: evaluate performance after changes
- **Section**: Context engineering
- **Beat**: solved
- **Headline**: One fixed task is not proof: run the same set of your own tasks before and after each change to the context, and compare.
- **Visual**: example, one picture (redesign, 30 November 2026): a stack of five of your own tasks runs twice through the agent, before the change and after it (the agent after the change violet); each run gives a row of five marks, a tick or a coral cross (one task that was right breaks), and a bar beside each row counts the right answers. The marks are an illustration, not a measurement. Under the drawing, the rule: keep the change only if the set gets better. The pointer to the agent evaluation course is in the notes (simplification, 29 November 2026).
- **Sources**: Anthropic, Demystifying evals for AI agents, 9 January 2026 ("20-50 simple tasks drawn from real failures is a great start", notes only): https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents (`preflight.md` Sources, 7). 
- **Open**: `[speaker: name of the agent evaluation course]` in the notes. `[verify]` the ticks and crosses are an illustration: replace them with a real run of the exercise if one exists. `[added]` the task that was right and breaks (task 3).

## 12. Each later chapter repairs one part
- **Title**: Each chapter fixes one part of this window
- **Section**: Context engineering
- **Beat**: map
- **Headline**: Each later chapter repairs one part of the support agent's window with the methods of Part 3: RAG brings in passages, MCP keeps the tool list and the tool results small (one order, not the history), Skills bring in the procedure, and Subagents read many records in their own window and bring back findings.
- **Visual**: the map of the course, last slide of Part 3 (moved before What to remember and the example, 30 November 2026); the window has the geometry of the problem slide (16), no reply mark, in agreement with the deck's final recap (`frame/pages/04-*`, `FrameRecap`): the window holds instructions, tool list, ticket, the call and the order history, and on top three dashed empty slots for what the later chapters bring in, with the recap's slab names: passages, procedure, findings. The support agent beside it. One tag per click, in the order of the course, joined to its parts: 1 RAG, the passages slot, load it just in time; 2 MCP, the tool list and the order history, load it just in time; 3 Skills, the procedure slot, load it just in time; 4 Subagents, the findings slot (work that reads many records, not this lookup), isolate it. Each tag: the chapter name and its methods by name in the accent colour (violet); no grey lines since the simplification of 29 November 2026 (in the notes); no small four methods diagram (too small to read). The current tag's bar and its parts violet. Component `IntroChapterRepairs`. Added 27 November 2026, action point "Introduction" (decided form then: one new slide after the problem slide); reviewed the same day; moved to the end of Part 3, 30 November 2026.
- **Sources**: what each chapter repairs: `parts/06-rag.md` and `rag/outline.md` (the policies and past cases, one search tool), `parts/05-mcp.md` (tool bloat; load definitions when the task needs them; design tools around tasks; few tools, small tool results), `parts/02-skills.md` and `skills/outline.md` (procedures outside the window, loaded when a ticket matches), `parts/03-subagents.md` (raw records read in each subagent's own window, findings come back). Method names per technology: the final recap, `frame/pages/04-each-technology-controls-one-part-of-the-window.md`.
- **Open**: shrink what is there has no chapter of its own; the notes say so, as the recap's notes do. Since the slide now comes before the example, its drawing names example terms the room has not met yet: the support agent, ticket, `read_orders(customer)`, order history. Proposed, to confirm: the general labels of Part 3 (agent, user message, tool call, tool result) or a caption "the agent of this course, in a minute"; the title "this window" still holds (the window on the slide).

## 13. What to remember about context engineering
- **Title**: What to remember about context engineering
- **Section**: What to remember
- **Beat**: remember
- **Headline**: Keep only what the step needs in the window.
- **Visual**: anchor: four takeaways, each with a small drawing from the chapter; the third draws the small four methods diagram with all four methods lit (no repair in this chapter; feedback round 2, follow-up).
- **Notes**: the testing approach is not repeated here: the chapter states it once, on "For every method: evaluate performance after changes" (27 November 2026, General action point on testing). The fourth takeaway stays "do in code what needs no model".

## 14. Example divider
- **Title**: Context engineering on an example agent
- **Section**: An example
- **Type**: Section divider

## 15. The support agent
- **Title**: The support agent answers the store's tickets
- **Section**: An example
- **Beat**: example
- **Headline**: The course's agent is a store's support agent: it reads a ticket, finds the order with its one tool, and writes the reply.
- **Visual**: example: the store with its support agent; a customer's ticket comes in, its words on the card ("I want a refund for the broken headphones I bought last month."); what the agent does for it (read the ticket, find the order, write the reply); its one tool, the orders tool, which reads a customer's orders.
- **Sources**: `slides/RUNNING-EXAMPLE.md` (the store, the agent, ticket, reply, order history). The tool `read_orders(customer_id)` from the exercise fixtures (writer notes, 23 November 2026); the slides draw it as `read_orders(customer)`, with no ids (feedback round 1, 24 November 2026).

## 16. Every order goes in, the reply comes last
- **Title**: With every order in the window, the agent picks the wrong one
- **Section**: An example
- **Beat**: what can go wrong
- **Headline**: For a ticket about last month's order, the orders tool returns the whole history, and the reply, added last in the full window, closes the request with a fact from a 2022 look-alike.
- **Visual**: example, one drawing, two clicks: the ticket's words alone ("I want a refund for the broken headphones I bought last month.") and the support agent beside its window; 1 the call and the whole order history drop in (about 90 orders); 2 the reply added last at the top of the full window, "These headphones were already refunded in December 2022." (the date coral), the entry it came from (coral, "a 2022 order: refunded"), and last month's order outlined in grey. Feedback round 2 (24 November 2026): merges "The tool returns every order" and "The reply comes last"; the refund story makes the error obvious at first sight.
- **Sources**: ticket and values from the exercise fixtures (`exercises/data/orders.json`, `charges.json`, `tickets.json`); https://www.anthropic.com/engineering/writing-tools-for-agents; https://github.com/supabase/mcp/issues/124
- **Open**: `[verify]` the refunded 2022 order is not in the fixtures: order 1794 (December 2022, the same over-ear wireless headphones, with two other items) has status "delivered" and one succeeded charge (`ch_1794_1`), no refund. The slide needs it as returned and refunded: ask Mario to change the fixture (status "returned" and a refund charge), or change the slide. `[verify]` the fixture ticket (`broken-headphones`) says "My headphones from order 4417 arrived broken. I'd like my money back." The slide's words have no order id, as the numbers rule asks; align them with Mario. `[verify]` "about 15,000 tokens" for 91 orders (notes only) is an estimate. Values: order 4417 (12 February 2026, "last month's order"), the look-alikes 1378, 1428 and 1794 ("the 2022 order"); today is 18 March 2026 (`exercises/agent/instructions.md`).
