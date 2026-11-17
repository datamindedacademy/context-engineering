---
layout: section
class: course-divider
title: "Introduction"
---

<p class="section-index">Day 1</p>

# Introduction

<!--
Owner: Ege. Duration: 30 to 35 minutes, 16 content slides.

The line of the chapter:
1. The agent loop: each step sends the whole context again.
2. On long work, agents get worse.
3. The evidence: longer input lowers the quality (context rot).
4. The window is a budget with a fixed part (system prompt, AGENTS.md) and a growing part. Context engineering manages it with four moves.
5. Deeper where it matters: compaction, context rot, caching.
6. What you can do in Claude Code, and the technologies of this course.
7. Extra after the close: /context in Claude Code.

TODO: Explain why we use Claude Code. The techniques also apply when you build agents.
We use Claude Code for ease of use. It is not only a personal productivity tool.

Bridge: "Before we talk about context, let us look at what an agent does."
-->

---
layout: default
class: ce
label: "Intro · The window"
---

# An agent is a model that uses tools in a loop until the task is done

<div class="ce-visual">
<CeFigure src="/images/intro/anthropic-agent-loop-cropped.png" alt="Anthropic's figure of an autonomous agent: a human talks to an LLM call. The LLM call sends an action to the environment and gets feedback back, in a loop, until it stops." />
</div>

<div class="ce-source"><cite>Source: Anthropic, <a href="https://www.anthropic.com/engineering/building-effective-agents">Building effective agents</a> (2024)</cite></div>

<!--
Most people in the room use an agent every day. This slide gives us shared words for it.

Read the figure in the terms of this course. "LLM call" is the model. "Action" is a tool call. The environment is the harness and its tools: files, a shell, an API. "Feedback" is the tool result. "Stop" is the answer. Anthropic's short definition: "LLMs autonomously using tools in a loop".

The model chooses an action. The harness executes it and sends the result back. Then the model chooses the next action. The loop stops when the model decides the task is complete, when it needs your input, or when the harness reaches a limit.

An analogy that helps some people: the model is the processor, the context window is its working memory, and the harness is the operating system that decides what goes into that memory.

Source: https://www.anthropic.com/engineering/building-effective-agents

Bridge: "The model keeps no memory between two calls. Everything it knows about the task is in its context window. What is in that window?"
-->

---
layout: default
class: ce
label: "Intro · The window"
clicks: 2
---

# The context window is a budget, with a fixed part and a growing part

<div class="ce-visual">
<CeContextWindow
  preset="budget"
  title="Context window"
  :capacity-text="['the fixed part', 'the fixed part', 'the growing part'][$clicks]"
  :clicks="$clicks"
  :set="{ system: { at: 0 }, tools: { at: 0 }, instructions: { at: 1 }, skills: { at: 1 }, messages: { at: 2 }, results: { at: 2 }, free: { at: 2 } }"
  :highlight="[['system', 'tools'], ['instructions', 'skills'], ['messages', 'results']][$clicks]"
/>
</div>

<div class="ce-source"><cite>Source: Anthropic, <a href="https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents">Effective context engineering for AI agents</a> (2025)</cite></div>

<!--
The anchor diagram of the course, built in three steps. Every later chapter reuses it.

Start: the system prompt and the tool definitions. The harness builder writes them.
Click 1: instruction files (CLAUDE.md) and skill descriptions. You write them. With the first two parts, this is the fixed part: it is in the window before you type anything.
Click 2: the growing part: your messages, tool results and documents. Then the free space.

Say the two names once: the fixed part is read at every step; the growing part fills with messages and tool results.

Anthropic calls context "a finite resource with diminishing marginal returns" and speaks of an "attention budget": each token you add takes some attention from all the others. The fixed part must earn its place, because a line in it is read at every step of every task. The growing part is where long tasks fail, because every step adds messages and tool results to it.

Source: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents

Bridge: "The growing part fills at every step. How fast?"
-->

---
layout: default
class: ce
label: "Intro · The window"
---

# Each turn sends the whole history again, so the context grows with every tool call

<div class="ce-visual">
<CeFigure src="/images/intro/langchain-context-growth-cropped.png" alt="LangChain figure: in turn 1 the model gets a system message, a human message, a tool call and its feedback. In turn 2 it gets all of that again plus a second tool call and its feedback. The stack grows at each turn." />
</div>

<div class="ce-source"><cite>Source: LangChain, <a href="https://www.langchain.com/blog/context-engineering-for-agents">Context Engineering</a> (2025)</cite></div>

<!--
Point at the two stacks. Turn 1: system message, your message, one tool call, its feedback. Turn 2: all of that again, plus a new tool call and its feedback. Turn 3 adds two more blocks, and so on.

The model keeps no state. What feels like a conversation is one growing text that the harness sends again at every step. All that the model knows about your task is in that text. This text is the context, and the fixed-size input that holds it is the context window. Current models offer up to 1 million tokens. A token is the unit of text that the model reads and writes.

Two numbers from Manus, a production agent: a typical task takes about 50 tool calls, and the agent reads about 100 input tokens for each token it writes. The window fills with what the agent read, and you did not choose most of it.

Sources:
https://www.langchain.com/blog/context-engineering-for-agents
https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus

Bridge: "Fifty tool calls make a long text. What happens to the agent when the text gets long?"
-->

---
layout: default
class: ce
label: "Intro · The evidence"
---

# When an agent runs for a long time, its work often gets worse

<div class="ce-visual">
<ol>
  <li>It forgets an instruction from the start of the session.</li>
  <li>It picks the wrong tool.</li>
  <li>It loses the thread in a large amount of material.</li>
</ol>
</div>

<div class="ce-source"><b>Illustrative:</b> three typical failures of long agent work.</div>

<!--
Tell one short example of your own: an agent that did worse after an hour of work than in its first minutes. Then read the three failures. Most people in the room have seen all three.

Do not explain the causes yet. Say that the three failures have one cause, and it is in the context window. Say that this is not only a feeling: researchers measured it. The wrong-tool failure comes back with its evidence (RAG-MCP) in the Skills chapter.

Bridge: "The first measurement: what happens to a model when only the length of the input changes?"
-->

---
layout: default
class: ce
label: "Intro · The evidence"
---

# Researchers call it context rot: all 18 models got worse as the input grew

<div class="ce-visual">
<CeFigure src="/images/intro/chroma-hero-plot.png" alt="Chroma Context Rot lead chart: score against input length in tokens for Claude Sonnet 4, GPT-4.1, Qwen3-32B and Gemini 2.5 Flash. All four curves fall as the input grows." />
</div>

<div class="ce-source"><cite>Source: Chroma, <a href="https://www.trychroma.com/research/context-rot">Context Rot: How Increasing Input Tokens Impacts LLM Performance</a> (2025)</cite></div>

<!--
Point at the shape, not at the labels: every curve falls from left to right. Up is the score on a simple task (repeat a list of words). Right is the input length in tokens, on a log scale. The chart shows four of the 18 models. The study made 194,480 model calls.

The tasks were simple on purpose. The task did not get harder. Only the input got longer. Quote from the report: "Model performance consistently degrades with increasing input length." This effect has a name: context rot.

So a larger window does not give better answers. It gives more room, and the same problem. We come back to why it happens later in this chapter.

Source: https://www.trychroma.com/research/context-rot

Bridge: "So every token in the window costs some quality, and the fixed part must earn its place. Two parts of it are text that someone writes: the system prompt and the instruction file. Who writes each one, and what goes in it?"
-->

---
layout: default
class: ce
label: "Intro · The fixed part"
---

# The system prompt sets the agent's role; AGENTS.md describes your repository

<div class="ce-visual ci-code">
<p class="ce-codelabel">AGENTS.md · at the repository root</p>

```md
## Commands
- Test: `uv run pytest -q`, lint: `uv run ruff check .`
## Layout
- `pipelines/`: one folder per data source
## Conventions and limits
- SQL lives in `sql/`, never inline in Python
- Never edit `migrations/` by hand
```

</div>

<div class="ce-source"><b>Illustrative:</b> example file. <cite>Sources: <a href="https://agents.md">agents.md</a> · <a href="https://code.claude.com/docs/en/memory">Claude Code docs, memory</a></cite></div>

<!--
Two parts of the fixed part are text that is written before you type anything.

The system prompt: the harness builder writes it, for example Anthropic for Claude Code. It sets the agent's role, its rules and how it uses its tools. Anthropic's advice for system prompts: clear, direct language, in sections such as background information, instructions, tool guidance and output description. As a user you do not edit it.

AGENTS.md: a Markdown file in your repository that the harness loads at the start of every session. The agents.md site calls it "a README for agents". It holds what applies to every task: build and test commands, the project layout, the conventions and the limits. The file on the slide is invented, in the form that agents.md suggests.

Claude Code calls this file CLAUDE.md. The docs: "Claude reads them at the start of every session." It reads an AGENTS.md instead when the repository has no CLAUDE.md, and a CLAUDE.md can import one with the line @AGENTS.md. Note for the curious: Claude Code puts CLAUDE.md in the window as a user message right after the system prompt, not inside the system prompt.

Files nest. In Claude Code: ~/.claude/CLAUDE.md in your home folder applies to all your projects; CLAUDE.md at the repository root is shared with the team through Git; a CLAUDE.md in a subfolder loads when Claude works on a file in that subfolder. The files are added together, not replaced, and the most specific file is read last. agents.md gives the same advice for monorepos: one AGENTS.md per package, and the file nearest to the edited file wins.

Keep it short. The Claude Code docs target under 200 lines per file: every line is read at every step. A multi-step procedure belongs in a skill, which is the next chapter.

Sources:
https://agents.md
https://code.claude.com/docs/en/memory
https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents

Bridge: "That is the budget and who fills it. To manage it, context engineering names four moves."
-->

---
layout: default
class: ce
label: "Intro · Four moves"
---

# Context engineering fills the window for the next step with four moves

<div class="ce-visual">
<CeFigure src="/images/intro/martin-context-eng-overview.png" alt="Lance Martin's overview figure with four columns: write context (long-term memories, scratchpad, state), select context (retrieve tools, scratchpad, memory, knowledge), compress context (summarize, trim), isolate context (partition in state, hold in a sandbox, partition across agents)." />
</div>

<div class="ce-source"><cite>Source: Martin, <a href="https://rlancemartin.github.io/2025/06/23/context_engineering">Context Engineering for Agents</a> (2025)</cite></div>

<!--
The definition, from Andrej Karpathy: context engineering is "the delicate art and science of filling the context window with just the right information for the next step". Point at the last three words: the right content changes at each step of the loop. Anthropic's version of the goal: "the smallest possible set of high-signal tokens".

Prompt engineering is one part of it. A good prompt is still needed, but it is one part of the budget. The harness, the tools and the agent itself fill the other parts.

Read the four column headings, one sentence each, with one example:
Write: save context outside the window. Example: the agent writes a plan to todo.md, or you write CLAUDE.md.
Select: pull context into the window when the step needs it. Example: the agent keeps the path of a 4,800-line log and reads the 40 lines around the error.
Compress: keep only the tokens the task still needs. Example: compaction, the next slide.
Isolate: split work across separate windows. Example: a subagent reads 20 files and returns a short answer.

Three questions sit behind every move: does this belong in the window, when does it enter and leave, and how many tokens does it get? That is the course message: the right information, at the right time, in the right amount.

Sources:
https://rlancemartin.github.io/2025/06/23/context_engineering
https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus

Bridge: "You meet one move every day, often without noticing: your harness compresses the window for you. It calls this compaction."
-->

---
layout: default
class: ce
label: "Intro · The growing part"
---

# Harnesses compress by compaction: old turns become a summary, recent turns stay

<div class="ce-visual">
<CeFigure src="/images/intro/langchain-compaction-cropped.png" alt="LangChain figure: before summarizing, the conversation holds six messages. A compaction step saves the original messages to a file and replaces messages 1 to 4 with one summary and a pointer to the file. After summarizing, the summary sits first and the recent messages stay as they were." />
</div>

<div class="ce-source"><cite>Source: LangChain, <a href="https://www.langchain.com/blog/autonomous-context-compression">Autonomous context compression</a> (2026)</cite></div>

<!--
Follow the figure from left to right.
Left: the conversation before compaction, six messages and more.
Middle: the compaction step. A model writes a summary of the old messages. The original messages are saved to a file.
Right: messages 1 to 4 are now one block, "Summary + pointer". The pointer is the path of the saved file. The recent messages stay word for word.

Claude Code does the same. It compacts automatically when the window is nearly full, and you can run /compact yourself. The summary is structured: the goal, the decisions, the files, the open work. The point of compaction is that the session continues with a free window.

A lighter form exists. Philipp Schmid separates two techniques. Clearing removes what the agent can fetch again: a 500-line file read becomes "Output saved to /src/main.py". It can be undone. Summarizing rewrites history into a shorter text. It cannot be undone. His order: keep raw content while there is room, then clear, and summarize only when clearing does not free enough space. Anthropic calls clearing old tool results the lightest form of compaction.

Sources:
https://www.langchain.com/blog/autonomous-context-compression
https://www.philschmid.de/context-engineering-part-2
https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents

Bridge: "A summary is shorter than the original. So what does the agent keep after compaction, and what does it lose?"
-->

---
layout: default
class: ce
label: "Intro · The growing part"
---

# After compaction, files on disk come back and the conversation is a summary

<div class="ce-visual">
<div class="ce-table plain">
<table>
<thead><tr><th>Reloaded from disk</th><th>Only in the summary</th></tr></thead>
<tbody>
<tr><td>Instruction files and auto memory</td><td>Instructions you typed in the chat</td></tr>
<tr><td>Skill descriptions</td><td>Tool results and error messages</td></tr>
<tr><td>Up to five recent files</td><td>Rules that load for one folder</td></tr>
</tbody>
</table>
</div>
</div>

<div class="ce-source"><cite>Source: Claude Code docs, <a href="https://code.claude.com/docs/en/context-window">Explore the context window</a> (2026)</cite></div>

<!--
This is what Claude Code keeps and loses. Other harnesses differ in detail, but the split is the same: what is on disk comes back, what was only in the conversation becomes a few sentences of summary.

Left column, reloaded from disk after compaction: the project CLAUDE.md, auto memory, the skill descriptions, and up to five of the files Claude read or edited, the most recently changed first. A file over 5,000 tokens comes back as a path only. Skill bodies that were in use also come back, up to 5,000 tokens each.

Right column, only in the summary: an instruction you typed in turn 3, the exact output of a command, an error message, and rules with a paths filter (they loaded when Claude touched a matching file, so they were part of the conversation).

The practical rule: an instruction that must hold for the whole session belongs in CLAUDE.md, not in a chat message. Exact values (a table name, a threshold) belong in a file.

Source: https://code.claude.com/docs/en/context-window

Bridge: "Compaction makes the window shorter. But length is not the only cause of context rot. Position is another."
-->

---
layout: default
class: ce
label: "Intro · The growing part"
---

# Length is not the only cause: models use the middle of the window worst

<div class="ce-visual">
<CeFigure src="/images/intro/liu-lost-in-the-middle-fig1-cropped.svg" alt="Lost in the Middle, figure 1: accuracy against the position of the document with the answer among 20 documents. Accuracy is 75.8% at position 1, falls to about 54% in the middle and rises to 63.2% at position 20. A dashed line marks 56.1%, the score with no documents." />
</div>

<div class="ce-source"><cite>Source: Liu et al., <a href="https://arxiv.org/abs/2307.03172">Lost in the Middle: How Language Models Use Long Contexts</a> (2023)</cite></div>

<!--
The model gets 20 documents and a question. One document holds the answer. The researchers move that document from position 1 to position 20.

Point at the curve. With the answer first: 75.8% correct. With the answer last: 63.2%. With the answer in the middle: about 54%. Then point at the dashed line: 56.1% is the score with no documents at all. An answer in the middle of the window is worse than no answer.

Why this matters for agents: after 50 tool calls, your first instruction and the goal of the task sit in the middle of the window. That is the "forgot an instruction" failure. Manus works around it with recitation: the agent rewrites a todo.md file after each step, so the plan is read again at the end of the window.

Anthropic gives the reason for context rot in general: every token attends to every other token, so n tokens give n squared relations to keep track of. Attention spreads thinner as the window grows. There is no hard limit where it breaks; it is a gradient.

Sources:
Liu et al., "Lost in the Middle", TACL 2023: https://arxiv.org/abs/2307.03172
https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus
https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents

Bridge: "Position is the second cause. The third is what sits next to the answer."
-->

---
layout: default
class: ce
label: "Intro · The growing part"
---

# Near misses hurt too: one passage on the same subject lowers accuracy

<div class="ce-visual">
<CeFigure src="/images/intro/chroma-needle-distractor-cropped.png" alt="Chroma example: the needle says the best writing advice from a college classmate was to write every week. An irrelevant passage is about packing. A distractor says the best writing tip from a college professor was to write every day." />
</div>

<div class="ce-source"><cite>Source: Chroma, <a href="https://www.trychroma.com/research/context-rot">Context Rot: How Increasing Input Tokens Impacts LLM Performance</a> (2025)</cite></div>

<!--
The question: "What was the best writing advice I got from my college classmate?" The needle answers it: write every week. The distractor is on the same subject but answers a different question: a professor, write every day. The passage about packing is only irrelevant.

In the Chroma study, one distractor was already enough to lower accuracy, and four lowered it more. Irrelevant text costs less than a near miss. The model has to tell two similar passages apart, and the longer the input, the more often it fails.

Agents produce near misses all the time: two versions of a file, an old error and a new one, the search results for a similar table. The RAG chapter returns to this, because retrieval brings near misses by design.

Source: https://www.trychroma.com/research/context-rot

Bridge: "So keep the window short and clean. Quality is one cost of the window. Money is the other, and the fixed part is where a cache saves it."
-->

---
layout: default
class: ce
label: "Intro · The fixed part"
---

# The fixed part is the same at every step, so a cache cuts its cost to one tenth

<div class="ce-visual">
<div class="ce-stack">
<CeContextWindow
  pair
  title="✓ The fixed part is the same as at the last step"
  capacity-text="read from the cache"
  highlight="new"
  :ring="false"
  :segments="[
    { kind: 'other', label: 'Fixed part and earlier steps', flex: 5.5 },
    { id: 'new', kind: 'results', label: 'Added at the end', flex: 2.3 },
    { kind: 'free', label: 'Free', flex: 1 },
  ]"
/>
<CeContextWindow
  pair
  title="✗ A timestamp at the start changes"
  capacity-text="nothing is cached"
  highlight="ts"
  :ring="false"
  :segments="[
    { id: 'ts', kind: 'instructions', flex: 0.12 },
    { kind: 'other', label: 'Not cached', flex: 5.38 },
    { kind: 'results', label: 'Added at the end', flex: 2.3 },
    { kind: 'free', label: 'Free', flex: 1 },
  ]"
/>
</div>
</div>

<div class="ce-source"><cite>Sources: Manus, <a href="https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus">Context Engineering for AI Agents</a> (2025); Anthropic, <a href="https://platform.claude.com/docs/en/build-with-claude/prompt-caching">Prompt caching</a></cite></div>

<!--
Start from the budget. The fixed part (system prompt, tools, instruction files, skill descriptions) sits at the start of the window and does not change between steps. The model keeps no state, so every step sends the fixed part again, and it is billed again: 50 times in a task of 50 tool calls. With 100 input tokens for each output token, input is almost the whole bill.

Providers cache the start of the input (the prefix) when they have seen it before. Anthropic's prices: a cache read costs 0.1 times the normal input price (some of the newest models less), a cache write costs 1.25 times, and the cache lives 5 minutes, renewed at each use. So after the first step, the fixed part costs one tenth. When the agent only adds at the end, the earlier steps are part of the prefix and are cached too. Manus calls the cache hit rate "the single most important metric for a production-stage AI agent".

Read the two bars. Top: the fixed part and the earlier steps are the same as at the last step, so they are read from the cache; only the part added at the end is paid at full price. Bottom: a timestamp in the first line changes (the thin dark part), so nothing after it is cached. The match must be exact: one changed token is enough.

The rule: keep the start identical and only add at the end. One changed token breaks the cache.

The order of the prefix is tools, then system prompt, then messages. A change at one level breaks the cache for that level and everything after it. So: no timestamps at the top, a stable order, append only, and do not add or remove tools during a task. Manus keeps all tools and blocks the ones that are not allowed at a step ("mask, don't remove").

This is the price of cleaning the window. Compaction rewrites the history, so the next step has a new prefix after the fixed part. A harness compacts rarely and at the end, not at every step. For a user: this is why Claude Code does not rearrange your context, and why a changed CLAUDE.md or MCP server list in the middle of a session costs more than it seems.

Sources:
https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus
https://platform.claude.com/docs/en/build-with-claude/prompt-caching

Bridge: "Quality and cost both depend on what is in the window. In Claude Code, three controls act on it."
-->

---
layout: default
class: ce
label: "Intro · In practice"
---

# You decide when to compact, when to clear, and what loads at the start

<div class="ce-visual">
<div class="ce-table">
<table>
<thead><tr><th>You use</th><th>What happens in the window</th></tr></thead>
<tbody>
<tr><td><code>/compact</code> + a focus</td><td>The conversation becomes a summary of what you name</td></tr>
<tr><td><code>/clear</code></td><td>The conversation is gone; the fixed part loads again</td></tr>
<tr><td>Instruction file</td><td>What you write once loads at the start of every session</td></tr>
</tbody>
</table>
</div>
</div>

<div class="ce-source"><cite>Source: Claude Code docs, <a href="https://code.claude.com/docs/en/context-window">Explore the context window</a> (2026)</cite></div>

<!--
Each row is one of the four moves, done by hand.

/compact is compress. Give it a focus, for example "/compact focus on the auth bug fix", before you start a long new task. The summary keeps what you choose instead of what the automatic pass guesses is important. /rewind can also summarize only a part of the conversation.

/clear is the reset. Use it when you switch to unrelated work. Old conversation crowds out the files you need next and costs tokens on every message.

CLAUDE.md is write. What must hold for every session goes there, and it survives compaction (the previous slides). Keep it short: every line is read at every step.

The rule: compact at a moment you choose, not when the window is full. Claude Code compacts automatically when the window is nearly full. /autocompact sets how full the window gets before that happens. The automatic pass guesses; you know when a task ends.

Source: https://code.claude.com/docs/en/context-window

Bridge: "These are manual controls. The four technologies of this course build the same moves into the setup."
-->

---
layout: default
class: ce
label: "Intro · The course map"
clicks: 3
---

# Skills, subagents, MCP and RAG each manage one part of the budget

<div class="ce-visual">
<CeContextWindow
  preset="budget"
  :highlight="['skills', 'messages', 'tools', 'results'][$clicks]"
  :set="[{ skills: { outside: 'Skills' } }, { messages: { outside: 'Subagents' } }, { tools: { outside: 'MCP' } }, { results: { outside: 'RAG' } }][$clicks]"
/>
</div>

<div class="ce-callouts tall">
  <div><span><b>Skills.</b> Move procedures out of the fixed part.</span></div>
  <div v-click="1"><span><b>Subagents.</b> Isolate a long piece of work in a second window.</span></div>
  <div v-click="2"><span><b>MCP.</b> Decide which tools and tool results enter.</span></div>
  <div v-click="3"><span><b>RAG.</b> Choose the passages from a large body of knowledge.</span></div>
</div>

<!--
This is the roadmap. The same picture opens each chapter with its own part lit.

Clicks: one chapter per click, in course order: Skills, Subagents, MCP, RAG. At each click the part of that chapter is at full colour, with the chapter name above it, and its line appears.

Skills: the select move. Procedures that you would put in CLAUDE.md stay out of the window. Only a short description is in the fixed part; the full text loads when a task needs it.
Subagents: the fourth move, isolate. Take an investigation that reads 20 files. A subagent does it in its own window and returns a short answer, so the reads never enter yours.
MCP: the select move for tools from other systems. Each tool definition sits in the fixed part, and each result in the growing part. The RAG-MCP evidence on tool choice is in the Skills chapter.
RAG: the select move for knowledge. From a large body of documents, only the passages for this question enter the window.

Bridge: "Before we start with Skills, the point of today in one sentence."
-->

---
layout: default
class: ce
label: "Intro · Recap"
---

# Context engineering keeps the right information in the window at each step

<div class="ce-visual">
<CeContextWindow
  preset="budget"
  :highlight="['instructions', 'skills']"
  :ring="false"
/>
</div>

<p class="ce-lead">You write two parts of the fixed part yourself: the instruction files and the skills.</p>

<!--
The point of the chapter, as statements:
1. An agent sends its whole window again at every step, and the window grows with every tool call.
2. A longer window gives worse answers (context rot): length, position and near misses all count. It also costs more at every step.
3. Context engineering manages the window as a budget with four moves: write, select, compress, isolate.
4. In Claude Code you can see the budget with /context and act with /compact, /clear and CLAUDE.md.

The course message once more: give an agent the right information, at the right time, in the right amount.

The two highlighted parts are instruction files and skills: the fixed part that you write. That is where the next chapter starts.

Bridge: "Before Skills, one extra: you can see this budget in your own session."
-->

---
layout: default
class: ce
label: "Intro · In practice"
---

# The /context command shows the budget of your session part by part

<div class="ce-visual ci-code">
<p class="ce-codelabel">Terminal output · /context</p>

```text
Context usage · 68k of 200k tokens (34%)
System prompt       3.2k
System tools       12.1k
MCP tools           4.6k
Memory files        2.5k
Skills              0.5k
Messages           45.1k
Free space          132k
```

</div>

<div class="ce-source"><b>Illustrative:</b> token counts of one session.</div>

<!--
Extra after the close of the chapter: show it if time allows. Live demo if possible: run /context in a fresh session, then again after some work.

Map the lines to the budget. System prompt and system tools: the harness builder's part. MCP tools, memory files (CLAUDE.md and auto memory) and skills: the fixed part that you add. Messages: the growing part, with every tool result in it. Free space: what is left. Claude Code also keeps a reserve for automatic compaction.

/context also gives suggestions, and lists which CLAUDE.md and memory files loaded. Run /memory to open and edit those files.

The numbers on the slide are an example. In a fresh session the fixed part is often 15k to 25k tokens before you type anything. One MCP server with many tools can add more than all your instruction files together.

Source: https://code.claude.com/docs/en/context-window

Bridge: to Skills. "We start with the part of the window that you write yourself: the instruction file, and why a procedure does not belong in it."
-->

---
hide: true
---

<!--
Cut slides

Rework of 17 November after author feedback: one line of argument, no promise slide, no "You can now" close, the four moves on one slide, deeper slides on compaction, context rot and caching, then the controls in Claude Code. Each line: outline id or earlier slide, title, why it was cut or where its point went.

Promise slide · After this chapter you can find a failure in the context window. Author decision: no promise slide.
I-39 close · You can now find the cause of an agent failure in its context window. Author decision: no outcome list; the last slide states the point and bridges to Skills.
I-15 · A long context fails in four known ways (Breunig table: poisoning, distraction, confusion, clash). A list of names broke the flow; distraction and confusion are now shown with evidence (context rot, tools, position, near misses). Poisoning and clash: Breunig, https://www.dbreunig.com/2025/06/22/how-contexts-fail-and-how-to-fix-them.html, and Laban et al. (39% drop when a task arrives in pieces), https://arxiv.org/abs/2505.06120.
I-07 · Each step adds tool results, so the window fills during the task (house meter build). The LangChain growth figure makes the same point with a source picture.
I-26, I-27 · Select: keep a reference in the window and load the detail just in time (log meter). Author decision: one slide for the four moves; the example is in the four-moves notes.
I-28, I-29 · Compress: compaction can be undone, summarization cannot (two panels). Replaced by the compaction picture and the "kept and lost" table; Schmid's distinction is in the compaction notes.
I-30, I-31, I-32 · Write: a plan file brings the goal back to the end of the window. Author decision: no slide per move; recitation is in the notes of the position slide.
I-10 · Models use the start and the end of the context better than the middle. Taken back: it is now the position slide of the context rot part.
I-11 · One distracting passage is enough to lower accuracy. Taken back: it is now the near-miss slide.
I-08 · Does a larger window give better answers? No questions to the room; the answer is in the context rot notes.
I-19, I-20, I-23 · Prompt engineering is one part; three questions; right altitude. Notes of the four-moves slide; the altitude figure stays out.
I-24, I-25 · Instruction file and tool definition design. The Skills and MCP chapters cover them.
I-33 · Isolate: three failed pipelines do not fit in one window. The Subagents chapter opens with it.
Moved on 17 November (author feedback): the RAG-MCP slide ("Extra content hurts even when it fits") is now in the Skills chapter, before progressive disclosure. The /context slide is now an extra after the close.
I-35, I-36, I-37 · Mask, don't remove; keep the wrong stuff in; don't get few-shotted (Manus). "Mask, don't remove" is in the cache notes; the other two are about content quality, not the budget.
-->
