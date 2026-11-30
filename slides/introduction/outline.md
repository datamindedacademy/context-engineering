# Context engineering: Introduction

Outline of the Introduction chapter only. The other chapters have their own owners. One `## N.` card per slide; the page for card N is `pages/NN-slug.md` with `outline: N`, and its speaker notes are `notes/NN-slug.md`, the only copy of what the speaker says. The chapter divider (the title slide and the owner's notes) is `parts/01-introduction.md`, which imports `introduction/slides.md`. The part dividers (Parts 2 and 3) and the example divider are cards with `**Type**: Section divider` and pages in `pages/`, so the deck shows them in order; they have no Beat and no Headline. The story and its decision log are in `story.md`; what changes on a slide, and why, goes to `history.md`. The extras (slides outside the flow) are in `extras/`, with their own `extras/outline.md`; a separate extras file at the end of the deck imports them (since 27 November 2026).

## The story

**Question.** What does the model read at each step, and how do you keep only what that step needs?

**Big idea.** The right context at the right time: keep only what the step needs in the window.

**Promise.** After the Introduction, you can look at an agent's window at one step, say what that step needs, and keep the rest out: in code, in a smaller tool result, or in notes outside the window.

From: they give the agent a tool that returns all the data and trust the big window. To: they ask of each piece in the window "does this step need it?".

The Introduction is introductory. It does not follow the pattern of the technology chapters. Three parts; Parts 2 and 3 have a divider in the form of Mario's chapters ("Introduction · Part N of 3"); Part 1 has none (the chapter divider leads straight into the first slide); its slides carry the label "Part 1 of 3 · What the agent sees".

Order since the rehearsal of 30 November 2026 (presenter decisions, the same day): the room sees a concrete problem before the methods. Part 1 gives what the agent sees, in general terms. Part 2 opens with the example, with no divider of its own: the support agent, then its first ticket, where the full window gives a wrong reply; then the published test shows that the effect is general. Part 3 gives the definition, the four methods, the two practices, the map of the course on the support agent's window (which the room now knows), and ends on "What to remember". The next slide in the deck is the "Workshop setup" divider. This replaces the order of feedback round 2 (concepts first, example last), which made the methods arrive with no problem before them and made the map show an agent the room had not met. The extras are not in the chapter: good slides outside the flow, in `extras/` and shown at the end of the deck.

The four methods take two slides (presenter decision after the first build, 30 November 2026). The first gives the principles: four columns, one per click, each with the method's name, one small drawing and one line; it cites the source of the names. The second gives one example per method from tools the room uses (a coding agent opens one file; an agent keeps its plan in a to-do file; compaction: a long chat becomes a summary; a second agent searches and returns one summary), in generic labels, no product names. No slide per method. One slide follows with the two practices as two cards, "For every method: two things to keep in mind": do in code what needs no model, and evaluate after each change; their two full slides were removed (30 November 2026). The testing approach is stated once in the chapter. "Back to the ticket" (the repair with three methods) and its two close-ups are extras (`extras/`).

## Section shape

| Section | Part | Question | GOAL | TRADE-OFF | Slides | Minutes |
| --- | --- | --- | --- | --- | --- | --- |
| What the agent sees | 1 of 3: What the agent sees | What does the model have to work with at each step? | Know what is in the window at each step. | Tools let the model act, look up and compute, and everything stays in the window for every later step. `[added]` | 1 to 4 | 7 |
| Why more context makes answers worse | 2 of 3: Why more context makes answers worse | It all fits, so why not give the model everything? | See the problem on one ticket, then as a general effect. | Each piece you add may help one step, and it is one more thing to mix up at every later step. | 5 to 8 | 7 |
| Context engineering | 3 of 3: Context engineering | What belongs in the window, and how do you keep the rest out? Which later chapter repairs which part? What do you take away? | The right context at the right time. | Too little and the model guesses; too much and it gets lost. `[added]` What you keep out must be easy to bring back. | 9 to 15 | 13 |

Dividers: 5 (Part 2), 9 (Part 3). Part 1 has no divider; the example has none since 30 November 2026 (it opens Part 2); "What to remember" has none, as in Mario's chapters.

## Voice

Spoken, plain, short sentences, second person. A term is defined in the sentence that first uses it. Numbers are said the way a speaker says them; exact values go in the notes with their source.

The room is data engineers. They know agent, harness and tool from the precursor course. The model is described as what it is, the component they build with, never as a colleague or a new hire.

One word, one meaning. The terms come from `slides/RUNNING-EXAMPLE.md`, word for word: model, harness, agent, tool, tool result, context window, context, budget, instructions, ticket, reply, resolution, order history, case notes. "Budget" is the context window only, never money. Say "instructions". The instructions are made of the system prompt and files such as AGENTS.md (user, feedback round 2); the Instructions slide names both, everywhere else "instructions".

The method names: Select, Write, Compress, Isolate (presenter decision, 30 November 2026). They are the names of Lance Martin's article "Context Engineering for Agents" (June 2025), so the room can search for them. "Select" is a tool or search that brings in only what the step needs. "Compress" cuts what is already in the window. The Introduction, its extras and the deck's final recap use them. `[open]` The RAG, MCP and Skills chapters still use the earlier names (load it just in time, write it outside, shrink what is there, isolate it): rename them with their owners.

Step and turn (presenter decision, 30 November 2026): a step is one call to the model; a turn is the whole way from the user message to the agent's reply, and can hold many steps. The window is reread at every step. Never "turn" for one model call.

Notes follow the form of Mario's chapters: the minutes first ("~2 min."), `[click]` where the speaker clicks, the point of the slide, and a last line "Bridge:" to the next slide. Notes never say slide numbers. One everyday comparison per idea, spoken in the notes and carried to the slides that build on it.

## The running example

The store's customer support agent, as `slides/RUNNING-EXAMPLE.md` describes it. It is hypothetical.

- The example opens Part 2 (since the rehearsal, 30 November 2026). Part 1, the definition, the four methods and the two practices use general labels (user message, tool, tool call, tool result, data, notes, task). The example terms (store, ticket, order, order history, orders tool, case notes) appear on the two example slides, on the map of the course, and in the extras.
- The example block, slides 6 and 7: the support agent on its own short slide (the store, the agent, its one tool that reads the customer's orders: the orders tool); then one problem slide: its first ticket, the whole order history in the window, and the reply added last. The map of the course (slide 14, before What to remember) shows an agent's window with the later chapter that repairs each part (RAG the passages, MCP the tool list and the order history, Skills the procedure, Subagents the findings), with its methods, as in the deck's final recap.
- The ticket and its values come from the exercise fixtures (writer notes, 23 November 2026). No other number about the ticket or the order history is invented on a slide. The ticket on the slides: "I want a refund for the broken headphones I bought last month." (feedback round 2). The slides show the quote alone, with no label under it and no customer name; the fixture's name stays in the notes' exact values only.
- The problem: for a ticket about one order, the orders tool returns the whole order history. All of it stays in the window, and the reply, added last, closes the request with a fact from a look-alike entry: "These headphones were already refunded in December 2022." `[verify]` the fixtures show no refunded 2022 order (see card 7).
- No repair in the Introduction (feedback round 2, follow-up): the later chapters bring the solutions. The repair (the orders tool returns one order, the case notes, the old turns cleared) is an extra, "Back to the ticket" (`extras/`).
- At the end of the chapter the agent still has the problem, and it does not know this store's rules. The Bridge on What to remember hands over to the workshop setup, then RAG.
- `[verify]` `RUNNING-EXAMPLE.md` and the other chapters may expect the agent to leave the Introduction with the one-order tool and the case notes; that repair is now only an extra.

## Names

- No product, vendor or organisation names on slides. Generic labels: model provider, chat client, coding agent, database.
- Allowed on slides as terms: model, tool, harness, context window, context, budget, instructions, tool list, tool call, tool result, user message, reply, and the four method names; from the example slides (6 and 7) on, also ticket, order history, orders tool and case notes.
- `AGENTS.md` (the name of the file convention) and "system prompt" are allowed on the Instructions slide.
- MCP, RAG, Skills and Subagents appear on one slide only, slide 14, which names the chapter that repairs each part of the support agent's window (decided form of the action point "Introduction", 27 November 2026). No other links between chapters on the slides. The notes may say that later chapters go deeper into each method, at goal level only.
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
- **Headline**: The instructions are made of the system prompt (role, rules, tone and format) and files such as AGENTS.md, and the model reads them at every step.
- **Visual**: mechanism, a light reminder: one instructions block at the floor of the window, with two rows inside: system prompt and AGENTS.md. Three chips (role, rules, tone and format) point at the system prompt row; the AGENTS.md files as one folder tree (the home folder, the repo in it, a subfolder in that, each with its AGENTS.md; what each covers is in the notes), a bracket over the three files and one arrow into the AGENTS.md row: they join into one text (redesign, 30 November 2026); the whole block is "read at every step". No third row (feedback round 2: AGENTS.md belongs inside the instructions).
- **Sources**: agents.md ("a README for agents"; nested files per package; "The closest AGENTS.md to the edited file wins"; "used by over 60k open-source projects"; fetched 2026-11-24): https://agents.md/. Home-folder level and the joined chain, root down to the working folder, read once at start (one coding agent's docs, fetched 2026-11-24): https://learn.chatgpt.com/docs/agent-configuration/agents-md
- **Open**: `[added]` the title and the three chips are the implementer's words. The home-folder file is a feature of some coding agents, not of the agents.md format: the notes say "one coding agent".

## 3. A tool
- **Title**: A tool does what the model can't
- **Section**: What the agent sees
- **Beat**: under the hood
- **Headline**: A tool is a function the harness runs: it lets the model act, look up what it was not trained on, and compute exactly.
- **Visual**: mechanism: a tool as a box with an input and an output, no code; inside the function, what it adds (act, look up, compute); its description sits in the window, in the tool list, its result enters the window, and the model's reply to the user comes last (feedback round 2).
- **Sources**: https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview (the model picks a tool by its description; your code runs the call and sends back the result); https://platform.claude.com/docs/en/build-with-claude/context-windows (tool definitions and tool results count toward the window; read 2026-11-23)

## 4. The whole window, every step
- **Title**: The model rereads the whole window every step
- **Section**: What the agent sees
- **Beat**: under the hood
- **Headline**: The model keeps nothing between calls, so at every step it rereads the whole window: the user message, its own tool calls and reply, and every tool result.
- **Visual**: mechanism: three context windows side by side, step 1, step 2 and step 3 of one turn, each fuller than the last; on top of each, what the model writes at that step (a tool call, a tool call, the reply); then a violet bracket beside what each window's model reads, and one line: at every step, the model reads the whole window again (feedback round 2).
- **Sources**: https://platform.claude.com/docs/en/build-with-claude/context-windows ("previous turns are preserved completely"; tool results count toward the window; read 2026-11-23)

## 5. Part 2 divider
- **Title**: Why more context makes answers worse
- **Section**: Why more context makes answers worse
- **Type**: Section divider

## 6. The support agent
- **Title**: The support agent answers the store's tickets
- **Section**: Why more context makes answers worse
- **Beat**: example
- **Headline**: The course's agent is a store's support agent: it reads a ticket, finds the order with its one tool, and writes the reply.
- **Visual**: example: the store with its support agent; a customer's ticket comes in, its words on the card ("I want a refund for the broken headphones I bought last month."); what the agent does for it (read the ticket, find the order, write the reply); its one tool, the orders tool, which reads a customer's orders.
- **Sources**: `slides/RUNNING-EXAMPLE.md` (the store, the agent, ticket, reply, order history). The tool `read_orders(customer_id)` from the exercise fixtures (writer notes, 23 November 2026); the slides draw it as `read_orders(customer)`, with no ids (feedback round 1, 24 November 2026).

## 7. Every order goes in, the reply comes last
- **Title**: With every order in the window, the agent picks the wrong one
- **Section**: Why more context makes answers worse
- **Beat**: what can go wrong
- **Headline**: For a ticket about last month's order, the orders tool returns the whole history, and the reply, added last in the full window, closes the request with a fact from a 2022 look-alike.
- **Visual**: example, one drawing, two clicks: the ticket's words alone ("I want a refund for the broken headphones I bought last month.") and the support agent beside its window; 1 the call and the whole order history drop in (about 90 orders); 2 the reply added last at the top of the full window, "These headphones were already refunded in December 2022." (the date coral), the entry it came from (coral, "a 2022 order: refunded"), and last month's order outlined in grey. Feedback round 2 (24 November 2026): merges "The tool returns every order" and "The reply comes last"; the refund story makes the error obvious at first sight.
- **Sources**: ticket and values from the exercise fixtures (`exercises/data/orders.json`, `charges.json`, `tickets.json`); https://www.anthropic.com/engineering/writing-tools-for-agents; https://github.com/supabase/mcp/issues/124
- **Open**: `[verify]` the refunded 2022 order is not in the fixtures: order 1794 (December 2022, the same over-ear wireless headphones, with two other items) has status "delivered" and one succeeded charge (`ch_1794_1`), no refund. The slide needs it as returned and refunded: ask Mario to change the fixture (status "returned" and a refund charge), or change the slide. `[verify]` the fixture ticket (`broken-headphones`) says "My headphones from order 4417 arrived broken. I'd like my money back." The slide's words have no order id, as the numbers rule asks; align them with Mario. `[verify]` "about 15,000 tokens" for 91 orders (notes only) is an estimate. Values: order 4417 (12 February 2026, "last month's order"), the look-alikes 1378, 1428 and 1794 ("the 2022 order"); today is 18 March 2026 (`exercises/agent/instructions.md`).
## 8. Quality drops as the window fills
- **Title**: Quality drops as the window fills
- **Section**: Why more context makes answers worse
- **Beat**: under the hood
- **Headline**: Given more to read, the same model does the same task worse.
- **Visual**: evidence: the published scores redrawn as one falling line, 97% at 4K to 8K tokens down to 37% at 512K to 1M, source cited.
- **Sources**: OpenAI, Introducing GPT-5.4, March 2026, MRCR v2 with 8 needles: https://openai.com/index/introducing-gpt-5-4 (scores 97.3, 91.4, 97.2, 90.5, 86.0, 79.3, 57.5, 36.6 from 4K-8K to 512K-1M tokens; details in `research/B-alternatives.md`). Notes only: LOCA-bench (ICML 2026), 72.0 at 8K down to 21.3 at 256K on agent tasks (`research/B.md`).
- **Open**: the task hides 8 identical requests in a long chat; the speaker says the look-alike point here ("easily misled by subtle differences", OpenAI); the reply slide before it shows a look-alike on the support agent's ticket, and the notes call it back. The notes add that a larger window is not the fix. Notes must say that the newest model scores 96 to 100 on this test and that the agent benchmark still shows the drop. `[verify]` the page date of the newest model's release page (GPT-6 Astra, https://openai.com/index/gpt-6-astra/; `research/B-alternatives.md` could not confirm it); the notes give no date.

## 9. Part 3 divider
- **Title**: Context engineering
- **Section**: Context engineering
- **Type**: Section divider

## 10. The right context at the right time
- **Title**: Context engineering: keep only what is needed
- **Section**: Context engineering
- **Beat**: goal
- **Headline**: Context engineering keeps only what the step needs in the window.
- **Visual**: contrast, in general terms: a window filled with everything available beside one that holds only what this step needs, the rest free. No tool-specific labels (feedback round 2).
- **Sources**: Anthropic, Effective context engineering for AI agents, 2025-09-29 (definition, smallest set of high-signal tokens, attention budget): https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents. History: Dex Horthy, 12-factor-agents commit bc4fa56, 2025-03-31: https://github.com/humanlayer/12-factor-agents/commit/bc4fa56. Title phrase: Philipp Schmid, 2025: https://www.philschmid.de/context-engineering (`research/C.md`, C1).
- **Open**: history line in the notes only, none on the slide. [verify] the wording of the Lütke and Karpathy posts on X before quoting them (`research/C.md`).

## 11. Four methods
- **Title**: Four methods control what is in the window
- **Section**: Context engineering
- **Beat**: under the hood
- **Headline**: Four methods decide what enters the window, what leaves it, and when: Select, Write, Compress, Isolate.
- **Visual**: the principles only (redesign after the rehearsal, 30 November 2026: the one large drawing with all four methods was too bulky). Four columns, one per click, component `IntroFourMethods`: the method's name, one small drawing of the same context window that shows only that method (a row of data comes in; a slab goes out to the notes; old slabs pressed into one; a second window sends one slab in), and its one line. The citation line names the source of the four names. The large drawing (`IntroFourMoves`, `DgFourMoves`) is no longer in the flow; the extras and What to remember use the small form of `DgFourMoves`.
- **Sources**: the four names: Lance Martin, Context Engineering for Agents, 23 June 2025: https://rlancemartin.github.io/2025/06/23/context_engineering/ (his order is Write, Select, Compress, Isolate). "just in time" approach, structured note-taking, tool result clearing, sub-agent architectures: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents (quotes checked 2026-11-23 and 2026-11-24).

## 12. The methods in your daily tools
- **Title**: You already use these methods in your daily tools
- **Section**: Context engineering
- **Beat**: example
- **Headline**: Each method is already at work in tools the room uses: a coding agent opens one file, an agent keeps a to-do file, a long chat is compacted, a second agent searches and returns a summary.
- **Visual**: a table, one row per click, component `IntroMethodExamples`: the method, where you see it, what happens. Generic labels, no product names. Added after the rehearsal (30 November 2026): the presenter asked for known examples such as context compaction, on a slide of their own.
- **Open**: `[added]` the four examples are the writer's choice; `[verify]` each against a product the presenters want to name aloud.

## 13. Two things to keep in mind
- **Title**: For every method: two things to keep in mind
- **Section**: Context engineering
- **Beat**: under the hood
- **Headline**: For every method: do in code what needs no model, and evaluate after each change.
- **Visual**: two cards, component `IntroTwoPractices`: 1 code outside the window, only its output inside; 2 (one click) the same five tasks before and after a change, a tick or a coral cross each, and a bar per run (an illustration, not a measurement). Merges the two full slides, which were removed from the deck (30 November 2026).
- **Sources**: Anthropic, Equipping agents for the real world with Agent Skills, 2025-10-16: https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills. Anthropic, Demystifying evals for AI agents, 9 January 2026: https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents
- **Open**: `[speaker: name of the agent evaluation course]` in the notes.

## 14. Each later chapter repairs one part
- **Title**: Each chapter fixes one part of this window
- **Section**: Context engineering
- **Beat**: map
- **Headline**: Each later chapter repairs one part of the support agent's window with the methods of Part 3: RAG brings in passages, MCP keeps the tool list and the tool results small (one order, not the history), Skills bring in the procedure, and Subagents read many records in their own window and bring back findings.
- **Visual**: the map of the course, before What to remember; the window has the geometry of the problem slide (7), which the room saw in Part 2, no reply mark, in agreement with the deck's final recap (`frame/pages/04-*`, `FrameRecap`): the window holds instructions, tool list, ticket, the call and the order history, and on top three dashed empty slots for what the later chapters bring in, with the recap's slab names: passages, procedure, findings. The support agent beside it. One tag per click, in the order of the course, joined to its parts: 1 RAG, the passages slot, select; 2 MCP, the tool list and the order history, select; 3 Skills, the procedure slot, select; 4 Subagents, the findings slot (work that reads many records, not this lookup), isolate. Each tag: the chapter name and its methods by name in the accent colour (violet); no grey lines since the simplification of 29 November 2026 (in the notes); no small four methods diagram (too small to read). The current tag's bar and its parts violet. Component `IntroChapterRepairs`. Added 27 November 2026, action point "Introduction" (decided form then: one new slide after the problem slide); reviewed the same day; moved to the end of Part 3, 30 November 2026.
- **Sources**: what each chapter repairs: `parts/06-rag.md` and `rag/outline.md` (the policies and past cases, one search tool), `parts/05-mcp.md` (tool bloat; load definitions when the task needs them; design tools around tasks; few tools, small tool results), `parts/02-skills.md` and `skills/outline.md` (procedures outside the window, loaded when a ticket matches), `parts/03-subagents.md` (raw records read in each subagent's own window, findings come back). Method names per technology: the final recap, `frame/pages/04-each-technology-controls-one-part-of-the-window.md`.
- **Open**: compress has no chapter of its own; the notes say so, as the recap's notes do.

## 15. What to remember about context engineering
- **Title**: What to remember about context engineering
- **Section**: Context engineering
- **Beat**: remember
- **Headline**: Keep only what the step needs in the window.
- **Visual**: anchor: four takeaways, each with a small drawing from the chapter; the third draws the small four methods diagram with all four methods lit (no repair in this chapter; feedback round 2, follow-up).
- **Notes**: the testing approach is not repeated here: the chapter states it once, on "For every method: evaluate performance after changes" (27 November 2026, General action point on testing). The fourth takeaway stays "do in code what needs no model".

