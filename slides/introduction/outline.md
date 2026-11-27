# Context engineering: Introduction

Outline of the Introduction chapter only. The other chapters have their own owners. One `## N.` card per slide; the page for card N is `pages/NN-slug.md` with `outline: N`, and its speaker notes are `notes/NN-slug.md`, the only copy of what the speaker says. The chapter divider (the title slide and the owner's notes) is `parts/01-introduction.md`, which imports `introduction/slides.md`. The part dividers, the example divider and the Extras divider are cards with `**Type**: Section divider` and pages in `pages/`, so the deck shows them in order; they have no Beat and no Headline. The story and its decision log are in `story.md`; what changes on a slide, and why, goes to `history.md`.

## The story

**Question.** What does the model read at each step, and how do you keep only what that step needs?

**Big idea.** The right context at the right time: keep only what the step needs in the window.

**Promise.** After the Introduction, you can look at an agent's window at one step, say what that step needs, and keep the rest out: in code, in a smaller tool result, or in notes outside the window.

From: they give the agent a tool that returns all the data and trust the big window. To: they ask of each piece in the window "does this step need it?".

The Introduction is introductory. It does not follow the pattern of the technology chapters. Since feedback round 2 (24 November 2026) it gives the concepts first, in general terms, and the example after them. Three parts, each with a divider in the form of Mario's chapters ("Introduction · Part N of 3"); then an example block with its own divider ("Before we move on: an example"), where the support agent shows what the agent is and what the problem is, on one ticket (no repair: the later chapters bring the solutions); then "What to remember". The Extras come last: good slides outside the flow, for the presenter to integrate later.

The four moves are shown once, on one slide, with the shared diagram `DgFourMoves` (`components/dg/`): one context window, and a mark on a fixed side for each move. It is the heart of Part 3 and shows the four moves in general terms, one per click, each with its name and its one line; the window changes with each move. Every technology chapter shows the diagram small with its own move lit. No slide per move. Two practices follow it and hold for every move, with titles that say so: "For every move: do in code what needs no model" and "For every move: measure the change" (run the same set of your own tasks before and after a change to the context, and compare; it points to the agent evaluation course by its role). No example slide shows the four moves diagram. "Back to the ticket" (the repair with three moves) and its two close-ups ("One order, not the history" and "The case notes") are Extras.

## Section shape

| Section | Part | Question | GOAL | TRADE-OFF | Slides | Minutes |
| --- | --- | --- | --- | --- | --- | --- |
| What the agent sees | 1 of 3: What the agent sees | What does the model have to work with at each step? | Know what is in the window at each step. | Tools let the model act, look up and compute, and everything stays in the window for every later turn. `[added]` | 1 to 5 | 7 |
| Why more context makes answers worse | 2 of 3: Why more context makes answers worse | It all fits, so why not give the model everything? | Answers that stay right for the whole task. | Each piece you add may help one step, and it is one more thing to mix up at every later step. | 6 to 7 | 3 |
| Context engineering | 3 of 3: Context engineering | What belongs in the window, and how do you keep the rest out? | The right context at the right time. | Too little and the model guesses; too much and it gets lost. `[added]` What you keep out must be easy to bring back. | 8 to 12 | 9 |
| An example | none (its own divider) | What is the agent, and what is its problem? | See the problem on one ticket. | | 13 to 15 | 4 |
| What to remember | none | What do you take away? | | | 16 | 2 |
| Extras | none | Good slides outside the flow, for the presenter to integrate later. | | | 17 to 25 | |

Dividers: 1 (Part 1), 6 (Part 2), 8 (Part 3), 13 (the example), 17 (Extras). "What to remember" has no divider, as in Mario's chapters.

## Voice

Spoken, plain, short sentences, second person. A term is defined in the sentence that first uses it. Numbers are said the way a speaker says them; exact values go in the notes with their source.

The room is data engineers. They know agent, harness and tool from the precursor course. The model is described as what it is, the component they build with, never as a colleague or a new hire.

One word, one meaning. The terms come from `slides/RUNNING-EXAMPLE.md`, word for word: model, harness, agent, tool, tool result, context window, context, budget, instructions, ticket, reply, resolution, order history, case notes. "Budget" is the context window only, never money. Say "instructions". The instructions are made of the system prompt and files such as AGENTS.md (user, feedback round 2); the Instructions slide names both, everywhere else "instructions".

The move names, the same in every chapter and in the notes: load it just in time, write it outside, shrink what is there, isolate it. "Load it just in time" is a tool or search that brings in only what the step needs. "Shrink what is there" cuts what is already in the window. Other names (write, select, compress) are not used, also not in the notes.

Notes follow the form of Mario's chapters: the minutes first ("~2 min."), `[click]` where the speaker clicks, the point of the slide, and a last line "Bridge:" to the next slide. Notes never say slide numbers. One everyday comparison per idea, spoken in the notes and carried to the slides that build on it.

## The running example

The store's customer support agent, as `slides/RUNNING-EXAMPLE.md` describes it. It is hypothetical.

- Concepts first, example after (feedback round 2, 24 November 2026): Parts 1 to 3 and the two practices use general labels only (user message, tool, tool call, tool result, data, notes, task). The example terms (store, ticket, order, order history, orders tool, case notes) appear only from the example divider on, in What to remember, and in the Extras.
- The example block: the support agent on its own short slide (the store, the agent, its one tool that reads the customer's orders: the orders tool); then one problem slide: its first ticket, the whole order history in the window, and the reply added last.
- The ticket and its values come from the exercise fixtures (writer notes, 23 November 2026). No other number about the ticket or the order history is invented on a slide. The ticket on the slides: "I want a refund for the broken headphones I bought last month." (feedback round 2). The slides show the quote alone, with no label under it and no customer name; the fixture's name stays in the notes' exact values only.
- The problem: for a ticket about one order, the orders tool returns the whole order history. All of it stays in the window, and the reply, added last, closes the request with a fact from a look-alike entry: "These headphones were already refunded in December 2022." `[verify]` the fixtures show no refunded 2022 order (see card 15).
- No repair in the Introduction (feedback round 2, follow-up): the later chapters bring the solutions. The repair (the orders tool returns one order, the case notes, the old turns cleared) is an Extra, "Back to the ticket".
- At the end of the chapter the agent still has the problem, and it does not know this store's rules. The Bridge on What to remember hands over to RAG.
- `[verify]` `RUNNING-EXAMPLE.md` and the other chapters may expect the agent to leave the Introduction with the one-order tool and the case notes; that repair is now only an Extra.

## Names

- No product, vendor or organisation names on slides. Generic labels: model provider, chat client, coding agent, database.
- Allowed on slides as terms: model, tool, harness, context window, context, budget, instructions, tool list, tool call, tool result, user message, reply, and the four move names; from the example divider on, also ticket, order history, orders tool and case notes.
- `AGENTS.md` (the name of the file convention) and "system prompt" are allowed on the Instructions slide.
- MCP, RAG, Skills and Subagents do not appear on the slides. No links between chapters on the slides. The notes may say that later chapters go deeper into each move, at goal level only.
- Source names (authors, companies) appear in the card's Sources, in the notes, and on the slide only in the citation line: `<p class="sm-src">Source: Author, <a href="URL">Title</a>, Month Year</p>` (the form of the MCP and Subagents chapters; the year alone when the month is unknown), bottom left, only for a published source behind a number, a chart, a quote or a screenshot on that slide. No citation for the presenters' own data or the course exercise.

## 1. Part 1 divider
- **Title**: What the agent sees
- **Section**: What the agent sees
- **Type**: Section divider

## 2. The limits of a model
- **Title**: A model only writes text
- **Section**: What the agent sees
- **Beat**: under the hood
- **Headline**: A model can't act, knows only its training, and predicts, so an exact answer can be wrong.
- **Visual**: mechanism: the model and the context window it reads; three limits appear one per click, each on its object: it only writes text, so it can't act; its training, up to a date and nothing of yours; it predicts the next word, so an exact answer can be wrong.
- **Sources**: https://platform.claude.com/docs/en/build-with-claude/context-windows (context window vs training data; read 2026-11-23). Predicting, and exact steps in code: Anthropic, Equipping agents for the real world with Agent Skills, 2025-10-16 ("sorting a list via token generation is far more expensive than simply running a sorting algorithm"; "the deterministic reliability that only code can provide"): https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills

## 3. Instructions
- **Title**: Instructions tell the model its job
- **Section**: What the agent sees
- **Beat**: under the hood
- **Headline**: The instructions are made of the system prompt (role, rules, tone and format) and files such as AGENTS.md, and the model reads them at every turn.
- **Visual**: mechanism, a light reminder: one instructions block at the floor of the window, with two rows inside: system prompt and AGENTS.md. Three chips (role, rules, tone and format) point at the system prompt row; three AGENTS.md files (home folder: every project; repo: this project; subfolder: that folder) point at the AGENTS.md row; the whole block is "read at every turn". No third row (feedback round 2: AGENTS.md belongs inside the instructions).
- **Sources**: agents.md ("a README for agents"; nested files per package; "The closest AGENTS.md to the edited file wins"; "used by over 60k open-source projects"; fetched 2026-11-24): https://agents.md/. Home-folder level and the joined chain, root down to the working folder, read once at start (one coding agent's docs, fetched 2026-11-24): https://learn.chatgpt.com/docs/agent-configuration/agents-md
- **Open**: `[added]` the title and the three chips are the implementer's words. The home-folder file is a feature of some coding agents, not of the agents.md format: the notes say "one coding agent".

## 4. A tool
- **Title**: A tool does what the model can't
- **Section**: What the agent sees
- **Beat**: under the hood
- **Headline**: A tool is a function the harness runs: it lets the model act, look up what it was not trained on, and compute exactly.
- **Visual**: mechanism: a tool as a box with an input and an output, no code; inside the function, what it adds (act, look up, compute); its description sits in the window, in the tool list, its result enters the window, and the model's reply to the user comes last (feedback round 2).
- **Sources**: https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview (the model picks a tool by its description; your code runs the call and sends back the result); https://platform.claude.com/docs/en/build-with-claude/context-windows (tool definitions and tool results count toward the window; read 2026-11-23)

## 5. The whole window, every turn
- **Title**: The whole window is reread every turn
- **Section**: What the agent sees
- **Beat**: under the hood
- **Headline**: The model keeps nothing between calls, so every turn it rereads the whole window: the user message, its own tool calls and reply, and every tool result.
- **Visual**: mechanism: three context windows side by side, turn 1, turn 2 and turn 3, each fuller than the last; on top of each, what the model writes at that turn (a tool call, a tool call, the reply); then a violet bracket beside what each window's model reads, and one line: every turn, the model reads the whole window again (feedback round 2).
- **Sources**: https://platform.claude.com/docs/en/build-with-claude/context-windows ("previous turns are preserved completely"; tool results count toward the window; read 2026-11-23)

## 6. Part 2 divider
- **Title**: Why more context makes answers worse
- **Section**: Why more context makes answers worse
- **Type**: Section divider

## 7. Quality drops as the window fills
- **Title**: Quality drops as the window fills
- **Section**: Why more context makes answers worse
- **Beat**: under the hood
- **Headline**: Given more to read, the same model does the same task worse.
- **Visual**: evidence: the published scores redrawn as one falling line, 97% at 4K to 8K tokens down to 37% at 512K to 1M, source cited.
- **Sources**: OpenAI, Introducing GPT-5.4, March 2026, MRCR v2 with 8 needles: https://openai.com/index/introducing-gpt-5-4 (scores 97.3, 91.4, 97.2, 90.5, 86.0, 79.3, 57.5, 36.6 from 4K-8K to 512K-1M tokens; details in `research/B-alternatives.md`). Notes only: LOCA-bench (ICML 2026), 72.0 at 8K down to 21.3 at 256K on agent tasks (`research/B.md`).
- **Open**: the task hides 8 identical requests in a long chat; the speaker says the look-alike point here ("easily misled by subtle differences", OpenAI); the reply slide of the example calls it back. Notes must say that the newest model scores 96 to 100 on this test and that the agent benchmark still shows the drop. `[verify]` the page date of the newest model's release page (GPT-6 Astra, https://openai.com/index/gpt-6-astra/; `research/B-alternatives.md` could not confirm it); the notes give no date.

## 8. Part 3 divider
- **Title**: Context engineering
- **Section**: Context engineering
- **Type**: Section divider

## 9. The right context at the right time
- **Title**: The right context at the right time
- **Section**: Context engineering
- **Beat**: goal
- **Headline**: Context engineering keeps only what the step needs in the window.
- **Visual**: contrast, in general terms: a window filled with everything available beside one that holds only what this step needs, the rest free. No tool-specific labels (feedback round 2).
- **Sources**: Anthropic, Effective context engineering for AI agents, 2025-09-29 (definition, smallest set of high-signal tokens, attention budget): https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents. History: Dex Horthy, 12-factor-agents commit bc4fa56, 2025-03-31: https://github.com/humanlayer/12-factor-agents/commit/bc4fa56. Title phrase: Philipp Schmid, 2025: https://www.philschmid.de/context-engineering (`research/C.md`, C1).
- **Open**: history line in the notes only, none on the slide. [verify] the wording of the Lütke and Karpathy posts on X before quoting them (`research/C.md`).

## 10. Four moves
- **Title**: Four moves shape the window
- **Section**: Context engineering
- **Beat**: under the hood
- **Headline**: Four moves decide what enters the window, what leaves it, and when.
- **Visual**: mechanism, in general terms: the shared four moves diagram (`DgFourMoves`, its slide form) fills the slide: one context window, a mark on a fixed side for each move, and the window changes with each move. State 01: the window a few turns into a task (instructions, tool list, user message, the turns so far). One move per click, each with its name and its one line, no third line. 1 load it just in time: one slab comes in from all the data. 2 write it outside: the slab leaves to the notes. 3 shrink what is there: the turns press into one slab, the notes read back. 4 isolate it: a side task reads all the data in its own window, one slab comes back. The lit move violet, the earlier ones navy, their marks grey. Feedback round 2 (24 November 2026): general labels; the example comes after Part 3.
- **Sources**: "just in time" approach: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents (quote checked 2026-11-23). Structured note-taking and tool result clearing: the same guide (quotes checked 2026-11-23). Isolate: the same guide's sub-agent architectures ("each subagent might explore extensively ... but returns only a condensed, distilled summary of its work"; quote checked 2026-11-24).

## 11. Do in code what needs no model
- **Title**: For every move: do in code what needs no model
- **Section**: Context engineering
- **Beat**: under the hood
- **Headline**: In every move, a step with one right answer runs in code, not in the model.
- **Visual**: contrast: one step done by the model, in tokens, and by code, where only the output costs tokens.
- **Sources**: Anthropic, Equipping agents for the real world with Agent Skills, 2025-10-16: https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills. Skill authoring best practices ("Only the script's output consumes tokens"): https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices (`research/C.md`, C2).

## 12. Measure the change
- **Title**: For every move: measure the change
- **Section**: Context engineering
- **Beat**: solved
- **Headline**: One fixed task is not proof: run the same set of your own tasks before and after each change to the context, and compare.
- **Visual**: example: five tasks run twice (general labels: the task you fixed, task 2 to 5), before the change and after it, a tick or a cross per ticket and run (one ticket that was right breaks), and the right replies counted as ticks under each run. The marks are an illustration, not a measurement. One line points to the agent evaluation course by its role.
- **Sources**: Anthropic, Demystifying evals for AI agents, 9 January 2026 ("20-50 simple tasks drawn from real failures is a great start", notes only): https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents (`preflight.md` Sources, 7). 
- **Open**: `[speaker: name of the agent evaluation course]` in the notes. `[verify]` the ticks and crosses are an illustration: replace them with a real run of the exercise if one exists. `[added]` the task that was right and breaks (task 3).

## 13. Example divider
- **Title**: Before we move on: an example
- **Section**: An example
- **Type**: Section divider

## 14. The support agent
- **Title**: The support agent answers the store's tickets
- **Section**: An example
- **Beat**: example
- **Headline**: The course's agent is a store's support agent: it reads a ticket, finds the order with its one tool, and writes the reply.
- **Visual**: example: the store with its support agent; a customer's ticket comes in, its words on the card ("I want a refund for the broken headphones I bought last month."); what the agent does for it (read the ticket, find the order, write the reply); its one tool, the orders tool, which reads a customer's orders.
- **Sources**: `slides/RUNNING-EXAMPLE.md` (the store, the agent, ticket, reply, order history). The tool `read_orders(customer_id)` from the exercise fixtures (writer notes, 23 November 2026); the slides draw it as `read_orders(customer)`, with no ids (feedback round 1, 24 November 2026).

## 15. Every order goes in, the reply comes last
- **Title**: Every order goes in, the reply comes last
- **Section**: An example
- **Beat**: what can go wrong
- **Headline**: For a ticket about last month's order, the orders tool returns the whole history, and the reply, added last in the full window, closes the request with a fact from a 2022 look-alike.
- **Visual**: example, one drawing, two clicks: the ticket's words alone ("I want a refund for the broken headphones I bought last month.") and the support agent beside its window; 1 the call and the whole order history drop in (about 90 orders); 2 the reply added last at the top of the full window, "These headphones were already refunded in December 2022." (the date coral), the entry it came from (coral, "a 2022 order: refunded"), and last month's order outlined in grey. Feedback round 2 (24 November 2026): merges "The tool returns every order" and "The reply comes last"; the refund story makes the error obvious at first sight.
- **Sources**: ticket and values from the exercise fixtures (`exercises/data/orders.json`, `charges.json`, `tickets.json`); https://www.anthropic.com/engineering/writing-tools-for-agents; https://github.com/supabase/mcp/issues/124
- **Open**: `[verify]` the refunded 2022 order is not in the fixtures: order 1794 (December 2022, the same over-ear wireless headphones, with two other items) has status "delivered" and one succeeded charge (`ch_1794_1`), no refund. The slide needs it as returned and refunded: ask Mario to change the fixture (status "returned" and a refund charge), or change the slide. `[verify]` the fixture ticket (`broken-headphones`) says "My headphones from order 4417 arrived broken. I'd like my money back." The slide's words have no order id, as the numbers rule asks; align them with Mario. `[verify]` "about 15,000 tokens" for 91 orders (notes only) is an estimate. Values: order 4417 (12 February 2026, "last month's order"), the look-alikes 1378, 1428 and 1794 ("the 2022 order"); today is 18 March 2026 (`exercises/agent/instructions.md`).

## 16. What to remember about context engineering
- **Title**: What to remember about context engineering
- **Section**: What to remember
- **Beat**: remember
- **Headline**: Keep only what the step needs in the window.
- **Visual**: anchor: four takeaways, each with a small drawing from the chapter; the third draws the small four moves diagram with all four moves lit (no repair in this chapter; feedback round 2, follow-up).
- **Open**: the fourth takeaway: "do in code what needs no model" or "test on your own tickets".

## 17. Extras divider
- **Title**: Extras
- **Section**: Extras
- **Type**: Section divider

## 18. Back to the ticket
- **Title**: Back to the ticket
- **Section**: Extras
- **Beat**: solved
- **Extra**: the repair of the example's ticket. Moved out of the flow in feedback round 2, follow-up (24 November 2026): the Introduction shows only the agent and its problem; the later chapters bring the solutions. In the flow it would fit after the example's problem slide.
- **Headline**: Back to the ticket: in a small window, the reply uses the right order.
- **Visual**: callback: the window of the wrong reply (from the 2022 order), grey; then the repaired window (ticket, case notes with last month's order, free space); the reply uses the right order, last month's order. No four moves diagram (feedback round 2, follow-up).
- **Open**: `[speaker: the reply of your own run]` in the notes. `[added]` isolate it is not used on this ticket (the side task left the flow with feedback round 2).

## 19. One order, not the history
- **Title**: One order, not the history
- **Section**: Extras
- **Beat**: solved
- **Extra**: a close-up of load it just in time on the ticket. Moved out of the flow in feedback round 1, second pass (24 November 2026): the four moves slide now shows the move. It belongs with back to the ticket, the Extra before it.
- **Headline**: The orders tool now finds the order in code and returns only it.
- **Visual**: contrast: the orders tool before and after (`read_orders(customer)`, then `read_orders(customer, item, month)`); the result is one order, last month's order. The small four moves diagram, load it just in time lit.
- **Sources**: values from the exercise fixtures (writer notes, 23 November 2026). Anthropic, Writing effective tools for agents (search_contacts instead of list_contacts): https://www.anthropic.com/engineering/writing-tools-for-agents (`research/A.md`).
- **Open**: [verify] "about 15,000 tokens" for 91 orders (an estimate; "about 90 orders" on the slide). The new arguments `item, month` are the writer's choice: match them with the exercise's tool.

## 20. The case notes
- **Title**: The case notes
- **Section**: Extras
- **Beat**: solved
- **Extra**: a close-up of write it outside and shrink what is there on the ticket. Moved out of the flow in feedback round 1, second pass (24 November 2026): the four moves slide now shows both moves. It belongs with back to the ticket, the Extra before it, after "One order, not the history".
- **Headline**: Case notes keep the facts outside the window until a step needs them.
- **Visual**: mechanism: facts move from the window to the case notes (short facts in words: last month's order, headphones, arrived broken), old turns are cleared, and the facts come back when needed. The small four moves diagram, write it outside and shrink what is there lit.
- **Sources**: Anthropic, Effective context engineering for AI agents (structured note-taking; tool result clearing): https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents (quotes checked 2026-11-23).

## 21. Context compaction
- **Title**: Context compaction
- **Section**: Extras
- **Beat**: under the hood
- **Headline**: When the window nears its limit, the turns so far become a short summary, and a new window starts from it.
- **Visual**: contrast: a long window before and after it is summarized. The small four moves diagram, shrink what is there lit.
- **Sources**: Anthropic, Effective context engineering for AI agents, 2025 (compaction definition, what to keep, the warning on aggressive compaction): https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents

## 22. How much an agent reads
- **Title**: How much an agent reads
- **Section**: Extras
- **Beat**: under the hood
- **Headline**: An agent reads far more than it writes, and rereads it every turn.
- **Visual**: evidence: how much an agent reads against how much it writes.
- **Sources**: Manus (Yichao 'Peak' Ji), Context Engineering for AI Agents: Lessons from Building Manus, 2025-07-18 ("the average input-to-output token ratio is around 100:1", "the context grows with every step", "around 50 tool calls on average"; confirmed 2026-11-23): https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus
- **Open**: `[verify]` one company's own product; no method given.

## 23. Attention is shared
- **Title**: Attention is shared
- **Section**: Extras
- **Beat**: under the hood
- **Headline**: Attention is shared by everything in the window, so each piece gets less.
- **Visual**: mechanism: the same attention spread over a short and a long window.
- **Sources**: Anthropic, Effective context engineering for AI agents, 2025 ("attention budget", "n² pairwise relationships for n tokens", "stretched thin"): https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents. Vaswani et al., Attention Is All You Need, 2017 (softmax weights): https://arxiv.org/abs/1706.03762
- **Open**: `[verify]` the softmax sentence in the notes comes from general knowledge of the transformer paper, not from the research files.

## 24. The middle is read worst
- **Title**: The middle is read worst
- **Section**: Extras
- **Beat**: under the hood
- **Headline**: The model uses the start and the end of the window best, and the middle worst.
- **Visual**: evidence: a published chart, recall by position in the window.
- **Sources**: Liu et al., Lost in the Middle, TACL 2024, Table 6 (GPT-3.5-Turbo, 20 documents: 75.8, 57.2, 53.8, 55.4, 63.2 at places 1, 5, 10, 15, 20) and Table 1 (closed-book 56.1), read in the PDF 2026-11-23: https://arxiv.org/abs/2307.03172. Caveats: Veseli et al., COLM 2025: https://arxiv.org/abs/2508.07479; Laban et al., ICLR 2026 ("loss-in-middle-turns"): https://arxiv.org/abs/2505.06120
- **Open**: redrawn from the table, not a screenshot of the paper's figure (the card's Visual says a published chart).

## 25. More tools, worse choices
- **Title**: More tools, worse choices
- **Section**: Extras
- **Beat**: under the hood
- **Headline**: With more tools in the window, the model picks the right one less often.
- **Visual**: evidence: a published chart, tool choice against the number of tools.
- **Sources**: Gan and Sun, RAG-MCP, arXiv preprint 2025, Table 1 (tool selection accuracy: all tool descriptions in the prompt 13.62%, retrieved tools 43.13%; one model, qwen-max): https://arxiv.org/abs/2505.03275. Anthropic, Introducing advanced tool use, 2025 (wrong tool selection; 49% to 74% with tool search): https://www.anthropic.com/engineering/advanced-tool-use. Less is More, DATE 2025 (46 tools fail, 19 succeed): https://arxiv.org/abs/2411.15399
- **Open**: `[verify]` no source found with a curve of tool choice against the number of tools; the slide shows two bars (all tools against a few). RAG-MCP is a preprint with one model. `[verify]` the size of the full tool list in the paper's test (Table 1): if wanted, add it to the first bar's label; no number on the slide until then.
