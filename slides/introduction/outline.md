# Context engineering: Introduction

Outline of the Introduction chapter only. The other chapters have their own owners. One `## N.` card per slide; the page for card N is `pages/NN-slug.md` with `outline: N`, and its speaker notes are `notes/NN-slug.md`, the only copy of what the speaker says. The chapter divider (the title slide and the owner's notes) is `parts/01-introduction.md`, which imports `introduction/slides.md`. The part dividers and the Extras divider are cards with `**Type**: Section divider` and pages in `pages/`, so the deck shows them in order; they have no Beat and no Headline. The story and its decision log are in `story.md`; what changes on a slide, and why, goes to `history.md`.

## The story

**Question.** What does the model read at each step, and how do you keep only what that step needs?

**Big idea.** The right context at the right time: keep only what the step needs in the window.

**Promise.** After the Introduction, you can look at an agent's window at one step, say what that step needs, and keep the rest out: in code, in a smaller tool result, or in notes outside the window.

From: they give the agent a tool that returns all the data and trust the big window. To: they ask of each piece in the window "does this step need it?".

The Introduction is introductory. It does not follow the pattern of the technology chapters. Each part opens with a principle, and then the support agent shows it. The context window is on the first slide after the Part 1 divider. Three parts, each with a divider in the form of Mario's chapters ("Introduction · Part N of 3"), then "What to remember". The Extras come last: good slides outside the flow, for the presenter to integrate later.

The four moves are named once, on one plain slide, with no slide per move. Their diagram is designed later, separately. "Test every method on your own tickets" is spoken on "What to remember" only, with no slide text: it points to the test that closes each technology chapter.

## Section shape

| Section | Part | Question | GOAL | TRADE-OFF | Slides | Minutes |
| --- | --- | --- | --- | --- | --- | --- |
| What the agent sees | 1 of 3: What the agent sees | What does the model have to work with at each step? | Know what is in the window at each step. | Tools let the model act and see the store's data, and all they return stays in the window for every later step. | 1 to 5 | 9 |
| Why more context makes answers worse | 2 of 3: Why more context makes answers worse | It all fits, so why not give the model everything? | Answers that stay right for the whole ticket. | Each piece you add may help one step, and it is one more thing to mix up at every later step. | 6 to 8 | 5 |
| Context engineering | 3 of 3: Context engineering | What belongs in the window, and how do you keep the rest out? | The right context at the right time. | Too little and the model guesses; too much and it gets lost. `[added]` What you keep out must be easy to bring back. | 9 to 15 | 12 |
| What to remember | none | What do you take away? | | | 16 | 2 |
| Extras | none | Good slides outside the flow, for the presenter to integrate later. | | | 17 to 23 | |

Dividers: 1 (Part 1), 6 (Part 2), 9 (Part 3), 17 (Extras). "What to remember" has no divider, as in Mario's chapters.

## Voice

Spoken, plain, short sentences, second person. A term is defined in the sentence that first uses it. Numbers are said the way a speaker says them; exact values go in the notes with their source.

The room is data engineers. They know agent, harness and tool from the precursor course. The model is described as what it is, the component they build with, never as a colleague or a new hire.

One word, one meaning. The terms come from `slides/RUNNING-EXAMPLE.md`, word for word: model, harness, agent, tool, tool result, context window, context, budget, instructions, ticket, reply, resolution, order history, case notes. "Budget" is the context window only, never money. Say "instructions", not "system prompt".

The move names, the same in every chapter and in the notes: load it just in time, write it outside, shrink what is there, isolate it. "Load it just in time" is a tool or search that brings in only what the step needs. "Shrink what is there" cuts what is already in the window. Other names (write, select, compress) are not used, also not in the notes.

Notes follow the form of Mario's chapters: the minutes first ("~2 min."), `[click]` where the speaker clicks, the point of the slide, and a last line "Bridge:" to the next slide. Notes never say slide numbers. One everyday comparison per idea, spoken in the notes and carried to the slides that build on it.

## The running example

The store's customer support agent, as `slides/RUNNING-EXAMPLE.md` describes it. It is hypothetical.

- The agent starts as a bare loop with one tool that reads the customer's orders: the orders tool.
- The ticket and its values come from the exercise fixtures, after the exercises are set. Until then they are `[speaker: ticket and values, after the exercises]` placeholders. No number about the ticket or the order history is invented on a slide.
- The problem: for a ticket about one order, the orders tool returns the whole order history. Many turns later, all of it is still in the window, and the reply is written last, from a similar older order.
- The obvious fix, and why it fails: give it everything. More in the window makes the answers worse.
- The method: the window as a budget. Keep only what the step needs. The orders tool finds the order in code and returns only it (load it just in time). The agent writes the facts to the case notes (write it outside).
- The repair: back to the ticket. In a small window, the reply uses the right order.
- Still wrong at the end: the agent answers from what models know about stores in general, not from this store's rules.
- The agent leaves the chapter with the orders tool that returns one order and the case notes. RAG, MCP and Subagents start from them.
- Principle first: each part states the principle with generic labels, then shows it on the support agent.

## Names

- No product, vendor or organisation names on slides. Generic labels: model provider, chat client, coding agent, database.
- Allowed on slides as terms: tool, harness, context window, context, budget, instructions, tool result, ticket, reply, order history, case notes, and the four move names.
- `AGENTS.md` is allowed on its Extras slide, as the name of the file convention.
- MCP, RAG, Skills and Subagents do not appear on the slides. No links between chapters on the slides. The notes may say that later chapters go deeper into each move, at goal level only.
- Source names (authors, companies) appear in the card's Sources, in the notes, and on the slide only in the citation line: `<p class="sm-src">Authors or organisation, short title, year</p>`, bottom left, only on a slide with a picture from a source or a specific value.

## 1. Part 1 divider
- **Title**: What the agent sees
- **Section**: What the agent sees
- **Type**: Section divider

## 2. The model sees only its window
- **Title**: Training and a window, nothing else
- **Section**: What the agent sees
- **Beat**: under the hood
- **Headline**: The model can't act, and knows only its training and its context window.
- **Visual**: mechanism: the model beside an empty context window; it can only write text from the two.
- **Sources**: https://platform.claude.com/docs/en/build-with-claude/context-windows (context window vs training data; read 2026-11-23)

## 3. A tool is a function
- **Title**: A tool is a function
- **Section**: What the agent sees
- **Beat**: under the hood
- **Headline**: A tool lets the model act: a function with name, description and result.
- **Visual**: mechanism: a tool as a box with an input and an output, no code; its description sits in the window, and its result enters the window.
- **Sources**: https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview (the model picks a tool by its description; your code runs the call and sends back the result); https://platform.claude.com/docs/en/build-with-claude/context-windows (tool definitions and tool results count toward the window; read 2026-11-23)

## 4. Results stay in the window
- **Title**: Results stay in the window
- **Section**: What the agent sees
- **Beat**: under the hood
- **Headline**: Every tool result stays in the window, and the model rereads it each turn.
- **Visual**: mechanism: the agent loop; each tool result lands in the window as a slab and stays.
- **Sources**: https://platform.claude.com/docs/en/build-with-claude/context-windows ("previous turns are preserved completely"; tool results count toward the window; read 2026-11-23)

## 5. The whole order history
- **Title**: The tool returns every order
- **Section**: What the agent sees
- **Beat**: what can go wrong
- **Headline**: For a ticket about one order, the orders tool returns the whole history.
- **Visual**: example: the ticket, then the whole order history fills the window; one order is needed.
- **Sources**: ticket and values from the exercise fixtures (writer notes, 23 November 2026); https://www.anthropic.com/engineering/writing-tools-for-agents; https://github.com/supabase/mcp/issues/124; https://code.claude.com/docs/en/mcp
- **Open**: `[verify]` "about 15,000 tokens" for 91 orders is an estimate; check it against the fixtures. Notes only (user, 23 November 2026): a real case, a tool result over the 25,000-token limit of a coding agent (`research/A.md`, Supabase issue 124).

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
- **Open**: the task hides 8 identical requests in a long chat; the speaker says the look-alike point here ("easily misled by subtle differences", OpenAI) to lead into the reply slide. Notes must say that the newest model scores 96 to 100 on this test and that the agent benchmark still shows the drop. `[verify]` the page date of the newest model's release page (GPT-6 Astra, https://openai.com/index/gpt-6-astra/; `research/B-alternatives.md` could not confirm it); the notes give no date.

## 8. The reply comes last
- **Title**: The reply comes last
- **Section**: Why more context makes answers worse
- **Beat**: what can go wrong
- **Headline**: The reply is written last, in the fullest window, from a similar order.
- **Visual**: callback: the full window of the ticket; the reply is written at the top, from the wrong order.
- **Open**: values from the exercise fixtures (`origin/exercises/rag-skills`, `exercises/store/fixtures/`): order 4417 (12 February 2026), the look-alikes 1378, 1428 and 1794; today is 18 March 2026, stated in the agent's instructions (`exercises/agent/instructions.md`, "Today is Wednesday 18 March 2026.").

## 9. Part 3 divider
- **Title**: Context engineering
- **Section**: Context engineering
- **Type**: Section divider

## 10. The right context at the right time
- **Title**: The right context at the right time
- **Section**: Context engineering
- **Beat**: goal
- **Headline**: Context engineering keeps only what the step needs in the window.
- **Visual**: contrast: the full window beside one that holds only what the step needs.
- **Sources**: Anthropic, Effective context engineering for AI agents, 2025-09-29 (definition, smallest set of high-signal tokens, attention budget): https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents. History: Dex Horthy, 12-factor-agents commit bc4fa56, 2025-03-31: https://github.com/humanlayer/12-factor-agents/commit/bc4fa56. Title phrase: Philipp Schmid, 2025: https://www.philschmid.de/context-engineering (`research/C.md`, C1).
- **Open**: history line in the notes only, none on the slide. [verify] the wording of the Lütke and Karpathy posts on X before quoting them (`research/C.md`).

## 11. Four moves
- **Title**: Four moves
- **Section**: Context engineering
- **Beat**: under the hood
- **Headline**: Four moves decide what enters the window, what leaves it, and when.
- **Visual**: words: the four move names, one line each. The diagram is designed later.
- **Sources**: "just in time" approach: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents (quote checked 2026-11-23).

## 12. Do in code what needs no model
- **Title**: Do in code what needs no model
- **Section**: Context engineering
- **Beat**: under the hood
- **Headline**: A step with one right answer runs in code, not in the model.
- **Visual**: contrast: one step done by the model, in tokens, and by code, where only the output costs tokens.
- **Sources**: Anthropic, Equipping agents for the real world with Agent Skills, 2025-10-16: https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills. Skill authoring best practices ("Only the script's output consumes tokens"): https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices (`research/C.md`, C2).

## 13. One order, not the history
- **Title**: One order, not the history
- **Section**: Context engineering
- **Beat**: solved
- **Headline**: The orders tool now finds the order in code and returns only it.
- **Visual**: contrast: the orders tool before and after; the result is one order.
- **Sources**: values from the exercise fixtures (writer notes, 23 November 2026). Anthropic, Writing effective tools for agents (search_contacts instead of list_contacts): https://www.anthropic.com/engineering/writing-tools-for-agents (`research/A.md`).
- **Open**: [verify] "about 15,000 tokens" for 91 orders (an estimate). The new arguments `item, month` are the writer's choice: match them with the exercise's tool.

## 14. The case notes
- **Title**: The case notes
- **Section**: Context engineering
- **Beat**: solved
- **Headline**: Case notes keep the facts outside the window until a step needs them.
- **Visual**: mechanism: facts move from the window to the case notes, and come back when needed.
- **Sources**: Anthropic, Effective context engineering for AI agents (structured note-taking; tool result clearing): https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents (quotes checked 2026-11-23).

## 15. Back to the ticket
- **Title**: Back to the ticket
- **Section**: Context engineering
- **Beat**: solved
- **Headline**: Back to the ticket: in a small window, the reply uses the right order.
- **Visual**: callback: the window of the wrong reply, now small; the reply uses the right order.
- **Open**: `[speaker: the reply of your own run]` in the notes. The last Bridge (on the remember slide) leads to RAG: [verify] or an Introduction exercise.

## 16. What to remember about context engineering
- **Title**: What to remember about context engineering
- **Section**: What to remember
- **Beat**: remember
- **Headline**: Keep only what the step needs in the window.
- **Visual**: anchor: four takeaways, each with a small drawing from the chapter.
- **Open**: the fourth takeaway: "do in code what needs no model" or "test on your own tickets".

## 17. Extras divider
- **Title**: Extras
- **Section**: Extras
- **Type**: Section divider

## 18. Context compaction
- **Title**: Context compaction
- **Section**: Extras
- **Beat**: under the hood
- **Headline**: A long ticket is summarized, and the window shrinks to what the next step needs.
- **Visual**: contrast: a long window before and after it is summarized.

## 19. AGENTS.md
- **Title**: AGENTS.md
- **Section**: Extras
- **Beat**: under the hood
- **Headline**: A file such as AGENTS.md gives the agent its standing instructions on every turn.
- **Visual**: example: an AGENTS.md file, and where it sits in the window on every turn.

## 20. How much an agent reads
- **Title**: How much an agent reads
- **Section**: Extras
- **Beat**: under the hood
- **Headline**: An agent reads far more than it writes, and rereads it every turn.
- **Visual**: evidence: how much an agent reads against how much it writes. `[verify]`

## 21. Attention is shared
- **Title**: Attention is shared
- **Section**: Extras
- **Beat**: under the hood
- **Headline**: Attention is shared by everything in the window, so each piece gets less.
- **Visual**: mechanism: the same attention spread over a short and a long window.

## 22. The middle is read worst
- **Title**: The middle is read worst
- **Section**: Extras
- **Beat**: under the hood
- **Headline**: The model uses the start and the end of the window best, and the middle worst.
- **Visual**: evidence: a published chart, recall by position in the window.

## 23. More tools, worse choices
- **Title**: More tools, worse choices
- **Section**: Extras
- **Beat**: under the hood
- **Headline**: With more tools in the window, the model picks the right one less often.
- **Visual**: evidence: a published chart, tool choice against the number of tools. `[verify]`
