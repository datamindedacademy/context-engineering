# Context engineering: Introduction extras

Outline of the Introduction's extras: slides outside the chapter's flow, moved out of `introduction/slides.md` on 27 November 2026. They are not in `introduction/slides.md`; a separate extras file at the end of the deck imports them. Each card keeps the number it had in the chapter. The page for card N is `pages/NN-slug.md`, with `outline: N`, and its speaker notes are `notes/NN-slug.md` (both in `introduction/extras/`).

## 18. Back to the ticket
- **Title**: Back to the ticket
- **Section**: Extras
- **Beat**: solved
- **Extra**: the repair of the example's ticket. Moved out of the flow in feedback round 2, follow-up (24 November 2026): the Introduction shows only the agent and its problem; the later chapters bring the solutions. In the flow it would fit after the example's problem slide.
- **Headline**: Back to the ticket: in a small window, the reply uses the right order.
- **Visual**: callback: the window of the wrong reply (from the 2022 order), grey; then the repaired window (ticket, case notes with last month's order, free space); the reply uses the right order, last month's order. No four methods diagram (feedback round 2, follow-up).
- **Open**: `[speaker: the reply of your own run]` in the notes. `[added]` isolate is not used on this ticket (the side task left the flow with feedback round 2).

## 19. One order, not the history
- **Title**: One order, not the history
- **Section**: Extras
- **Beat**: solved
- **Extra**: a close-up of select on the ticket. Moved out of the flow in feedback round 1, second pass (24 November 2026): the four methods slide now shows the method. It belongs with back to the ticket, the Extra before it.
- **Headline**: The orders tool now finds the order in code and returns only it.
- **Visual**: contrast: the orders tool before and after (`read_orders(customer)`, then `read_orders(customer, item, month)`); the result is one order, last month's order. The small four methods diagram, select lit.
- **Sources**: values from the exercise fixtures (writer notes, 23 November 2026). Anthropic, Writing effective tools for agents (search_contacts instead of list_contacts): https://www.anthropic.com/engineering/writing-tools-for-agents (`research/A.md`).
- **Open**: [verify] "about 15,000 tokens" for 91 orders (an estimate; "about 90 orders" on the slide). The new arguments `item, month` are the writer's choice: match them with the exercise's tool.

## 20. The case notes
- **Title**: The case notes
- **Section**: Extras
- **Beat**: solved
- **Extra**: a close-up of write and compress on the ticket. Moved out of the flow in feedback round 1, second pass (24 November 2026): the four methods slide now shows both methods. It belongs with back to the ticket, the Extra before it, after "One order, not the history".
- **Headline**: Case notes keep the facts outside the window until a step needs them.
- **Visual**: mechanism: facts move from the window to the case notes (short facts in words: last month's order, headphones, arrived broken), old turns are cleared, and the facts come back when needed. The small four methods diagram, write and compress lit.
- **Sources**: Anthropic, Effective context engineering for AI agents (structured note-taking; tool result clearing): https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents (quotes checked 2026-11-23).

## 21. Context compaction
- **Title**: Context compaction
- **Section**: Extras
- **Beat**: under the hood
- **Headline**: When the window nears its limit, the turns so far become a short summary, and a new window starts from it.
- **Visual**: contrast: a long window before and after it is summarized. The small four methods diagram, compress lit.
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

## 26. Do in code what needs no model
- **Title**: For every method: do in code what needs no model
- **Section**: Extras
- **Beat**: under the hood
- **Extra**: the full slide of the first practice. Moved out of the flow after the rehearsal (30 November 2026): the flow shows the two practices as two cards on one slide, "For every method: two things to keep in mind".
- **Headline**: In every method, a step with one right answer runs in code, not in the model.
- **Visual**: contrast: one step done by the model, in tokens, and by code, where only the output costs tokens.
- **Sources**: Anthropic, Equipping agents for the real world with Agent Skills, 2025-10-16: https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills. Skill authoring best practices ("Only the script's output consumes tokens"): https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices

## 27. Measure the change
- **Title**: For every method: evaluate performance after changes
- **Section**: Extras
- **Beat**: solved
- **Extra**: the full slide of the second practice. Moved out of the flow after the rehearsal (30 November 2026), with the Extra before it.
- **Headline**: One fixed task is not proof: run the same set of your own tasks before and after each change to the context, and compare.
- **Visual**: example: a stack of five of your own tasks runs twice through the agent, before the change and after it; a row of ticks and crosses and a bar per run. The marks are an illustration, not a measurement.
- **Sources**: Anthropic, Demystifying evals for AI agents, 9 January 2026: https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents
