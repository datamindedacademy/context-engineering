---
layout: section
class: course-divider
title: "Subagents"
---

<p class="section-index">Day 1</p>

# Subagents

<!--
Owner: Mario. Duration: 1h: 30 min theory, 30 min exercise.

Intro (~9 min): side work fills the main context, and the answer gets written at the end of a full window. Context isolation is the fix. It buys a clean context and costs a handoff, so delegate the side tasks and keep the reasoning chain.

Then three parts, each with its own divider:
1. How subagents work (~7 min): a subagent is a tool call that runs a second agent loop with an empty context. The definition, skill vs subagent.
2. Designing a subagent (~12 min): the brief, the return, heavy inputs, fan-out with per-agent tools and models, where to split.
3. When to delegate (~10 min): subagents are one kind of multi-agent system; it costs tokens, and splitting a chain of dependent steps hurts. Use a workflow when code can fix the steps. Close on the takeaway and on measuring it for your own task.

Talking time is now ~38 min, over the 30 min budget: cuts still to decide (candidates: the tracing tip, "Subagents are one kind of multi-agent system", "Workflow or agent?").

The idea under all three parts: delegate the work, keep the answer.

One running example threads through the whole chapter: an agent asked "what broke last night?" with three failed pipelines.
-->

---
layout: default
title: Three failed pipelines fill the context
---

# Three failed pipelines <span class="dm-accent">fill</span> the context

<p class="sa-ask">"What broke last night?"</p>

<div class="sa-window">
  <div class="sa-seg sa-sys" style="flex: 7">system</div>
  <div class="sa-seg sa-task" style="flex: 4">task</div>
  <div v-click="1" class="sa-seg sa-log" style="flex: 27">orders_daily.log</div>
  <div v-click="2" class="sa-seg sa-log" style="flex: 26">customers.log</div>
  <div v-click="3" class="sa-seg sa-log" style="flex: 25">inventory.log</div>
  <div v-click="4" class="sa-seg sa-answer" style="flex: 4"></div>
  <div class="sa-seg sa-free" style="flex: 7"></div>
</div>
<div class="sa-scale"><span>0</span><span>context window</span><span>full</span></div>

<div v-click="5" class="sa-pointer">
  <div style="flex: 89"></div>
  <div class="sa-pointer-mark" style="flex: 4">▲</div>
  <div style="flex: 7"></div>
</div>
<p v-click="5" class="sa-pointer-label">The answer is written at the end of a nearly full window</p>

<div v-click="4" class="sa-callouts">
  <p><strong>~14,000 lines</strong> of logs read</p>
  <p class="sa-violet"><strong>~10 lines</strong> the summary needs</p>
</div>

<style>
.sa-ask { font-size: 24px; color: #080635; margin: 20px 0 44px; font-style: italic; }
.sa-window { display: flex; height: 90px; border: 2px solid #080635; border-radius: 8px; overflow: hidden; }
.sa-seg { display: flex; align-items: center; justify-content: center; font-size: 15px; white-space: nowrap; overflow: hidden; border-right: 1px solid #fff; }
.sa-sys { background: #080635; color: #fff; }
.sa-task { background: #543edc; color: #fff; }
.sa-log { background: #d9d6e8; color: #4a4560; font-family: ui-monospace, Menlo, monospace; font-size: 14px; }
.sa-answer { background: #543edc; }
.sa-free { background: #fff; }
.sa-scale { display: flex; justify-content: space-between; font-size: 13px; color: #686276; margin-top: 6px; }
.sa-pointer { display: flex; margin-top: -6px; }
.sa-pointer-mark { text-align: center; color: var(--dm-coral); font-size: 22px; line-height: 1; }
.sa-pointer-label { text-align: right; color: var(--dm-coral); font-weight: 600; font-size: 19px; margin: 4px 0 0; }
.sa-callouts { display: flex; justify-content: space-between; margin-top: 30px; font-size: 22px; color: #4a4560; }
.sa-violet { color: #543edc; }
</style>

<!--
~2 min. This is the running example for the whole chapter.

The user asks the agent "what broke last night?". Three pipelines failed. The agent does the right thing: it opens each log and reads it. [click] [click] [click] Each log is thousands of lines of stack traces, retries and noise.

[click] By the time the agent writes its summary, the window is almost full, and what the user needs is about ten lines: which pipeline, which task, why, how bad.

[click] And look where that answer gets written: at the very end of a nearly full window. Link back to the introduction: quality drops as the context fills, so the most important output of the task is produced exactly where the model performs worst. Everything the agent does next (the fix, the follow-up question) also sits on top of those logs.

The answer needs ten lines; the context holds thousands. The problem is not that the agent can't read logs, it is where the reading happens. The question for the rest of the chapter: can we do the reading somewhere else and only keep the result?
-->

---
layout: default
title: Isolate each log in its own context
---

# Isolate each log in its own <span class="dm-accent">context</span>

<p class="sa-label">Main agent</p>
<div class="sa-window">
  <div class="sa-seg sa-sys" style="flex: 7">system</div>
  <div class="sa-seg sa-task" style="flex: 4">task</div>
  <div v-click="2" class="sa-seg sa-verdict" style="flex: 3">✓</div>
  <div v-click="2" class="sa-seg sa-verdict" style="flex: 3">✓</div>
  <div v-click="2" class="sa-seg sa-verdict" style="flex: 3">✓</div>
  <div class="sa-seg sa-free" style="flex: 80">free</div>
</div>

<div v-click="1" class="sa-workers">
  <div v-for="log in ['orders_daily.log', 'customers.log', 'inventory.log']" :key="log">
    <p class="sa-label">Subagent</p>
    <div class="sa-window sa-small">
      <div class="sa-seg sa-task" style="flex: 18">brief</div>
      <div class="sa-seg sa-log" style="flex: 62">{{ log }}</div>
      <div class="sa-seg sa-verdict" style="flex: 12">✓</div>
      <div class="sa-seg sa-free" style="flex: 8"></div>
    </div>
  </div>
</div>

<p v-click="2" class="sa-legend"><span class="sa-dot"></span><span><strong>Context isolation</strong>: the logs stay with the subagents, only the verdicts travel back</span></p>

<style>
.sa-label { font-size: 15px; color: #686276; margin: 0 0 6px; }
.sa-window { display: flex; height: 64px; border: 2px solid #080635; border-radius: 8px; overflow: hidden; }
.sa-small { height: 46px; }
.sa-seg { display: flex; align-items: center; justify-content: center; font-size: 15px; white-space: nowrap; overflow: hidden; border-right: 1px solid #fff; }
.sa-sys { background: #080635; color: #fff; }
.sa-task { background: #543edc; color: #fff; }
.sa-log { background: #d9d6e8; color: #4a4560; font-family: ui-monospace, Menlo, monospace; font-size: 13px; }
.sa-verdict { background: #b3a7f2; color: #080635; font-weight: 700; }
.sa-free { background: #fff; color: #9a95ab; }
.sa-workers { display: grid; grid-template-columns: repeat(3, 1fr); gap: 22px; margin-top: 34px; }
.sa-legend { margin-top: 26px; font-size: 18px; color: #4a4560; display: flex; align-items: center; gap: 10px; }
.sa-dot { display: inline-block; flex: none; width: 18px; height: 18px; border-radius: 4px; background: #b3a7f2; }
.sa-legend strong { color: #543edc; }
</style>

<!--
~2 min. Same task, different shape.

[click] The main agent hands each log to a subagent. Each subagent gets its own context window: a short brief from the main agent, then the log it reads itself. All the noise lands there.

[click] Each subagent sends back one verdict. The main agent's window holds the task and three verdicts, and stays mostly free for the rest of the conversation.

This is context isolation: do a piece of work in a separate context, so that only its result enters the main one. Link back to the introduction if it covered the context-engineering strategies (write, select, compress, isolate): this is "isolate". Subagents are the most common way to do it, and the rest of the chapter is how they work and how to use them well.

Inspired by Anthropic's figure in "Using Claude Code: session management and 1M context": https://claude.com/blog/using-claude-code-session-management-and-1m-context

Bridge: that sounds free. It isn't.
-->

---
layout: default
title: Isolation buys a clean context, and costs a handoff
---

# Isolation buys a clean context, and costs a <span class="dm-accent">handoff</span>

<div class="sa-trade">
  <section class="sa-gain">
    <h2>What you get</h2>
    <div><b>A clean main context</b><span>Only the verdicts come back</span></div>
    <div><b>Parallel work</b><span>Three logs read at the same time</span></div>
    <div><b>A fresh look</b><span>No hunches carried over from the main agent</span></div>
  </section>
  <section v-click class="sa-pay">
    <h2>What you pay</h2>
    <div><b>More tokens</b><span>Each subagent reads its way in from zero</span></div>
    <div><b>A lossy brief</b><span>It knows only what the brief says</span></div>
    <div><b>A thin verdict</b><span>The main agent never sees the work</span></div>
  </section>
</div>

<style>
.sa-trade { display: grid; grid-template-columns: 1fr 1fr; gap: 40px; margin-top: 22px; }
.sa-trade section { border: 2px solid #d9d6e8; border-radius: 14px; padding: 22px 26px; }
.sa-trade .sa-gain { border-color: #543edc; background: #f5f3fc; }
.sa-trade h2 { font-size: 26px; color: #080635; margin: 0 0 8px; }
.sa-gain h2 { color: #543edc; }
.sa-trade section > div { display: flex; flex-direction: column; gap: 2px; padding: 13px 0; border-top: 1px solid #d9d6e8; }
.sa-trade b { font-size: 21px; color: #080635; }
.sa-trade span { font-size: 18px; color: #4a4560; }
</style>

<!--
~2 min. Before we look at how it works: isolation is a trade, and both sides follow from the picture we just saw.

What you get. The main context stays clean, because only the verdicts come back. The three logs are read at the same time instead of one after another. And each subagent looks at its log without the main agent's hunches, so it is less likely to find what the main agent expected to find.

[click] What you pay. Every subagent starts with an empty context, so it has to read its way in: more tokens in total, even though the main context is smaller. The subagent knows only what the brief tells it, so a brief that leaves something out leads to a wrong answer. And the main agent gets the verdict, not the work behind it: if the verdict is thin, it cannot check it.

Parts 2 and 3 come back to each cost: how to write the brief and the verdict, and when the extra tokens are worth it.

Bridge: so isolation is worth it for some pieces of work and not for others. Which ones?
-->

---
layout: default
title: Delegate side tasks, keep the reasoning chain
---

# Delegate side tasks, keep the reasoning <span class="dm-accent">chain</span>

<p class="sa-ask">"Fix <code>orders_daily</code>."</p>

<svg class="sa-chain" viewBox="0 0 868 250" role="img" aria-label="The main agent works through four dependent steps. At some steps, a self-contained side task branches off to a subagent; at one step, three branch off at once.">
  <defs>
    <marker id="sa-chain-arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#080635" /></marker>
  </defs>
  <line x1="20" y1="70" x2="850" y2="70" stroke="#080635" stroke-width="3" marker-end="url(#sa-chain-arr)" />
  <text x="52" y="100" class="sa-main-lbl">main agent</text>
  <g v-click="1">
    <line x1="110" y1="70" x2="110" y2="170" class="sa-branch" />
    <circle cx="110" cy="122" r="12" class="sa-ok" /><text x="110" y="127" class="sa-ok-t">✓</text>
    <rect x="30" y="170" width="160" height="58" rx="10" class="sa-sub" />
    <text x="110" y="196" class="sa-sub-name">diagnose the log</text>
    <text x="110" y="216" class="sa-sub-tag">subagent</text>
  </g>
  <g v-click="2">
    <line x1="330" y1="70" x2="330" y2="170" class="sa-branch" />
    <circle cx="330" cy="122" r="12" class="sa-ok" /><text x="330" y="127" class="sa-ok-t">✓</text>
    <rect x="240" y="170" width="180" height="58" rx="10" class="sa-sub" />
    <text x="330" y="196" class="sa-sub-name">search upstream code</text>
    <text x="330" y="216" class="sa-sub-tag">subagent</text>
  </g>
  <g v-click="3">
    <path d="M600,70 C600,130 490,120 490,170" class="sa-branch" />
    <line x1="600" y1="70" x2="600" y2="170" class="sa-branch" />
    <circle cx="600" cy="122" r="12" class="sa-ok" /><text x="600" y="127" class="sa-ok-t">✓</text>
    <path d="M600,70 C600,130 710,120 710,170" class="sa-branch" />
    <g v-for="(name, i) in ['models', 'dashboards', 'exports']" :key="name">
      <rect :x="440 + i * 110" y="170" width="100" height="58" rx="10" class="sa-sub" />
      <text :x="490 + i * 110" y="196" class="sa-sub-name">{{ name }}</text>
      <text :x="490 + i * 110" y="216" class="sa-sub-tag">subagent</text>
    </g>
  </g>
  <g v-for="(step, i) in ['read the error', 'find the change', 'check the impact', 'write the fix']" :key="step">
    <circle :cx="[110, 330, 600, 790][i]" cy="70" r="15" fill="#080635" />
    <text :x="[110, 330, 600, 790][i]" y="76" class="sa-step-n">{{ i + 1 }}</text>
    <text :x="[110, 330, 600, 790][i]" y="34" class="sa-step">{{ step }}</text>
  </g>
</svg>

<div class="sa-key">
  <p><i class="sa-k-thread"></i><span><b>The chain</b> each step depends on the last: it stays with the main agent</span></p>
  <p v-click="1"><i class="sa-k-branch"></i><span><b>Side tasks</b> need only a brief and send back only a result (✓): they go to subagents</span></p>
</div>

<style>
.sa-ask { font-size: 22px; color: #080635; margin: 0 0 4px; font-style: italic; }
.sa-ask code { font-style: normal; font-size: 19px; }
.sa-chain { width: 100%; height: auto; margin-top: 4px; font-family: 'DM Sans', sans-serif; }
.sa-chain text { text-anchor: middle; }
.sa-step { font-size: 17px; fill: #080635; font-weight: 600; }
.sa-step-n { font-size: 15px; fill: #fff; font-weight: 700; }
.sa-branch { fill: none; stroke: #543edc; stroke-width: 2; stroke-dasharray: 5 4; }
.sa-sub { fill: #fff; stroke: #543edc; stroke-width: 2; }
.sa-sub-name { font-size: 15px; fill: #080635; }
.sa-sub-tag { font-size: 12px; fill: #543edc; }
.sa-main-lbl { font-size: 13px; fill: #686276; }
.sa-ok { fill: #b3a7f2; }
.sa-ok-t { font-size: 14px; fill: #080635; font-weight: 700; }
.sa-key { display: flex; flex-direction: column; gap: 10px; margin-top: 16px; }
.sa-key p { display: flex; align-items: center; gap: 14px; margin: 0; font-size: 18px; color: #4a4560; }
.sa-key b { color: #080635; margin-right: 8px; }
.sa-key i { flex: none; display: inline-block; width: 34px; }
.sa-k-thread { height: 3px; background: #080635; }
.sa-k-branch { height: 0; border-top: 2px dashed #543edc; }
</style>

<!--
~3 min. The question to ask: which pieces of this task are worth a handoff?

Same story, next step: the user now asks the agent to fix orders_daily. The main agent works through a chain: read the error, find the change that caused it, check the impact, write the fix. Each step depends on what the previous one found. That chain stays with the main agent, because each step needs everything learned so far. Handing a step of the chain to a subagent would mean squeezing everything learned so far into a brief, and the brief is where things get lost.

[click] But inside step 1 there is a self-contained piece: diagnosing a 5,000-line log. It needs only a brief, and only the verdict matters. Delegate it; the ✓ is the verdict coming back into the chain.
[click] Step 2: "search the upstream repos for who renamed customer_id". Again self-contained. One subagent, then the main agent continues.
[click] Step 3: checking the impact on models, dashboards and exports are three checks that don't need each other, so they go out at the same time, like the three logs on the previous slides.
Step 4, writing the fix, stays in the main agent: it is the decision the whole chain led to.

The test for a side task: it needs only a brief, and the main agent needs only its result. Part 3 shows what happens when you split the chain itself instead.

Cognition makes the same argument in "Don't build multi-agents" and still accepts subagents that only answer a question: https://cognition.ai/blog/dont-build-multi-agents
Anthropic describes subagents the same way in "Effective context engineering for AI agents": a subagent explores with tens of thousands of tokens and returns a condensed summary. https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents

The other classic side task: a second opinion. A reviewer subagent does not carry the main agent's reasoning, so it does not inherit its blind spots. It can still miss the same thing, so combine it with tests.
-->

---
layout: section
class: course-divider
title: "Subagents · How subagents work"
---

<p class="section-index">Subagents · Part 1 of 3</p>

# How subagents work

<!--
Part 1 of 3, about 7 min: what a subagent is under the hood, how you define one, and how it differs from a skill.

What to remember from this part: a subagent is a tool call that runs a second agent loop in an empty context, and only its final reply comes back.
-->

---
layout: default
title: Under the hood, a subagent is a tool call
---

# Under the hood, a subagent is a <span class="dm-accent">tool call</span>

<div class="sa-hood">
  <section class="sa-tools">
    <h3>Main agent's tools</h3>
    <span>read(path)</span>
    <span>search(query)</span>
    <span class="sa-hl">subagent(brief)</span>
  </section>
  <div class="sa-arrow">→</div>

```text {all|1-2|3-6|7-8}
subagent(brief):
    context = [system prompt, brief]
    repeat:
        reply = model(context)
        if reply calls tools:
            context += tool results
        else:
            return reply
```

</div>

<style>
.sa-hood { display: grid; grid-template-columns: 0.75fr 60px 1.6fr; align-items: center; margin-top: 30px; }
.sa-hood > .slidev-code-wrapper { min-width: 0; }
.sa-hood pre { font-size: 20px !important; line-height: 1.6 !important; padding: 22px 28px !important; }
.sa-tools { border: 2px solid #d9d6e8; border-radius: 12px; padding: 18px; display: flex; flex-direction: column; gap: 10px; }
.sa-tools h3 { font-size: 17px; font-weight: 600; color: #686276; margin: 0 0 4px; }
.sa-tools span { font-family: ui-monospace, Menlo, monospace; font-size: 17px; background: #eeedf3; color: #4a4560; border-radius: 6px; padding: 8px 12px; }
.sa-tools .sa-hl { background: #543edc; color: #fff; font-weight: 600; }
.sa-arrow { font-size: 40px; color: #543edc; text-align: center; }
</style>

<!--
~3 min. For everyone who will build their own agent: this is the whole mechanism, in pseudo-code.

Left: to the main agent, a subagent is one more tool in its list. It calls it like it calls read or search, with one argument: the brief.

[click] Behind that tool, a new context starts. It holds the subagent's own system prompt and the brief: none of the main conversation.

[click] Then it runs the same agent loop as in the introduction: call the model, run the tools it asks for, add the results to its own context, repeat. All the log reading happens here.

[click] When the model answers without calling a tool, that reply is the only thing that goes back to the main agent. The subagent's context, with every tool result in it, is thrown away.

That is context isolation in eight lines. Claude Code, the Claude Agent SDK, OpenAI's Agents SDK and most frameworks implement this shape, with extras such as parallel calls and tracing. In Claude Code the tool is called Agent (older versions: Task).
-->

---
layout: default
title: Define a reusable subagent once
---

# Define a reusable subagent <span class="dm-accent">once</span>

<div class="sa-def">
<div class="sa-file">
<p class="sa-path">In Claude Code: <code>.claude/agents/dbt-reviewer.md</code></p>

```md
---
name: dbt-reviewer
description: Reviews a proposed change to the dbt
  project for silent data loss and definition drift.
  Use when a diff touches dbt/models. Returns a
  verdict and a list of defects with evidence.
tools: Read, Grep, Glob
model: inherit
---

You review changes to the dbt project. You look
for the two ways a change here has hurt us
before, both of which leave every test green.
...
```

</div>
<div class="sa-map">
  <h3>What every harness needs</h3>
  <p><span>description</span> when the main agent delegates</p>
  <p><span>tools</span> what it can do</p>
  <p><span>model</span> what it runs on</p>
  <p><span>body</span> its system prompt</p>
</div>

</div>

<style>
.sa-def { display: grid; grid-template-columns: 1.35fr 1fr; gap: 36px; align-items: center; }
.sa-def > div { min-width: 0; }
.sa-def pre { font-size: 15px !important; line-height: 1.55 !important; }
.sa-path { font-size: 15px; color: #686276; margin: 0 0 8px; }
.sa-path code { font-size: 14px; }
.sa-map h3 { font-size: 17px; font-weight: 600; color: #686276; margin: 0 0 18px; }
.sa-map p { display: grid; grid-template-columns: 140px 1fr; align-items: baseline; font-size: 21px; color: #4a4560; margin: 0 0 22px; }
.sa-map span { font-family: ui-monospace, Menlo, monospace; font-size: 17px; color: #543edc; font-weight: 600; }
</style>

<!--
~2 min. So far the main agent wrote the brief on the fly. When you delegate the same kind of work again and again, you define the subagent once.

What a definition holds is the same in every harness: a description, a tool list, a model and a system prompt. In your own harness that can be a dict or a config object you register as one more tool; the Claude Agent SDK and OpenAI's Agents SDK take it as code. Claude Code reads it from a markdown file in .claude/agents/, which is the example on the left because it is the easiest to read.

A different example on purpose: a code reviewer is the other classic subagent. It reads the diff in a fresh context, without the reasoning of the agent that wrote the change.

Map it back to the template: the description is what the main agent reads to decide when to delegate, so it says what it reviews, when to use it and what comes back. Tools and model are the subagent's own tools and model; read-only here, and "inherit" means the same model as the main agent. The body is its system prompt.

It looks a lot like a SKILL.md. That raises the obvious question: when is it a skill and when is it a subagent? Next slide.

From the DEME workshop, exercise 2 (Ege, Jan): https://github.com/datamindedacademy/demegroup-ai-workshop
Docs: https://code.claude.com/docs/en/sub-agents
-->

---
layout: default
title: Skill or subagent?
---

# Skill or <span class="dm-accent">subagent</span>?

<div class="sa-vs">
  <section>
    <h2>Skill</h2>
    <div class="sa-window">
      <div class="sa-seg sa-sys" style="flex: 14">system</div>
      <div class="sa-seg sa-task" style="flex: 10">task</div>
      <div class="sa-seg sa-skill" style="flex: 22">SKILL.md</div>
      <div class="sa-seg sa-log" style="flex: 30">work</div>
      <div class="sa-seg sa-free" style="flex: 24"></div>
    </div>
    <div class="sa-spacer"></div>
    <p>Instructions load into <strong>this</strong> context</p>
  </section>
  <section>
    <h2>Subagent</h2>
    <div class="sa-window">
      <div class="sa-seg sa-sys" style="flex: 14">system</div>
      <div class="sa-seg sa-task" style="flex: 10">task</div>
      <div class="sa-seg sa-verdict" style="flex: 8">✓</div>
      <div class="sa-seg sa-free" style="flex: 68"></div>
    </div>
    <div class="sa-sub">
      <span class="sa-up">↑</span>
      <div class="sa-window sa-small">
        <div class="sa-seg sa-task" style="flex: 18">brief</div>
        <div class="sa-seg sa-log" style="flex: 62">work</div>
        <div class="sa-seg sa-verdict" style="flex: 12">✓</div>
        <div class="sa-seg sa-free" style="flex: 8"></div>
      </div>
    </div>
    <p>Work runs in <strong>another</strong> context</p>
  </section>
</div>

<p v-click class="sa-bottom">A skill can dispatch subagents.</p>

<style>
.sa-vs { display: grid; grid-template-columns: 1fr 1fr; gap: 56px; margin-top: 18px; }
.sa-vs h2 { color: #543edc; font-size: 28px; margin: 0 0 18px; }
.sa-vs p { font-size: 22px; margin: 22px 0 0; color: #080635; }
.sa-window { display: flex; height: 56px; border: 2px solid #080635; border-radius: 8px; overflow: hidden; }
.sa-small { height: 40px; flex: 1; }
.sa-seg { display: flex; align-items: center; justify-content: center; font-size: 15px; white-space: nowrap; overflow: hidden; border-right: 1px solid #fff; }
.sa-sys { background: #080635; color: #fff; }
.sa-task { background: #543edc; color: #fff; }
.sa-skill { background: #cacdf9; color: #080635; font-family: ui-monospace, Menlo, monospace; font-size: 14px; font-weight: 700; }
.sa-log { background: #d9d6e8; color: #4a4560; }
.sa-verdict { background: #b3a7f2; color: #080635; font-weight: 700; }
.sa-free { background: #fff; }
.sa-spacer { height: 54px; }
.sa-sub { display: flex; align-items: center; gap: 10px; margin-top: 14px; padding-left: 60px; }
.sa-up { font-size: 26px; color: #543edc; }
.sa-bottom { margin-top: 44px; font-size: 24px; color: #543edc; text-align: center; }
</style>

<!--
~2 min. Connect to the Skills chapter, using the same context bars as before.

Left: a skill changes what the current agent knows. Its instructions load into this context, and all the work that follows happens there too, with the user in the loop.
Right: a subagent changes where the work happens. The work runs in another context and only the result comes back.

Rule of thumb: if the user needs to follow along and steer each step, use a skill. If the user only needs the outcome, use a subagent.

[click] They combine. Our triage example will be a skill (the procedure: find the failures, delegate, summarise) that dispatches subagents (one per log). In Claude Code a skill can also run itself in a forked subagent context with `context: fork`.
-->

---
layout: section
class: course-divider
title: "Subagents · Designing a subagent"
---

<p class="section-index">Subagents · Part 2 of 3</p>

# Designing a subagent

<!--
Part 2 of 3, about 12 min: the boundary between main agent and subagent. What goes in, what comes back, how to fan out and where to split.

What to remember from this part: the brief carries everything the subagent needs, the return carries only what the main agent needs, and each subagent gets the tools and model its job requires.
-->

---
layout: default
title: It knows only what you send it
---

# It knows only what you <span class="dm-accent">send</span> it

<div class="sa-send">
  <section class="sa-ctx">
    <h3>Main agent's context</h3>
    <span>the user's question</span>
    <span>the conversation so far</span>
    <span>the list of failed pipelines</span>
    <span>its own hunches</span>
    <p>stays behind</p>
  </section>
  <div class="sa-cross">→</div>
  <section class="sa-card">
    <h3>All the subagent knows</h3>
    <p v-click="1" class="sa-group">Sent by the main agent, every call</p>
    <div v-click="1"><b>Task</b><span>Find why <code>orders_daily</code> failed last night</span></div>
    <div v-click="2"><b>Input</b><span><code>logs/orders_daily.log</code>, read it yourself</span></div>
    <p v-click="3" class="sa-group">Set once, in the definition</p>
    <div v-click="3"><b>Limits</b><span>Read only, change nothing</span></div>
    <div v-click="4"><b>Return</b><span>A JSON verdict</span></div>
  </section>
</div>

<style>
.sa-send { display: grid; grid-template-columns: 0.8fr 60px 1.25fr; align-items: center; margin-top: 6px; }
.sa-send h3 { font-size: 17px; font-weight: 600; margin: 0 0 14px; }
.sa-ctx { border: 2px dashed #b9b5c9; border-radius: 12px; padding: 18px; display: flex; flex-direction: column; gap: 8px; }
.sa-ctx h3 { color: #686276; }
.sa-ctx span { background: #eeedf3; color: #8a85a0; border-radius: 6px; padding: 7px 12px; font-size: 16px; }
.sa-ctx p { margin: 6px 0 0; font-size: 15px; color: #8a85a0; text-align: center; }
.sa-cross { font-size: 40px; color: #543edc; text-align: center; }
.sa-card { border: 2px solid #543edc; border-radius: 12px; padding: 18px 22px; background: #fff; box-shadow: 0 6px 18px rgba(84, 62, 220, .12); }
.sa-card h3 { color: #543edc; }
.sa-card > div { display: grid; grid-template-columns: 80px 1fr; align-items: baseline; padding: 11px 0; border-top: 1px solid #ece9f8; font-size: 19px; color: #080635; }
.sa-card b { color: #543edc; font-size: 16px; text-transform: uppercase; letter-spacing: .04em; }
.sa-card code { font-size: 16px; }
.sa-card .sa-group { margin: 10px 0 0; padding: 6px 0 2px; font-size: 13px; font-weight: 600; color: #686276; text-transform: uppercase; letter-spacing: .05em; }
</style>

<!--
~3 min. Back to the template: the subagent's context starts with only the brief and its own definition. The isolation that protects the main agent also means the subagent knows nothing about the conversation, so these carry everything it needs.

Two authors fill this card. The main agent writes the part that changes per call. You write the part that stays the same, once, in the definition.

[click] Sent every call. Task: one bounded question.
[click] Input: point at the original data. The subagent reads it itself. The most common mistake: the main agent summarises the log in the brief to "save" the subagent work. A summary written by the main agent can drop the one line that holds the root cause.
[click] Set once in the definition. Limits: what it must not do. The prompt only asks; the tool list in the definition decides what it can actually do.
[click] Return: the exact shape of the answer. That is the next slide.

Design both sides like an interface. The description in the definition tells the main agent when to call the subagent and what to pass it, the same way a skill's description decides when the skill loads. If the main agent keeps sending the wrong input, fix the description.

Phil Schmid puts it as: share context by communicating, don't communicate by sharing context. https://www.philschmid.de/context-engineering-part-2
Example adapted from the DEME workshop (Ege, Jan) and the Agent Skills workshop failure-triage skill.
-->

---
layout: default
title: Only the verdict comes back
---

# Only the <span class="dm-accent">verdict</span> comes back

<div class="sa-return">
  <div class="sa-raw">
    <p>2026-11-11 02:14:07 INFO  start load_orders</p>
    <p>2026-11-11 02:14:09 WARN  retry 1/3 ...</p>
    <p>2026-11-11 02:14:31 WARN  retry 2/3 ...</p>
    <p>Traceback (most recent call last):</p>
    <p>  File "load.py", line 88, in merge</p>
    <p>KeyError: 'customer_id'</p>
    <p>2026-11-11 02:15:02 ERROR task failed</p>
    <p>...</p>
    <strong>4,812 lines read</strong>
  </div>
  <div class="sa-arrow">→</div>

```json
{
  "dag": "orders_daily",
  "failed_task": "load_orders",
  "root_cause": "customer_id renamed upstream",
  "evidence": "line 3911: KeyError 'customer_id'",
  "severity": "high"
}
```

</div>

<p class="sa-tip">Ask for evidence, so the main agent can check the claim.</p>

<style>
.sa-return { display: grid; grid-template-columns: 0.85fr 50px 1.3fr; align-items: center; gap: 8px; margin-top: 4px; }
.sa-return > div, .sa-return > .slidev-code-wrapper { min-width: 0; }
.sa-raw { background: #eeedf3; border-radius: 8px; padding: 14px 18px; font-family: ui-monospace, Menlo, monospace; color: #8a85a0; }
.sa-raw p { font-size: 12px; margin: 0 0 4px; white-space: nowrap; overflow: hidden; }
.sa-raw strong { display: block; margin-top: 10px; font-family: 'DM Sans', sans-serif; font-size: 17px; color: #4a4560; }
.sa-arrow { font-size: 40px; color: #543edc; text-align: center; }
.sa-return pre { font-size: 14px !important; line-height: 1.6 !important; }
.sa-tip { margin-top: 30px; font-size: 21px; color: #543edc; }
</style>

<!--
~2 min. The other side of the boundary: the final reply is the only thing that crosses back, so design it. The subagent read almost 5,000 lines. The main agent gets six.

Define the return as precisely as you would an API response: fields, types, what "severity" means. A structured return is easy to merge across several subagents and easy to check.

Include evidence: a log line, a file and line number. The main agent and you can verify it instead of trusting a summary. A good addition: "what you could not verify".

When the findings are too long for a verdict, have the subagent write them to a file and return the path plus a short summary. The main agent reads the file only if it needs to, and so can a later subagent.
-->

---
layout: default
title: Keep heavy inputs out of the main context
---

# Keep heavy inputs out of the main <span class="dm-accent">context</span>

<div class="sa-prod">
  <div class="sa-node sa-user">"What does the Q3 deck say about churn?"</div>
  <div class="sa-arrow">→</div>
  <div class="sa-node sa-dark">Main agent<span>text only</span></div>
  <div class="sa-arrow">⇄</div>
  <div class="sa-zone">
    <div class="sa-node sa-outline">Vision subagent<span>small multimodal model</span></div>
    <div class="sa-imgs"><div class="i-mdi-image-outline" /><div class="i-mdi-image-outline" /><div class="i-mdi-image-outline" /></div>
    <p>Images stay here</p>
  </div>
</div>

<p class="sa-tip">In production, trace every subagent: its brief, its tool calls, its answer.</p>

<style>
.sa-prod { display: grid; grid-template-columns: 1fr 44px 1fr 44px 1.3fr; align-items: center; margin-top: 24px; }
.sa-node { border-radius: 10px; padding: 16px; text-align: center; font-size: 19px; display: flex; flex-direction: column; gap: 4px; }
.sa-node span { font-size: 14px; opacity: .8; }
.sa-user { background: #e9edff; color: #080635; }
.sa-dark { background: #080635; color: #fff; }
.sa-outline { border: 2px solid #543edc; color: #080635; background: #fff; }
.sa-arrow { font-size: 30px; color: #543edc; text-align: center; }
.sa-zone { border: 2px dashed #b3a7f2; border-radius: 14px; padding: 16px; display: flex; flex-direction: column; align-items: center; gap: 10px; }
.sa-imgs { display: flex; gap: 10px; font-size: 34px; color: #686276; }
.sa-zone p { margin: 0; font-size: 15px; color: #543edc; }
.sa-tip { margin-top: 40px; font-size: 21px; color: #543edc; }
</style>

<!--
~2 min. The verdict slide was logs in, short text out. The same boundary works for any heavy input, also outside a coding agent. Example: an assistant that answers questions about internal documents, many of them slide decks.

Images are expensive and noisy in a context window. So the main agent never sees them. When it needs a slide, it delegates to a subagent on a smaller multimodal model, which looks at the images and returns a text description with slide references. Same pattern as the logs: heavy input in, short text out. The same works for PDFs, audio transcripts or large query results.

Two production lessons:
- One user message can turn into many model calls. Load test with that in mind.
- You cannot debug what you cannot see. Trace each subagent's brief, tool calls and answer with an observability tool such as Phoenix or Langfuse. In Claude Code, Ctrl+O shows the same thing.

Bridge: the vision subagent runs on a different model than the main agent. Picking tools and model per agent is the next slide.
-->

---
layout: default
title: Fan out, then let the main agent connect the dots
---

# Fan out, then let the main agent connect the <span class="dm-accent">dots</span>

<svg class="sa-flow" viewBox="0 0 868 262" role="img" aria-label="The main agent sends a brief to three subagents in parallel, each returns a verdict, and the main agent combines them.">
  <defs>
    <marker id="sa-arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#543edc" /></marker>
  </defs>
  <g fill="none" stroke="#543edc" stroke-width="2" marker-end="url(#sa-arr)">
    <path d="M172,131 C236,131 236,40 296,40" />
    <path d="M172,131 L296,131" />
    <path d="M172,131 C236,131 236,222 296,222" />
    <path d="M532,40 C594,40 594,131 656,131" />
    <path d="M532,131 L656,131" />
    <path d="M532,222 C594,222 594,131 656,131" />
  </g>
  <text x="234" y="22" class="sa-edge">brief</text>
  <text x="594" y="22" class="sa-edge">verdict</text>
  <rect x="0" y="91" width="172" height="80" rx="10" fill="#080635" />
  <text x="86" y="126" class="sa-node">Main agent</text>
  <text x="86" y="151" class="sa-node-sub">large model · splits</text>
  <g v-for="(dag, i) in ['orders_daily', 'customers', 'inventory']" :key="dag">
    <rect x="298" :y="8 + i * 91" width="234" height="64" rx="10" fill="#fff" stroke="#543edc" stroke-width="2" />
    <text x="415" :y="35 + i * 91" class="sa-worker">{{ dag }}</text>
    <text x="415" :y="57 + i * 91" class="sa-worker-sub">small model · read-only</text>
  </g>
  <rect x="658" y="91" width="172" height="80" rx="10" fill="#080635" />
  <text x="744" y="126" class="sa-node">Main agent</text>
  <text x="744" y="151" class="sa-node-sub">large model · combines</text>
</svg>

<div v-click class="sa-insight">2 of 3 failures share one cause: <code>customer_id</code> renamed upstream</div>

<style>
.sa-flow { width: 100%; height: auto; margin-top: 4px; font-family: 'DM Sans', sans-serif; }
.sa-flow text { text-anchor: middle; }
.sa-edge { font-size: 15px; fill: #686276; }
.sa-node { font-size: 20px; font-weight: 600; fill: #fff; }
.sa-node-sub { font-size: 13px; fill: #c8beff; }
.sa-worker { font-size: 17px; font-weight: 700; fill: #080635; font-family: ui-monospace, Menlo, monospace; }
.sa-worker-sub { font-size: 13px; fill: #543edc; }
.sa-insight { margin: 22px auto 0; width: fit-content; background: #f5f3fc; border-left: 4px solid #543edc; padding: 12px 22px; font-size: 21px; color: #080635; }
</style>

<!--
~3 min. Because each subagent runs its own loop, you choose its tools and its model per agent, and several can run at once.

Tools: the workers only read. That limit is enforced by the harness, not by asking nicely in the prompt.
Model: as with the vision subagent, each worker gets the model its job needs. The workers do narrow reading work, so a small, cheap model is enough. The main agent plans and synthesises, so it gets the strongest model. A common setup: Opus for the main conversation, Haiku or Sonnet for subagents. Uber reports that defaulting subagents to a cheaper model was one of their most effective levers on token cost: https://www.uber.com/us/en/blog/efficient-software-factory
Parallel: the three diagnoses do not depend on each other, so the main agent starts all three at once (in Claude Code: several Agent calls in one message).

[click] And the payoff that no single subagent could produce: two of the three failures have the same root cause. Only the main agent sees all three verdicts, so only it can connect them. That is what the synthesis step is for.

This is fan-out and synthesise, one of six workflow patterns in Anthropic's "A harness for every task": https://claude.com/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code

Bridge: we split per pipeline. Why that split, and not another?
-->

---
layout: default
title: Split where each piece stands on its own
---

# Split where each piece stands on its <span class="dm-accent">own</span>

<div class="sa-cuts">
  <div v-click="1" class="sa-cut">
    <div class="sa-viz"><div class="sa-ag sa-wide"><span>orders_daily</span><span>customers</span><span>inventory</span></div></div>
    <div class="sa-txt"><h3>One subagent, all logs</h3><p><em>✗</em>Its context fills up, like the main agent's did</p></div>
  </div>
  <div v-click="2" class="sa-cut sa-good">
    <div class="sa-viz"><div v-for="log in ['orders_daily', 'customers', 'inventory']" :key="log" class="sa-ag"><span>{{ log }}</span></div></div>
    <div class="sa-txt"><h3>One per pipeline</h3><p><em>✓</em>Each verdict stands alone, and they can be compared</p></div>
  </div>
  <div v-click="3" class="sa-cut">
    <div class="sa-viz"><div v-for="n in 10" :key="n" class="sa-ag sa-tiny"><i></i></div></div>
    <div class="sa-txt"><h3>One per 500 log lines</h3><p><em>✗</em>The error and the retries before it end up apart</p></div>
  </div>
</div>

<p v-click="4" class="sa-tip">Keep together what must be read together.</p>

<style>
.sa-cuts { display: flex; flex-direction: column; gap: 14px; margin-top: 18px; }
.sa-cut { display: grid; grid-template-columns: 1fr 360px; gap: 28px; align-items: center; padding: 12px 20px; border: 2px solid #d9d6e8; border-radius: 12px; }
.sa-cut.sa-good { border-color: #543edc; background: #f5f3fc; }
.sa-cut h3 { font-size: 19px; font-weight: 600; color: #080635; margin: 0 0 4px; }
.sa-good h3 { color: #543edc; }
.sa-viz { display: flex; gap: 8px; min-width: 0; }
.sa-ag { display: flex; gap: 6px; padding: 7px; border: 2px solid #543edc; border-radius: 8px; background: #fff; }
.sa-ag span { font-family: ui-monospace, Menlo, monospace; font-size: 13px; color: #4a4560; background: #d9d6e8; border-radius: 4px; padding: 5px 7px; white-space: nowrap; }
.sa-tiny { padding: 5px; }
.sa-tiny i { display: block; width: 12px; height: 22px; background: #d9d6e8; border-radius: 3px; }
.sa-cut p { margin: 0; font-size: 17px; color: #4a4560; line-height: 1.35; display: flex; gap: 10px; }
.sa-cut em { font-style: normal; font-weight: 700; color: #686276; }
.sa-good em { color: #543edc; }
.sa-tip { margin-top: 22px; font-size: 21px; color: #543edc; }
</style>

<!--
~2 min. Where you cut the task is a design decision, and it is yours. Three ways to split the same triage.

[click] Too coarse: one subagent reads all three logs. The main context stays clean, but the subagent's own context fills up exactly like the main agent's did on the first slide, and the logs are read one after another.

[click] Per pipeline, what we did: each log is a complete story, so each subagent can judge its failure alone. The verdicts have the same shape, so the main agent can put them side by side, which is how it spotted the shared customer_id cause.

[click] Too fine: cut orders_daily into ten pieces of 500 lines. The KeyError sits in one piece, the retries that show what went wrong before it sit in another. No subagent sees the whole failure, and the main agent gets ten half-verdicts it cannot judge either.

[click] The rule: keep together what must be read together, and cut where each piece can be judged alone.

The same choice shows up in any task. Writing a slide deck with subagents: one per slide gives you slides that don't tell one story; one per section keeps the story inside each piece and leaves the main agent to connect the sections.

Bridge: we now know how to design one subagent and a fan-out. Part 3: when is it worth it?
-->

---
layout: section
class: course-divider
title: "Subagents · When to delegate"
---

<p class="section-index">Subagents · Part 3 of 3</p>

# When to delegate

<!--
Part 3 of 3, about 10 min: where subagents sit among multi-agent systems, what they cost, when they help and when they hurt.

What to remember from this part: split independent parts, not a chain of dependent steps; use a workflow when code can fix the steps; and measure it on your own task.
-->

---
layout: default
title: Subagents are one kind of multi-agent system
---

# Subagents are one kind of <span class="dm-accent">multi-agent</span> system

<p class="sa-def-line">A <strong>multi-agent system</strong>: several agents, each with its own context, working on one task.</p>

<svg class="sa-topo" viewBox="0 0 868 150" role="img" aria-label="Four multi-agent topologies: independent, centralized, decentralized and hybrid.">
  <rect x="226" y="0" width="198" height="150" rx="12" fill="#f5f3fc" />
  <g stroke="#9a95ab" stroke-width="2">
    <line x1="45" y1="35" x2="100" y2="118" /><line x1="100" y1="35" x2="100" y2="118" /><line x1="155" y1="35" x2="100" y2="118" />
  </g>
  <rect x="80" y="106" width="40" height="26" rx="5" fill="#d9d6e8" />
  <g fill="#fff" stroke="#543edc" stroke-width="2.5">
    <circle cx="45" cy="35" r="14" /><circle cx="100" cy="35" r="14" /><circle cx="155" cy="35" r="14" />
  </g>
  <g stroke="#543edc" stroke-width="2">
    <line x1="325" y1="35" x2="270" y2="118" /><line x1="325" y1="35" x2="325" y2="118" /><line x1="325" y1="35" x2="380" y2="118" />
  </g>
  <circle cx="325" cy="35" r="17" fill="#080635" />
  <g fill="#fff" stroke="#543edc" stroke-width="2.5">
    <circle cx="270" cy="118" r="14" /><circle cx="325" cy="118" r="14" /><circle cx="380" cy="118" r="14" />
  </g>
  <g stroke="#9a95ab" stroke-width="2">
    <line x1="500" y1="38" x2="590" y2="38" /><line x1="500" y1="118" x2="590" y2="118" /><line x1="500" y1="38" x2="500" y2="118" />
    <line x1="590" y1="38" x2="590" y2="118" /><line x1="500" y1="38" x2="590" y2="118" /><line x1="590" y1="38" x2="500" y2="118" />
  </g>
  <g fill="#fff" stroke="#543edc" stroke-width="2.5">
    <circle cx="500" cy="38" r="14" /><circle cx="590" cy="38" r="14" /><circle cx="500" cy="118" r="14" /><circle cx="590" cy="118" r="14" />
  </g>
  <g stroke="#9a95ab" stroke-width="2">
    <line x1="767" y1="35" x2="712" y2="118" /><line x1="767" y1="35" x2="767" y2="118" /><line x1="767" y1="35" x2="822" y2="118" />
  </g>
  <g stroke="#9a95ab" stroke-width="2" stroke-dasharray="4 4">
    <line x1="712" y1="118" x2="767" y2="118" /><line x1="767" y1="118" x2="822" y2="118" />
  </g>
  <circle cx="767" cy="35" r="17" fill="#080635" />
  <g fill="#fff" stroke="#543edc" stroke-width="2.5">
    <circle cx="712" cy="118" r="14" /><circle cx="767" cy="118" r="14" /><circle cx="822" cy="118" r="14" />
  </g>
</svg>

<div class="sa-topo-labels">
  <div><h3>Independent</h3><p>Parallel, no lead, outputs merged</p></div>
  <div class="sa-on"><h3>Centralized</h3><p>A lead splits and combines</p></div>
  <div><h3>Decentralized</h3><p>Peers talk to each other</p></div>
  <div><h3>Hybrid</h3><p>A lead, plus peer talk</p></div>
</div>

<p class="sa-source">Taxonomy from Google Research, <a href="https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/">Towards a science of scaling agent systems</a></p>

<style>
.sa-def-line { font-size: 21px; color: #080635; margin: 0 0 18px; }
.sa-topo { width: 100%; height: auto; }
.sa-topo-labels { display: grid; grid-template-columns: repeat(4, 1fr); gap: 24px; margin-top: 10px; text-align: center; }
.sa-topo-labels h3 { font-size: 19px; margin: 0 0 4px; color: #4a4560; }
.sa-topo-labels p { font-size: 15px; margin: 0; color: #686276; line-height: 1.35; }
.sa-topo-labels .sa-on h3 { color: #543edc; }
.sa-source { position: absolute; bottom: 52px; left: 56px; font-size: 12px; color: #686276; }
.sa-source a { color: #543edc; text-decoration: underline; }
</style>

<!--
~2 min. Step back and name what we built in Part 2: four agents working on one task.

A multi-agent system is any setup where several agents, each with its own context, work on one task. Google Research uses four shapes, and their benchmark of these shapes comes back two slides from now:

- Independent: agents work in parallel without talking, and their outputs are merged at the end. Simple, but nobody checks anyone: in Google's study this shape amplified errors by 17x.
- Centralized: one orchestrator delegates and combines. This is what subagents are, and what this chapter is about. The main agent is the orchestrator.
- Decentralized: peers message each other directly to share information or reach consensus, for example debate setups or agent-to-agent handoffs.
- Hybrid: an orchestrator, and the workers can also talk to each other, for example agent teams where a lead coordinates teammates that message each other.

Why we focus on centralized: it is the easiest to reason about, debug and control, because every result passes through one place. Start there and move to the others only when you have a reason.

Bridge: more agents means more model calls. What does that cost?
-->

---
layout: default
title: A multi-agent run can cost 15× a chat
---

# A multi-agent run can cost <span class="dm-accent">15×</span> a chat

<div class="sa-bars">
  <div><span>Chat</span><p><i class="sa-bar" style="width: 6%"></i><strong>1×</strong></p></div>
  <div><span>Single agent</span><p><i class="sa-bar" style="width: 24%"></i><strong>~4×</strong></p></div>
  <div><span>Multi-agent</span><p><i class="sa-bar sa-hot" style="width: 88%"></i><strong>~15×</strong></p></div>
</div>

<p class="sa-tip">Delegate when the task is worth that price.</p>

<p class="sa-source">Token usage relative to a chat interaction. Source: Anthropic, <a href="https://www.anthropic.com/engineering/multi-agent-research-system">How we built our multi-agent research system</a>, June 2025</p>

<style>
.sa-bars { display: flex; flex-direction: column; gap: 24px; margin-top: 30px; }
.sa-bars > div { display: grid; grid-template-columns: 150px 1fr; align-items: center; gap: 18px; font-size: 21px; color: #080635; }
.sa-bars p { display: flex; align-items: center; gap: 14px; margin: 0; }
.sa-bar { display: block; height: 40px; background: #b3a7f2; border-radius: 4px; }
.sa-hot { background: #543edc; }
.sa-bars strong { font-size: 24px; color: #543edc; }
.sa-tip { margin-top: 40px; font-size: 21px; color: #543edc; }
.sa-source { position: absolute; bottom: 52px; left: 56px; font-size: 12px; color: #686276; }
.sa-source a { color: #543edc; text-decoration: underline; }
</style>

<!--
~2 min. Now the judgement part. Isolation has a price: every subagent starts empty, so it has to read its way in, and every one of those reads costs tokens.

Anthropic measured this on their own research product: agents use about 4x the tokens of a chat, multi-agent systems about 15x. In return, their multi-agent setup (Opus lead, Sonnet subagents) beat a single Opus agent by 90% on their internal research eval. Research is a task where that trade is worth it.

So the main context gets smaller, but the total bill usually gets bigger. Delegation buys a clean main context and parallelism. It rarely buys a lower cost. And for a small, obvious fix, writing the brief takes longer than doing the work.
-->

---
layout: default
title: Split independent parts, not a chain
---

# Split independent parts, not a <span class="dm-accent">chain</span>

<p class="sa-col-head">Google benchmarks: multi-agent vs one agent</p>

<div class="sa-split">
  <div class="sa-row sa-good">
    <div class="sa-row-label"><h3>Independent parts</h3><p>Each needs nothing from the others</p></div>
    <div class="sa-fan">
      <span class="sa-main">Main agent</span><em>→</em>
      <div class="sa-stack"><span>orders_daily</span><span>customers</span><span>inventory</span></div>
      <em>→</em><span class="sa-main">Main agent</span>
    </div>
    <div v-click="2" class="sa-num"><strong>+57 to +81%</strong><span>financial analysis</span></div>
  </div>
  <div v-click="1" class="sa-row">
    <div class="sa-row-label"><h3>A chain split across agents</h3><p>Each step needs everything before it</p></div>
    <div class="sa-chainrow">
      <template v-for="(step, i) in ['read error', 'find change', 'check impact', 'write fix']" :key="step">
        <span class="sa-link">{{ step }}<small>agent</small></span>
        <em v-if="i < 3">→<small>brief</small></em>
      </template>
    </div>
    <div v-click="2" class="sa-num"><strong>−39 to −70%</strong><span>planning</span></div>
  </div>
</div>

<p class="sa-source">Benchmark results from Google Research, <a href="https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/">Towards a science of scaling agent systems</a></p>

<style>
.sa-col-head { text-align: right; font-size: 14px; color: #686276; margin: 6px 22px 6px 0; }
.sa-split { display: flex; flex-direction: column; gap: 18px; }
.sa-row { display: grid; grid-template-columns: 180px 1fr 150px; gap: 20px; align-items: center; padding: 16px 20px; border: 2px solid #d9d6e8; border-radius: 12px; }
.sa-row.sa-good { border-color: #543edc; background: #f5f3fc; }
.sa-row-label h3 { font-size: 20px; font-weight: 600; color: #080635; margin: 0 0 4px; }
.sa-good .sa-row-label h3 { color: #543edc; }
.sa-row-label p { font-size: 15px; color: #4a4560; margin: 0; line-height: 1.35; }
.sa-fan, .sa-chainrow { display: flex; align-items: center; gap: 8px; min-width: 0; }
.sa-fan em, .sa-chainrow em { font-style: normal; color: #543edc; font-size: 22px; display: flex; flex-direction: column; align-items: center; line-height: 1; }
.sa-chainrow small { font-size: 13px; color: #686276; margin-top: 2px; }
.sa-main { background: #080635; color: #fff; border-radius: 8px; padding: 10px 12px; font-size: 15px; white-space: nowrap; }
.sa-stack { display: flex; flex-direction: column; gap: 6px; }
.sa-stack span { border: 2px solid #543edc; background: #fff; border-radius: 8px; padding: 4px 10px; font-family: ui-monospace, Menlo, monospace; font-size: 13px; color: #080635; }
.sa-link small { display: block; font-size: 13px; color: #543edc; margin-top: 2px; }
.sa-link { flex: 1; text-align: center; border: 2px dashed #b3a7f2; background: #fff; border-radius: 8px; padding: 10px 6px; font-size: 15px; color: #080635; line-height: 1.25; }
.sa-num { text-align: right; display: flex; flex-direction: column; gap: 2px; }
.sa-num strong { font-size: 24px; color: #080635; }
.sa-good .sa-num strong { color: #543edc; }
.sa-num span { font-size: 14px; color: #686276; }
.sa-source { position: absolute; bottom: 52px; left: 56px; font-size: 12px; color: #686276; }
.sa-source a { color: #543edc; text-decoration: underline; }
</style>

<!--
~2 min. Cost is one side. The other is whether splitting helps at all, and that depends on the shape of the work.

Top: independent parts. Our triage. Each log can be diagnosed without knowing anything about the others, so three subagents work at the same time and the main agent merges three verdicts. Nothing is lost at the handoffs, because no part needed anything from another.

[click] Bottom: a chain of steps, the fix from the intro, but now each step runs in its own agent. Every step needs everything the steps before it found, so every arrow is a brief, and every brief drops something. Say the agent that found the change passes on "a column was renamed" but not which one: the next agent checks the impact of the wrong column. The agents spend their effort handing over instead of solving.

[click] Google Research measured this across hundreds of agent configurations. On a financial-analysis benchmark, where the work splits into independent parts, every multi-agent setup beat a single agent, by 57 to 81% relative. On a planning benchmark (PlanCraft), where each step depends on the last, every multi-agent setup did worse, by 39 to 70%.

This is why the intro kept the chain in the main agent and sent out only the side tasks. Subagents are not bad at sequential work: splitting the chain itself across agents is.

Anthropic says the same thing in their research post: tasks where all agents need the same context, or with many dependencies between agents, are not a good fit today, and most coding tasks have fewer truly parallel parts than research.

These are benchmark numbers on two specific tasks, not a forecast for your use case. Paper: https://arxiv.org/abs/2512.08296
Benchmark first shown in the DEME workshop (Ege, Jan).
-->

---
layout: default
title: Workflow or agent?
---

# Workflow or <span class="dm-accent">agent</span>?

<div class="sa-wa">
  <section>
    <h2>Workflow</h2>
    <p class="sa-wa-sub">Your code fixes the steps</p>
    <div class="sa-pills"><span>extract</span><em>→</em><span>validate</span><em>→</em><span>summarise</span></div>
    <p class="sa-wa-ex">Triage as a workflow: a for-loop over the scheduler's failed pipelines, one call per log</p>
    <p class="sa-wa-when">Use it when you know the steps before you start</p>
  </section>
  <section class="sa-wa-agent">
    <h2>Agent</h2>
    <p class="sa-wa-sub">The model picks the steps</p>
    <div class="sa-pills"><span>model</span><em>⇄</em><span>tools</span><em>↺</em></div>
    <p class="sa-wa-ex">Triage as an agent: it decides what to read, what to delegate and when it is done</p>
    <p class="sa-wa-when">Use it when the next step depends on what it finds</p>
  </section>
</div>

<style>
.sa-wa { display: grid; grid-template-columns: 1fr 1fr; gap: 40px; margin-top: 10px; }
.sa-wa section { border: 2px solid #d9d6e8; border-radius: 14px; padding: 22px 26px; display: flex; flex-direction: column; gap: 14px; }
.sa-wa .sa-wa-agent { border-color: #543edc; background: #f5f3fc; }
.sa-wa h2 { font-size: 28px; color: #080635; margin: 0; }
.sa-wa-agent h2 { color: #543edc; }
.sa-wa-sub { font-size: 19px; color: #686276; margin: -8px 0 0; }
.sa-pills { display: flex; align-items: center; gap: 10px; margin: 6px 0; }
.sa-pills span { font-family: ui-monospace, Menlo, monospace; font-size: 16px; background: #fff; border: 2px solid #b3a7f2; color: #080635; border-radius: 8px; padding: 7px 12px; }
.sa-pills em { font-style: normal; font-size: 22px; color: #543edc; }
.sa-wa-ex { font-size: 18px; color: #4a4560; line-height: 1.4; margin: 0; }
.sa-wa-when { font-size: 18px; color: #080635; font-weight: 600; margin: auto 0 0; padding-top: 12px; border-top: 1px solid #d9d6e8; }
</style>

<!--
~2 min. One more choice comes before all of this: do you need an agent at all?

Anthropic's definitions from "Building effective agents": a workflow is LLM calls orchestrated through predefined code paths. An agent is an LLM that directs its own process and tool use. https://www.anthropic.com/engineering/building-effective-agents

Workflow: if the steps are fixed, write them in code. A chain of calls for sequential steps (Anthropic calls it prompt chaining), a for-loop for parallel parts. Each call has its own context, so you get context isolation too, and you design every handoff yourself. Our triage could be a workflow: the scheduler already knows which DAGs failed.

Agent: if the next step depends on what it finds, the model has to decide. That is where subagents come in: the agent keeps the chain and delegates the side tasks it discovers along the way. An open question like "what broke last night, and is it the same thing as last week?" needs that.

Rule of thumb: start with the simplest shape that works. Add an agent where the model really has to decide, and subagents where the agent finds self-contained work.

Bridge: one thing to take home.
-->

---
layout: default
title: Delegate the work, keep the answer
---

# Delegate the work, keep the <span class="dm-accent">answer</span>

<p class="sa-lead">Use a subagent when the main agent needs the result of a piece of work, not the work itself.</p>

<div class="sa-rules">
  <div><b>Delegate</b><span>side tasks that need only a brief and return only a result</span></div>
  <div><b>Keep</b><span>the chain of dependent steps in the main agent</span></div>
  <div><b>Brief</b><span>everything it needs, pointing at the original data</span></div>
  <div><b>Return</b><span>only what the main agent needs, with evidence</span></div>
</div>

<div v-click class="sa-measure">
  <b>Then measure it on your task</b>
  <span>Run the same eval with one agent and with subagents. Compare quality, tokens and time.</span>
</div>

<style>
.sa-lead { font-size: 20px; color: #080635; margin: 0; font-weight: 600; }
.sa-rules { display: flex; flex-direction: column; margin-top: 14px; }
.sa-rules > div { display: grid; grid-template-columns: 130px 1fr; align-items: baseline; padding: 9px 0; border-top: 1px solid #ece9f8; font-size: 20px; color: #080635; }
.sa-rules > div:first-child { border-top: none; }
.sa-rules b { color: #543edc; font-size: 17px; text-transform: uppercase; letter-spacing: .04em; }
.sa-measure { margin-top: 18px; background: #f5f3fc; border-left: 4px solid #543edc; padding: 10px 22px; display: flex; flex-direction: column; gap: 4px; }
.sa-measure b { font-size: 21px; color: #543edc; }
.sa-measure span { font-size: 19px; color: #080635; }
</style>

<!--
~2 min. The one thing to remember: delegate the work, keep the answer. Use a subagent when the main thread needs the result of a piece of work, not the work itself.

Delegate the side tasks; keep the chain of dependent steps with the main agent. Then design the boundary: a brief with everything the subagent needs, a return with only what the main agent needs, with evidence it can check.

[click] And none of this is a law. The numbers in this chapter come from other people's tasks. Whether subagents pay off for yours is an empirical question: build an eval for your task, run it with one agent and with subagents, and compare answer quality, token cost and time. Keep the subagents only if they win on what you care about.

Bridge to the exercise: you will build exactly the triage from this chapter.
-->
