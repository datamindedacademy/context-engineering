# Context engineering: Introduction

Outline of the Introduction chapter only. The other chapters have their own owners. One `## N.` card per slide; the page for card N is `pages/NN-slug.md` with `outline: N`, and its speaker notes are `notes/NN-slug.md`, the only copy of what the speaker says. The chapter divider (the title slide and the owner's notes) is `parts/01-introduction.md`, which imports `introduction/slides.md`. The part dividers (Parts 2 and 3) and the example divider are cards with `**Type**: Section divider` and pages in `pages/`, so the deck shows them in order; they have no Beat and no Headline. The story and its decision log are in `story.md`; what changes on a slide, and why, goes to `history.md`. The extras (slides outside the flow) are in `extras/`, with their own `extras/outline.md`; a separate extras file at the end of the deck imports them (since 27 November 2026).

## The story

**Question.** What does the model read at each step, and how do you keep only what that step needs?

**Big idea.** The right context at the right time: keep only what the step needs in the window.

**Promise.** After the Introduction, you can look at an agent's window at one step, say what that step needs, and keep the rest out: in code, in a smaller tool result, or in notes outside the window.

From: they give the agent a tool that returns all the data and trust the big window. To: they ask of each piece in the window "does this step need it?".

The Introduction is introductory. It does not follow the pattern of the technology chapters. Three parts; Parts 2 and 3 have a divider in the form of Mario's chapters ("Introduction · Part N of 3"); Part 1 has none (the chapter divider leads straight into the first slide); its slides carry the label "Part 1 of 3 · What the agent sees".

Order since the feedback of 30 November 2026 (presenter, later the same day; it replaces the order of the next paragraph for Parts 1 and 2): Part 1 is a recap of agents and harnesses in five slides: an agent as an LLM in a loop with a task (the well-known picture), the model alone and its limits, the harness with the context window and the tools, one tool, the loop. Part 2, "Why is context so important?", starts with the window itself (limited, treat it like gold), then the benchmark (quality drops as the window fills), then the example (the support agent and its first ticket). Part 3 is unchanged.

Order since the rehearsal of 30 November 2026 (presenter decisions, the same day): the room sees a concrete problem before the methods. Part 1 gives what the agent sees, in general terms. Part 2 opens with the example, with no divider of its own: the support agent, then its first ticket, where the full window gives a wrong reply; then the published test shows that the effect is general. Part 3 gives the definition, the four methods, the two practices, the map of the course on the support agent's window (which the room now knows), and ends on "What to remember". The next slide in the deck is the "Workshop setup" divider. This replaces the order of feedback round 2 (concepts first, example last), which made the methods arrive with no problem before them and made the map show an agent the room had not met. The extras are not in the chapter: good slides outside the flow, in `extras/` and shown at the end of the deck.

The four methods take two slides (presenter decision after the first build, 30 November 2026). The first gives the principles: four columns, one per click, each with the method's name, one small drawing and one line; it cites the source of the names. The second gives one example per method from tools the room uses (a coding agent opens one file; an agent keeps its plan in a to-do file; compaction: a long chat becomes a summary; a second agent searches and returns one summary), in generic labels, no product names. No slide per method. One slide follows with the two practices as two cards, "For every method: two things to keep in mind": do in code what needs no model, and evaluate after each change; their two full slides were removed (30 November 2026). The testing approach is stated once in the chapter. "Back to the ticket" (the repair with three methods) and its two close-ups are extras (`extras/`).

## Section shape

| Section | Part | Question | GOAL | TRADE-OFF | Slides | Minutes |
| --- | --- | --- | --- | --- | --- | --- |
| What the agent sees | 1 of 3: What the agent sees (a recap of agents and harnesses) | What is an agent made of, and what does the model read at each step? | Know the model's limits, the harness, a tool, and the loop. | Tools let the model act, look up and compute, and everything stays in the window for every later step. | 1 to 5 | 8 |
| Why is context so important? | 2 of 3: Why is context so important? | Why look after the window? | See that the window is limited, that a fuller window gives worse answers, and what that does to one ticket. | Each piece you add may help one step, and it takes room and attention at every later step. | 6 to 10 | 8 |
| Context engineering | 3 of 3: Context engineering | What belongs in the window, and how do you keep the rest out? Which later chapter repairs which part? What do you take away? | The right context at the right time. | Too little and the model guesses; too much and it gets lost. What you keep out must be easy to bring back. | 11 to 17 | 13 |

Dividers: 6 (Part 2), 11 (Part 3). Part 1 has no divider; the example has none since 30 November 2026 (it opens Part 2); "What to remember" has none, as in Mario's chapters.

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

## 1. An agent is an LLM in a loop
- **Title**: An agent is an LLM in a loop with a task
- **Section**: What the agent sees
- **Beat**: under the hood
- **Headline**: An agent is an LLM in a loop: it acts on an environment, reads the feedback, and repeats until the task is done.
- **Visual**: evidence: the original picture of the agent loop from a model provider's guide (Human, LLM Call, Action, Environment, Feedback, Stop), cropped, in the evidence card (SkillScreenshot); source cited. No clicks.
- **Sources**: Anthropic, Building effective agents, Dec 2024: https://www.anthropic.com/engineering/building-effective-agents (`public/images/intro/agent-loop.webp`, see `public/images/SOURCES.json`).
- **Open**: `[added]` (presenter, 30 November 2026: the first slide says what an agent is, with the well-known picture of the LLM acting on an environment; then the LLM and its limits, then the harness). `[verify]` the quote in the notes.

## 2. The limits of a model
- **Title**: A model only writes text
- **Section**: What the agent sees
- **Beat**: under the hood
- **Headline**: A model can't act, knows only its training, and predicts, so an exact answer can be wrong.
- **Visual**: mechanism: the model alone, with no harness: text goes in, the model, text comes out; three limits, one per click, each on its object (the text it writes, the training slab, the likely next words). No context window and no tokens on this slide since 30 November 2026 (presenter: the first slides are a recap of agents and harnesses; the window comes with the harness on the next slide).
- **Sources**: https://platform.claude.com/docs/en/build-with-claude/context-windows (context window vs training data; read 2026-11-23). Predicting, and exact steps in code: Anthropic, Equipping agents for the real world with Agent Skills, 2025-10-16 ("sorting a list via token generation is far more expensive than simply running a sorting algorithm"; "the deterministic reliability that only code can provide"): https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills

## 3. The harness
- **Title**: The harness adds a context window and tools
- **Section**: What the agent sees
- **Beat**: under the hood
- **Headline**: The harness is the program around the model: it fills the context window and runs the tools, and a model in a harness is an agent.
- **Visual**: mechanism: one dashed frame, the harness, with the model in the middle; click 1 the context window on the left (instructions, user message), what the model reads; click 2 the tools on the right (look up, act, compute), what the harness runs; click 3 one line: a model in a harness is an agent.
- **Sources**: https://platform.claude.com/docs/en/build-with-claude/context-windows (the definition of the context window, in the notes).
- **Open**: `[added]` (presenter, 30 November 2026: the first three slides are a recap of agents and harnesses; the second introduces the harness, with the context window and the tools as things inside it). The notes define the instructions here; the slide "Instructions tell the model its job" is gone.

## 4. A tool
- **Title**: A tool does what the model can't
- **Section**: What the agent sees
- **Beat**: under the hood
- **Headline**: A tool is a function the harness runs: it lets the model act, look up what it was not trained on, and compute exactly.
- **Visual**: mechanism: a tool as a box with an input and an output, no code; inside the function, what it adds (act, look up, compute); its description sits in the window, in the tool list, its result enters the window, and the model's reply to the user comes last (feedback round 2).
- **Sources**: https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview (the model picks a tool by its description; your code runs the call and sends back the result); https://platform.claude.com/docs/en/build-with-claude/context-windows (tool definitions and tool results count toward the window; read 2026-11-23)

## 5. The whole window, every step
- **Title**: The model rereads the whole window every step
- **Section**: What the agent sees
- **Beat**: under the hood
- **Headline**: The model keeps nothing between calls, so at every step it rereads the whole window: the user message, its own tool calls and reply, and every tool result.
- **Visual**: mechanism: three context windows side by side, step 1, step 2 and step 3 of one turn, each fuller than the last; on top of each, what the model writes at that step (a tool call, a tool call, the reply); then a violet bracket beside what each window's model reads, and one line: at every step, the model reads the whole window again (feedback round 2).
- **Sources**: https://platform.claude.com/docs/en/build-with-claude/context-windows ("previous turns are preserved completely"; tool results count toward the window; read 2026-11-23)

## 6. Part 2 divider
- **Title**: Why is context so important?
- **Section**: Why is context so important?
- **Type**: Section divider

## 7. The window is limited
- **Title**: The context window is limited: treat it like gold
- **Section**: Why is context so important?
- **Beat**: goal
- **Headline**: The context window has a fixed size, everything the agent does goes into it, and the model reads all of it at every step.
- **Visual**: the window after a few steps, nearly full, with a bracket for its fixed size; on the right three facts, one per click (a fixed size; everything the agent does goes into it; the model reads all of it at every step); click 3 the comparison: treat it like gold.
- **Sources**: none on the slide. In the notes: the size of a token as a rule of thumb (OpenAI help page, to verify).
- **Open**: `[added]` (presenter and reviewer feedback, 30 November 2026: Part 2 starts with the window itself, limited and precious like gold; context engineering is the pull between giving the agent more and protecting the window). The notes define a token here, in one sentence.

## 8. Quality drops as the window fills
- **Title**: Quality drops as the window fills
- **Section**: Why is context so important?
- **Beat**: under the hood
- **Headline**: Given more to read, the same model does the same task worse.
- **Visual**: evidence: figure 1 of a peer-reviewed benchmark on agent tasks (LOCA-bench, ICML 2026), shown as the original picture in the evidence card (SkillScreenshot): the accuracy of seven models falls as the data behind the tools grows from 8K to 256K tokens. No clicks; source cited. Replaced the redrawn scores of one provider's release page on 30 November 2026 (reviewer feedback: an anecdotal metric; use a more rigorous source).
- **Sources**: LOCA-bench, ICML 2026: https://arxiv.org/abs/2602.07962 (figure 1; one model 72.0 at 8K down to 21.3 at 256K, `research/B.md`). Anthropic, Effective context engineering for AI agents, 2025 (the recall quote): https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents.
- **Open**: Since 30 November 2026 this slide comes before the example (presenter: first the window, then the general effect, then the example). The notes name attention as the cause of the drop (reviewer feedback, 30 November 2026: the cause is how attention is shared over the window, not the randomness of the model; the drop is there at temperature 0 and was measured before reasoning models). `[verify]` the authors of the paper for the source line; a primary source for the drop at temperature 0. The notes say that a larger window is not the fix and that the window is a limited resource.

## 9. The support agent
- **Title**: The support agent answers the store's tickets
- **Section**: Why is context so important?
- **Beat**: example
- **Headline**: The course's agent is a store's support agent: it reads a ticket, finds the order with its one tool, and writes the reply.
- **Visual**: example: the store with its support agent; a customer's ticket comes in, its words on the card ("I want a refund for the broken headphones I bought last month."); what the agent does for it (read the ticket, find the order, write the reply); its one tool, the orders tool, which reads a customer's orders.
- **Sources**: `slides/RUNNING-EXAMPLE.md` (the store, the agent, ticket, reply, order history). The tool `read_orders(customer_id)` from the exercise fixtures (writer notes, 23 November 2026); the slides draw it as `read_orders(customer)`, with no ids (feedback round 1, 24 November 2026).

## 10. Every order goes in, the reply comes last
- **Title**: With every order in the window, the agent picks the wrong one
- **Section**: Why is context so important?
- **Beat**: what can go wrong
- **Headline**: For a ticket about last month's order, the orders tool returns the whole history, and the reply, added last in the full window, closes the request with a fact from a 2022 look-alike.
- **Visual**: example, one drawing, two clicks: the ticket's words alone ("I want a refund for the broken headphones I bought last month.") and the support agent beside its window; 1 the call and the whole order history drop in (about 90 orders); 2 the reply added last at the top of the full window, "These headphones were already refunded in December 2022." (the date coral), the entry it came from (coral, "a 2022 order: refunded"), and last month's order outlined in grey. Feedback round 2 (24 November 2026): merges "The tool returns every order" and "The reply comes last"; the refund story makes the error obvious at first sight.
- **Sources**: ticket and values from the exercise fixtures (`exercises/data/orders.json`, `charges.json`, `tickets.json`); https://www.anthropic.com/engineering/writing-tools-for-agents; https://github.com/supabase/mcp/issues/124
- **Open**: `[verify]` the refunded 2022 order is not in the fixtures: order 1794 (December 2022, the same over-ear wireless headphones, with two other items) has status "delivered" and one succeeded charge (`ch_1794_1`), no refund. The slide needs it as returned and refunded: ask Mario to change the fixture (status "returned" and a refund charge), or change the slide. `[verify]` the fixture ticket (`broken-headphones`) says "My headphones from order 4417 arrived broken. I'd like my money back." The slide's words have no order id, as the numbers rule asks; align them with Mario. `[verify]` "about 15,000 tokens" for 91 orders (notes only) is an estimate. Values: order 4417 (12 February 2026, "last month's order"), the look-alikes 1378, 1428 and 1794 ("the 2022 order"); today is 18 March 2026 (`exercises/agent/instructions.md`).

## 11. Part 3 divider
- **Title**: Context engineering
- **Section**: Context engineering
- **Type**: Section divider

## 12. The right context at the right time
- **Title**: Context engineering: keep only what is needed
- **Section**: Context engineering
- **Beat**: goal
- **Headline**: Context engineering keeps only what the step needs in the window.
- **Visual**: contrast, in general terms: a window filled with everything available beside one that holds only what this step needs, the rest free. No tool-specific labels (feedback round 2).
- **Sources**: Anthropic, Effective context engineering for AI agents, 2025-09-29 (definition, smallest set of high-signal tokens, attention budget): https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents. History: Dex Horthy, 12-factor-agents commit bc4fa56, 2025-03-31: https://github.com/humanlayer/12-factor-agents/commit/bc4fa56. Title phrase: Philipp Schmid, 2025: https://www.philschmid.de/context-engineering (`research/C.md`, C1).
- **Open**: history line in the notes only, none on the slide. [verify] the wording of the Lütke and Karpathy posts on X before quoting them (`research/C.md`).

## 13. Four methods
- **Title**: Four methods control what is in the window
- **Section**: Context engineering
- **Beat**: under the hood
- **Headline**: Four methods decide what enters the window, what leaves it, and when: Select, Write, Compress, Isolate.
- **Visual**: the principles only (redesign after the rehearsal, 30 November 2026: the one large drawing with all four methods was too bulky). Four columns, one per click, component `IntroFourMethods`: the method's name, one small drawing of the same context window that shows only that method (a row of data comes in; a slab goes out to the notes; old slabs pressed into one; a second window sends one slab in), and its one line. The citation line names the source of the four names. The large drawing (`IntroFourMoves`, `DgFourMoves`) is no longer in the flow; the extras and What to remember use the small form of `DgFourMoves`.
- **Sources**: the four names: Lance Martin, Context Engineering for Agents, 23 June 2025: https://rlancemartin.github.io/2025/06/23/context_engineering/ (his order is Write, Select, Compress, Isolate). "just in time" approach, structured note-taking, tool result clearing, sub-agent architectures: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents (quotes checked 2026-11-23 and 2026-11-24).

## 14. The methods in your daily tools
- **Title**: You already use these methods in your daily tools
- **Section**: Context engineering
- **Beat**: example
- **Headline**: Each method is already at work in tools the room uses: a coding agent opens one file, an agent keeps a to-do file, a long chat is compacted, a second agent searches and returns a summary.
- **Visual**: a table, one row per click, component `IntroMethodExamples`: the method, where you see it, what happens. Generic labels, no product names. Added after the rehearsal (30 November 2026): the presenter asked for known examples such as context compaction, on a slide of their own.
- **Open**: `[added]` the four examples are the writer's choice; `[verify]` each against a product the presenters want to name aloud.

## 15. Two things to keep in mind
- **Title**: For every method: two things to keep in mind
- **Section**: Context engineering
- **Beat**: under the hood
- **Headline**: For every method: do in code what needs no model, and evaluate after each change.
- **Visual**: two cards, component `IntroTwoPractices`: 1 code outside the window, only its output inside; 2 (one click) the same five tasks before and after a change, a tick or a coral cross each, and a bar per run (an illustration, not a measurement). Merges the two full slides, which were removed from the deck (30 November 2026).
- **Sources**: Anthropic, Equipping agents for the real world with Agent Skills, 2025-10-16: https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills. Anthropic, Demystifying evals for AI agents, 9 January 2026: https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents
- **Open**: `[speaker: name of the agent evaluation course]` in the notes.

## 16. Each later chapter repairs one part
- **Title**: Each chapter fixes one part of this window
- **Section**: Context engineering
- **Beat**: map
- **Headline**: Each later chapter repairs one part of the support agent's window with the methods of Part 3: RAG brings in passages, MCP keeps the tool list and the tool results small (one order, not the history), Skills bring in the procedure, and Subagents read many records in their own window and bring back findings.
- **Visual**: the map of the course, before What to remember; the window has the geometry of the problem slide (7), which the room saw in Part 2, no reply mark, in agreement with the deck's final recap (`frame/pages/04-*`, `FrameRecap`): the window holds instructions, tool list, ticket, the call and the order history, and on top three dashed empty slots for what the later chapters bring in, with the recap's slab names: passages, procedure, findings. The support agent beside it. One tag per click, in the order of the course, joined to its parts: 1 RAG, the passages slot, select; 2 MCP, the tool list and the order history, select; 3 Skills, the procedure slot, select; 4 Subagents, the findings slot (work that reads many records, not this lookup), isolate. Each tag: the chapter name and its methods by name in the accent colour (violet); no grey lines since the simplification of 29 November 2026 (in the notes); no small four methods diagram (too small to read). The current tag's bar and its parts violet. Component `IntroChapterRepairs`. Added 27 November 2026, action point "Introduction" (decided form then: one new slide after the problem slide); reviewed the same day; moved to the end of Part 3, 30 November 2026.
- **Sources**: what each chapter repairs: `parts/06-rag.md` and `rag/outline.md` (the policies and past cases, one search tool), `parts/05-mcp.md` (tool bloat; load definitions when the task needs them; design tools around tasks; few tools, small tool results), `parts/02-skills.md` and `skills/outline.md` (procedures outside the window, loaded when a ticket matches), `parts/03-subagents.md` (raw records read in each subagent's own window, findings come back). Method names per technology: the final recap, `frame/pages/04-each-technology-controls-one-part-of-the-window.md`.
- **Open**: compress has no chapter of its own; the notes say so, as the recap's notes do.

## 17. What to remember about context engineering
- **Title**: What to remember about context engineering
- **Section**: Context engineering
- **Beat**: remember
- **Headline**: Keep only what the step needs in the window.
- **Visual**: anchor: four takeaways, each with a small drawing from the chapter; the third draws the small four methods diagram with all four methods lit (no repair in this chapter; feedback round 2, follow-up).
- **Notes**: the testing approach is not repeated here: the chapter states it once, on "For every method: evaluate performance after changes" (27 November 2026, General action point on testing). The fourth takeaway stays "do in code what needs no model".

