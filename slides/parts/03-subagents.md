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

Visual style: the Introduction's (styles/introduction.css, introduction/patterns.md), with the HTML helpers in styles/subagents-mcp.css. The context window is the Introduction's vertical frame that fills from the floor up.
-->

---
layout: default
title: Three failed pipelines fill the context
label: 'Subagents'
class: sm
clicks: 5
---

# Three failed pipelines fill the context

<svg class="dg" viewBox="0 0 868 380">
  <text x="160" y="118" text-anchor="middle" class="dg-serif" style="font-size:24px">“What broke last night?”</text>
  <IxGlyph kind="agent" :x="160" :y="200" :s="2.6" />
  <text x="160" y="260" text-anchor="middle" class="dg-b">agent</text>
  <path d="M200 200 H316" class="dg-line g dash"/>
  <text x="435" y="20" text-anchor="middle" class="dg-cap">CONTEXT WINDOW</text>
  <rect x="330" y="30" width="210" height="310" rx="12" class="dg-window"/>
  <g class="dg-slab"><rect x="342" y="306" width="186" height="26" rx="5"/><text x="435" y="324" text-anchor="middle">instructions</text><rect x="342" y="276" width="186" height="26" rx="5"/><text x="435" y="294" text-anchor="middle">tool list</text></g>
  <g class="dg-slab-s"><rect x="342" y="250" width="186" height="22" rx="5"/><text x="435" y="266" text-anchor="middle">question</text></g>
  <g v-click="1"><g :class="$clicks === 1 ? 'dg-slab-v' : 'dg-slab-s'" :style="{ transform: $clicks >= 1 ? 'none' : 'translateY(-36px)', transition: 'transform 0.5s ease-out' }"><rect x="342" y="186" width="186" height="60" rx="5"/><text x="435" y="221" text-anchor="middle" style="font-family:ui-monospace,Menlo,monospace;font-size:14px">orders_daily.log</text></g></g>
  <g v-click="2"><g :class="$clicks === 2 ? 'dg-slab-v' : 'dg-slab-s'" :style="{ transform: $clicks >= 2 ? 'none' : 'translateY(-36px)', transition: 'transform 0.5s ease-out' }"><rect x="342" y="122" width="186" height="60" rx="5"/><text x="435" y="157" text-anchor="middle" style="font-family:ui-monospace,Menlo,monospace;font-size:14px">customers.log</text></g></g>
  <g v-click="3"><g :class="$clicks === 3 ? 'dg-slab-v' : 'dg-slab-s'" :style="{ transform: $clicks >= 3 ? 'none' : 'translateY(-36px)', transition: 'transform 0.5s ease-out' }"><rect x="342" y="58" width="186" height="60" rx="5"/><text x="435" y="93" text-anchor="middle" style="font-family:ui-monospace,Menlo,monospace;font-size:14px">inventory.log</text></g></g>
  <g v-click="4">
    <g class="dg-slab-v" :style="{ transform: $clicks >= 4 ? 'none' : 'translateY(-24px)', transition: 'transform 0.5s ease-out' }"><rect x="342" y="40" width="186" height="14" rx="4"/></g>
    <path d="M556 58 h8 V246 h-8" class="dg-line g"/>
    <text x="580" y="146" class="dg-b" style="font-size:17px">~14,000 lines</text>
    <text x="580" y="168" class="dg-note">of logs read</text>
    <path d="M534 47 H566" class="dg-line v"/>
    <text x="580" y="44" class="dg-b dg-violet" style="font-size:17px">~10 lines</text>
    <text x="580" y="66" class="dg-note">the summary needs</text>
  </g>
  <g v-click="5">
    <path d="M342 30 H528" :style="{ stroke: '#fc6b51', strokeWidth: 4, strokeLinecap: 'round', strokeDasharray: 186, strokeDashoffset: $clicks >= 5 ? 0 : 186, transition: 'stroke-dashoffset 0.7s ease-out' }"/>
    <text x="312" y="44" text-anchor="end" class="dg-b" style="font-size:17px;fill:#c2412a">written at the end</text>
    <text x="312" y="66" text-anchor="end" class="dg-note">of a nearly full window</text>
  </g>
</svg>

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
label: 'Subagents'
class: sm
clicks: 2
---

# Isolate each log in its own context

<svg class="dg" viewBox="0 0 868 330">
  <defs>
    <marker id="arr-s02" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
    <marker id="arrv-s02" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
  </defs>
  <IxGlyph kind="agent" :x="135" :y="22" :s="1.4" />
  <rect x="40" y="44" width="190" height="262" rx="12" class="dg-window"/>
  <g class="dg-slab"><rect x="52" y="272" width="166" height="26" rx="5"/><text x="135" y="290" text-anchor="middle">instructions</text><rect x="52" y="242" width="166" height="26" rx="5"/><text x="135" y="260" text-anchor="middle">tool list</text></g>
  <g class="dg-slab-s"><rect x="52" y="216" width="166" height="22" rx="5"/><text x="135" y="232" text-anchor="middle">question</text></g>
  <text x="135" y="326" text-anchor="middle" class="dg-cap">MAIN AGENT</text>
  <g v-click="1">
    <path d="M232 140 H380" class="dg-line" marker-end="url(#arr-s02)"/>
    <text x="306" y="128" text-anchor="middle">a brief each</text>
    <rect x="392" y="40" width="468" height="268" rx="16" class="dg-frame"/>
    <text x="392" y="28" class="dg-cap">SUBAGENTS</text>
    <text x="488" y="28" class="dg-note">one per log</text>
    <g v-for="(log, i) in ['orders_daily', 'customers', 'inventory']" :key="log">
      <IxGlyph kind="agent" :x="477 + i * 150" :y="66" :s="1.1" />
      <rect :x="410 + i * 150" y="86" width="134" height="206" rx="10" class="dg-window"/>
      <g :class="$clicks === 1 ? 'dg-slab-v' : 'dg-slab-s'" :style="{ transform: $clicks >= 1 ? 'none' : `translate(${-342 - i * 150}px, -46px)`, transition: `transform 0.8s ease-in-out ${0.15 * i}s` }"><rect :x="420 + i * 150" y="262" width="114" height="22" rx="5"/><text :x="477 + i * 150" y="277.5" text-anchor="middle" style="font-size:13px">brief</text></g>
      <g class="dg-slab-s"><rect :x="420 + i * 150" y="168" width="114" height="90" rx="5"/><text :x="477 + i * 150" y="210" text-anchor="middle" style="font-family:ui-monospace,Menlo,monospace;font-size:13px">{{ log }}</text><text :x="477 + i * 150" y="230" text-anchor="middle" style="font-size:13px">log</text></g>
    </g>
  </g>
  <g v-click="2">
    <g v-for="i in 3" :key="i" class="dg-slab-v"><rect :x="420 + (i - 1) * 150" y="146" width="114" height="18" rx="4"/><text :x="477 + (i - 1) * 150" y="159.5" text-anchor="middle" style="font-size:13px">verdict</text></g>
    <g v-for="(y, i) in [194, 174, 154]" :key="y" class="dg-slab-v" :style="{ transform: $clicks >= 2 ? 'none' : `translate(${342 + i * 150}px, ${146 - y}px)`, transition: `transform 0.9s ease-in-out ${0.35 + 0.12 * i}s` }"><rect x="52" :y="y" width="166" height="18" rx="4"/><text x="135" :y="y + 13.5" text-anchor="middle" style="font-size:13px">verdict</text></g>
    <path d="M390 232 C 330 232, 300 184, 236 182" class="dg-line v" marker-end="url(#arrv-s02)"/>
    <text x="312" y="262" text-anchor="middle" class="dg-b dg-violet">only the verdicts</text>
  </g>
</svg>

<div v-click="2" style="display: flex; align-items: baseline; gap: 14px; margin-top: 6px">
  <span class="ix-cap">CONTEXT ISOLATION</span>
  <span class="ix-line" style="margin: 0; font-size: 19px">the logs stay with the subagents, only the verdicts travel back</span>
</div>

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
label: 'Subagents'
class: sm
clicks: 1
---

# Isolation buys a clean context, and costs a handoff

<div style="display: grid; grid-template-columns: 1fr 1fr; gap: 48px; margin-top: 16px">
  <div :class="{ 'ix-done': $clicks >= 1 }">
    <div class="ix-cap" :style="{ color: $clicks >= 1 ? '#8a88a3' : '#543edc', transition: 'color 0.4s' }">WHAT YOU GET</div>
    <div style="display: flex; flex-direction: column; gap: 12px; margin-top: 12px">
      <div class="sm-tag"><b>A clean main context</b><span>Only the verdicts come back</span></div>
      <div class="sm-tag"><b>Parallel work</b><span>Three logs read at the same time</span></div>
      <div class="sm-tag"><b>A fresh look</b><span>No hunches carried over from the main agent</span></div>
    </div>
  </div>
  <div v-click="1">
    <div class="ix-cap">WHAT YOU PAY</div>
    <div style="display: flex; flex-direction: column; gap: 12px; margin-top: 12px">
      <div class="sm-tag"><b>More tokens</b><span>Each subagent reads its way in from zero</span></div>
      <div class="sm-tag"><b>A lossy brief</b><span>It knows only what the brief says</span></div>
      <div class="sm-tag"><b>A thin verdict</b><span>The main agent never sees the work</span></div>
    </div>
  </div>
</div>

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
label: 'Subagents'
class: sm
clicks: 3
---

# Delegate side tasks, keep the reasoning chain

<p class="sm-ask">“Fix <span style="font-family: ui-monospace, Menlo, monospace; font-size: 20px">orders_daily</span>.”</p>

<svg class="dg" viewBox="0 0 868 316" style="margin-top: 4px">
  <defs>
    <marker id="arr-s04" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <IxGlyph kind="agent" :x="22" :y="70" :s="1.3" />
  <text x="2" y="106" class="dg-note">main agent</text>
  <path d="M46 70 H848" class="dg-line" style="stroke-width:3" marker-end="url(#arr-s04)"/>
  <g v-click="1"><g :class="{ 'ix-done': $clicks > 1 }">
    <path d="M140 84 V150" :class="$clicks === 1 ? 'dg-line v dash' : 'dg-line g dash'"/>
    <g :style="{ transform: $clicks >= 1 ? 'none' : 'translateY(34px)', transition: 'transform 0.6s ease-out 0.3s' }"><circle cx="140" cy="118" r="11" :style="{ fill: $clicks === 1 ? '#543edc' : '#b4b2c6' }"/><path d="M135 118 l3.5 3.5 l6.5 -7" style="fill:none;stroke:#fff;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round"/></g>
    <rect x="60" y="150" width="160" height="56" rx="6" class="ix-tag"/><rect x="60" y="150" width="4" height="56" class="ix-bar"/>
    <text x="142" y="175" text-anchor="middle" class="dg-b">diagnose the log</text>
    <text x="142" y="195" text-anchor="middle" class="dg-note">subagent</text>
  </g></g>
  <g v-click="2"><g :class="{ 'ix-done': $clicks > 2 }">
    <path d="M340 84 V150" :class="$clicks === 2 ? 'dg-line v dash' : 'dg-line g dash'"/>
    <g :style="{ transform: $clicks >= 2 ? 'none' : 'translateY(34px)', transition: 'transform 0.6s ease-out 0.3s' }"><circle cx="340" cy="118" r="11" :style="{ fill: $clicks === 2 ? '#543edc' : '#b4b2c6' }"/><path d="M335 118 l3.5 3.5 l6.5 -7" style="fill:none;stroke:#fff;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round"/></g>
    <rect x="240" y="150" width="200" height="56" rx="6" class="ix-tag"/><rect x="240" y="150" width="4" height="56" class="ix-bar"/>
    <text x="342" y="175" text-anchor="middle" class="dg-b">search upstream code</text>
    <text x="342" y="195" text-anchor="middle" class="dg-note">subagent</text>
  </g></g>
  <g v-click="3">
    <path d="M630 84 C 630 130, 520 120, 520 150 M630 84 V150 M630 84 C 630 130, 740 120, 740 150" class="dg-line v dash"/>
    <g :style="{ transform: $clicks >= 3 ? 'none' : 'translateY(40px)', transition: 'transform 0.6s ease-out 0.3s' }"><circle cx="630" cy="110" r="11" style="fill:#543edc"/><path d="M625 110 l3.5 3.5 l6.5 -7" style="fill:none;stroke:#fff;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round"/></g>
    <g v-for="(name, i) in ['models', 'dashboards', 'exports']" :key="name">
      <rect :x="470 + i * 110" y="150" width="100" height="56" rx="6" class="ix-tag"/><rect :x="470 + i * 110" y="150" width="4" height="56" class="ix-bar"/>
      <text :x="522 + i * 110" y="175" text-anchor="middle" class="dg-b">{{ name }}</text>
      <text :x="522 + i * 110" y="195" text-anchor="middle" class="dg-note">subagent</text>
    </g>
  </g>
  <g v-for="(step, i) in ['read the error', 'find the change', 'check the impact', 'write the fix']" :key="step">
    <circle :cx="[140, 340, 630, 810][i]" cy="70" r="14" fill="#080635"/>
    <text :x="[140, 340, 630, 810][i]" y="75" text-anchor="middle" style="fill:#fff;font-weight:700;font-size:14px">{{ i + 1 }}</text>
    <text :x="[140, 340, 630, 810][i]" y="38" text-anchor="middle" class="dg-b" style="font-size:16px">{{ step }}</text>
  </g>
  <path d="M20 258 H58" class="dg-line" style="stroke-width:3"/>
  <text x="72" y="263" style="font-size:16px"><tspan class="dg-b">The chain</tspan><tspan dx="10" style="fill:#5f5b78">each step depends on the last: it stays with the main agent</tspan></text>
  <g v-click="1">
    <path d="M20 294 H58" class="dg-line v dash"/>
    <text x="72" y="299" style="font-size:16px"><tspan class="dg-b">Side tasks</tspan><tspan dx="10" style="fill:#5f5b78">need only a brief and send back only a result (✓): they go to subagents</tspan></text>
  </g>
</svg>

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
label: 'How subagents work'
class: sm
---

# Under the hood, a subagent is a tool call

<div style="display: grid; grid-template-columns: 230px 64px 1fr; align-items: center; margin-top: 30px">
<svg class="dg" viewBox="0 0 230 214">
  <text x="0" y="16" class="dg-cap">MAIN AGENT'S TOOLS</text>
  <g class="dg-slab"><rect x="0" y="34" width="230" height="46" rx="8"/><text x="18" y="63" style="font-family:ui-monospace,Menlo,monospace;font-size:16px">read(path)</text><rect x="0" y="92" width="230" height="46" rx="8"/><text x="18" y="121" style="font-family:ui-monospace,Menlo,monospace;font-size:16px">search(query)</text></g>
  <g class="dg-slab-v"><rect x="0" y="150" width="230" height="46" rx="8" style="stroke-width:2"/><text x="18" y="179" style="font-family:ui-monospace,Menlo,monospace;font-size:16px">subagent(brief)</text></g>
</svg>
<svg class="dg" viewBox="0 0 64 214">
  <defs><marker id="arrv-s05" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker></defs>
  <path d="M8 173 C 30 173, 30 107, 54 107" class="dg-line v" marker-end="url(#arrv-s05)"/>
</svg>
<div class="sm-code sm-lg">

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
</div>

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
label: 'How subagents work'
class: sm
---

# Define a reusable subagent once

<div style="display: grid; grid-template-columns: 1.4fr 1fr; gap: 36px; align-items: center">
<div class="sm-code sm-sm">
<p style="font-size: 15px; color: #8a88a3; margin: 0 0 8px">In Claude Code: <code>.claude/agents/dbt-reviewer.md</code></p>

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
<div>
  <div class="ix-cap">WHAT EVERY HARNESS NEEDS</div>
  <div style="display: flex; flex-direction: column; gap: 10px; margin-top: 12px">
    <div class="sm-tag sm-navy"><b style="font-family: ui-monospace, Menlo, monospace; font-size: 17px">description</b><span>when the main agent delegates</span></div>
    <div class="sm-tag sm-navy"><b style="font-family: ui-monospace, Menlo, monospace; font-size: 17px">tools</b><span>what it can do</span></div>
    <div class="sm-tag sm-navy"><b style="font-family: ui-monospace, Menlo, monospace; font-size: 17px">model</b><span>what it runs on</span></div>
    <div class="sm-tag sm-navy"><b style="font-family: ui-monospace, Menlo, monospace; font-size: 17px">body</b><span>its system prompt</span></div>
  </div>
</div>
</div>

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
label: 'How subagents work'
class: sm
---

# Skill or subagent?

<svg class="dg" viewBox="0 0 868 336">
  <defs><marker id="arrv-s07" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker></defs>
  <text x="20" y="22" class="dg-cap dg-violet">SKILL</text>
  <rect x="110" y="36" width="190" height="252" rx="12" class="dg-window"/>
  <g class="dg-slab"><rect x="122" y="254" width="166" height="26" rx="5"/><text x="205" y="272" text-anchor="middle">instructions</text><rect x="122" y="224" width="166" height="26" rx="5"/><text x="205" y="242" text-anchor="middle">tool list</text></g>
  <g class="dg-slab-s"><rect x="122" y="198" width="166" height="22" rx="5"/><text x="205" y="214" text-anchor="middle">task</text></g>
  <g class="dg-slab-v"><rect x="122" y="158" width="166" height="36" rx="5"/><text x="205" y="181" text-anchor="middle" style="font-family:ui-monospace,Menlo,monospace;font-size:14px">SKILL.md</text></g>
  <g class="dg-slab-s"><rect x="122" y="88" width="166" height="66" rx="5"/><text x="205" y="126" text-anchor="middle">work</text></g>
  <text x="205" y="322" text-anchor="middle" style="font-size:19px">Instructions load into <tspan class="dg-b">this</tspan> context</text>
  <path d="M434 16 V300" class="dg-line g dash"/>
  <text x="468" y="22" class="dg-cap dg-violet">SUBAGENT</text>
  <rect x="490" y="36" width="190" height="252" rx="12" class="dg-window"/>
  <g class="dg-slab"><rect x="502" y="254" width="166" height="26" rx="5"/><text x="585" y="272" text-anchor="middle">instructions</text><rect x="502" y="224" width="166" height="26" rx="5"/><text x="585" y="242" text-anchor="middle">tool list</text></g>
  <g class="dg-slab-s"><rect x="502" y="198" width="166" height="22" rx="5"/><text x="585" y="214" text-anchor="middle">task</text></g>
  <g class="dg-slab-v"><rect x="502" y="176" width="166" height="18" rx="4"/><text x="585" y="189.5" text-anchor="middle" style="font-size:13px">verdict</text></g>
  <rect x="722" y="120" width="140" height="168" rx="10" class="dg-window"/>
  <g class="dg-slab-s"><rect x="732" y="258" width="120" height="22" rx="5"/><text x="792" y="274" text-anchor="middle">brief</text><rect x="732" y="170" width="120" height="84" rx="5"/><text x="792" y="217" text-anchor="middle">work</text></g>
  <g class="dg-slab-v"><rect x="732" y="148" width="120" height="18" rx="4"/><text x="792" y="161.5" text-anchor="middle" style="font-size:13px">verdict</text></g>
  <path d="M728 157 C 708 157, 704 185, 684 185" class="dg-line v" marker-end="url(#arrv-s07)"/>
  <text x="676" y="322" text-anchor="middle" style="font-size:19px">Work runs in <tspan class="dg-b">another</tspan> context</text>
</svg>

<p v-click class="sm-say" style="text-align: center; margin-top: 6px">A skill can dispatch subagents.</p>

<!--
~2 min. Connect to the Skills chapter, using the same context windows as before.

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
label: 'Designing a subagent'
class: sm
clicks: 4
---

# It knows only what you send it

<div style="display: grid; grid-template-columns: 260px 70px 1fr; align-items: center; margin-top: 4px">
<svg class="dg" viewBox="0 0 260 340">
  <IxGlyph kind="agent" tone="grey" :x="130" :y="18" :s="1.2" />
  <rect x="20" y="40" width="220" height="256" rx="12" class="dg-window" style="stroke:#b4b2c6"/>
  <text x="130" y="96" text-anchor="middle" class="dg-note">stays behind</text>
  <g class="dg-slab-s" style="font-size:14px">
    <rect x="32" y="248" width="196" height="38" rx="5"/><text x="130" y="272" text-anchor="middle" style="font-size:14px">the user's question</text>
    <rect x="32" y="204" width="196" height="38" rx="5"/><text x="130" y="228" text-anchor="middle" style="font-size:14px">the conversation so far</text>
    <rect x="32" y="160" width="196" height="38" rx="5"/><text x="130" y="184" text-anchor="middle" style="font-size:14px">the list of failed pipelines</text>
    <rect x="32" y="116" width="196" height="38" rx="5"/><text x="130" y="140" text-anchor="middle" style="font-size:14px">its own hunches</text>
  </g>
  <text x="130" y="322" text-anchor="middle" class="dg-cap">MAIN AGENT'S CONTEXT</text>
</svg>
<svg class="dg" viewBox="0 0 70 340">
  <defs><marker id="arrv-s08" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker></defs>
  <path d="M10 170 H60" class="dg-line v" marker-end="url(#arrv-s08)"/>
</svg>
<div class="sm-tag" style="padding: 16px 22px">
  <div class="ix-cap">ALL THE SUBAGENT KNOWS</div>
  <div v-click="1" class="sm-cap" style="margin-top: 14px">Sent by the main agent, every call</div>
  <div v-click="1"><div class="sm-kv"><i :style="{ color: $clicks === 1 ? '#543edc' : undefined }">Task</i><span>Find why <code>orders_daily</code> failed last night</span></div></div>
  <div v-click="2"><div class="sm-kv"><i :style="{ color: $clicks === 2 ? '#543edc' : undefined }">Input</i><span><code>logs/orders_daily.log</code>, read it yourself</span></div></div>
  <div v-click="3" class="sm-cap" style="margin-top: 16px">Set once, in the definition</div>
  <div v-click="3"><div class="sm-kv"><i :style="{ color: $clicks === 3 ? '#543edc' : undefined }">Limits</i><span>Read only, change nothing</span></div></div>
  <div v-click="4"><div class="sm-kv"><i :style="{ color: $clicks === 4 ? '#543edc' : undefined }">Return</i><span>A JSON verdict</span></div></div>
</div>
</div>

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
label: 'Designing a subagent'
class: sm
---

# Only the verdict comes back

<div style="display: grid; grid-template-columns: 1fr 56px 1.1fr; align-items: center; margin-top: 10px">
  <div style="min-width: 0">
    <div class="sm-cap" style="margin-bottom: 8px">What the subagent read</div>
    <div class="sm-raw">
      <p>2026-11-11 02:14:07 INFO  start load_orders</p>
      <p>2026-11-11 02:14:09 WARN  retry 1/3 ...</p>
      <p>2026-11-11 02:14:31 WARN  retry 2/3 ...</p>
      <p>Traceback (most recent call last):</p>
      <p>  File "load.py", line 88, in merge</p>
      <p>KeyError: 'customer_id'</p>
      <p>2026-11-11 02:15:02 ERROR task failed</p>
      <p>...</p>
      <b>4,812 lines read</b>
    </div>
  </div>
  <svg class="dg" viewBox="0 0 56 60">
    <defs><marker id="arrv-s09" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker></defs>
    <path d="M6 30 H48" class="dg-line v" marker-end="url(#arrv-s09)"/>
  </svg>
  <div class="sm-code sm-sm">
    <div class="ix-cap" style="margin-bottom: 8px">WHAT COMES BACK</div>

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
</div>

<p class="sm-say" style="margin-top: 34px">Ask for evidence, so the main agent can check the claim.</p>

<!--
~2 min. The other side of the boundary: the final reply is the only thing that crosses back, so design it. The subagent read almost 5,000 lines. The main agent gets six.

Define the return as precisely as you would an API response: fields, types, what "severity" means. A structured return is easy to merge across several subagents and easy to check.

Include evidence: a log line, a file and line number. The main agent and you can verify it instead of trusting a summary. A good addition: "what you could not verify".

When the findings are too long for a verdict, have the subagent write them to a file and return the path plus a short summary. The main agent reads the file only if it needs to, and so can a later subagent.
-->

---
layout: default
title: Keep heavy inputs out of the main context
label: 'Designing a subagent'
class: sm
---

# Keep heavy inputs out of the main context

<svg class="dg" viewBox="0 0 868 290">
  <defs>
    <marker id="arr-s10" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
    <marker id="arrv-s10" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
  </defs>
  <text x="0" y="40" class="dg-serif" style="font-size:20px">“What does the Q3 deck</text>
  <text x="0" y="66" class="dg-serif" style="font-size:20px">say about churn?”</text>
  <IxGlyph kind="head" :x="60" :y="150" :s="2" />
  <text x="60" y="198" text-anchor="middle" class="dg-note">user</text>
  <path d="M98 150 H232" class="dg-line" marker-end="url(#arr-s10)"/>
  <IxGlyph kind="agent" :x="290" :y="150" :s="2.6" />
  <text x="290" y="210" text-anchor="middle" class="dg-b">main agent</text>
  <text x="290" y="230" text-anchor="middle" class="dg-note">text only</text>
  <path d="M330 134 H494" class="dg-line" marker-end="url(#arr-s10)"/>
  <text x="412" y="122" text-anchor="middle" class="dg-note">which slide?</text>
  <path d="M494 168 H330" class="dg-line v" marker-end="url(#arrv-s10)"/>
  <text x="412" y="192" text-anchor="middle" class="dg-b dg-violet">text</text>
  <rect x="506" y="34" width="356" height="236" rx="16" class="dg-frame"/>
  <text x="506" y="22" class="dg-cap">ITS OWN WINDOW</text>
  <IxGlyph kind="agent" :x="600" :y="140" :s="2.2" />
  <text x="600" y="196" text-anchor="middle" class="dg-b">vision subagent</text>
  <text x="600" y="216" text-anchor="middle" class="dg-note">small multimodal model</text>
  <g v-for="x in [690, 746, 802]" :key="x" style="fill:#fff;stroke:#8a88a3;stroke-width:2;stroke-linejoin:round;stroke-linecap:round">
    <rect :x="x - 22" y="112" width="44" height="34" rx="4"/>
    <circle :cx="x - 9" cy="123" r="3.5"/>
    <path :d="`M${x - 20} 143 L${x - 6} 130 L${x + 4} 138 L${x + 10} 133 L${x + 20} 142`" style="fill:none"/>
  </g>
  <text x="746" y="182" text-anchor="middle" class="dg-b dg-violet">images stay here</text>
</svg>

<div style="margin-top: 14px">
  <div class="ix-cap">IN PRODUCTION</div>
  <p class="ix-line" style="font-size: 19px; margin-top: 4px">Trace every subagent: its brief, its tool calls, its answer.</p>
</div>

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
label: 'Designing a subagent'
class: sm
---

# Fan out, then let the main agent connect the dots

<svg class="dg" viewBox="0 0 868 290">
  <defs>
    <marker id="arr-s11" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
    <marker id="arrv-s11" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
  </defs>
  <IxGlyph kind="agent" :x="70" :y="144" :s="2.6" />
  <text x="70" y="204" text-anchor="middle" class="dg-b">main agent</text>
  <text x="70" y="224" text-anchor="middle" class="dg-note">large model · splits</text>
  <path v-for="d in ['M110 144 C 200 144, 214 52, 290 52', 'M110 144 H290', 'M110 144 C 200 144, 214 236, 290 236']" :key="d" :d="d" class="dg-line" marker-end="url(#arr-s11)"/>
  <text x="200" y="24" text-anchor="middle" class="dg-note">brief</text>
  <g v-for="(dag, i) in ['orders_daily', 'customers', 'inventory']" :key="dag">
    <rect x="300" :y="20 + i * 92" width="268" height="64" rx="8" class="ix-tag"/><rect x="300" :y="20 + i * 92" width="4" height="64" class="ix-bar"/>
    <IxGlyph kind="agent" :x="332" :y="52 + i * 92" :s="1.1" />
    <text x="358" :y="48 + i * 92" class="dg-b" style="font-family:ui-monospace,Menlo,monospace;font-size:16px">{{ dag }}</text>
    <text x="358" :y="70 + i * 92" class="dg-note" style="font-size:13px">small model · read-only</text>
  </g>
  <path v-for="d in ['M578 52 C 654 52, 668 144, 756 144', 'M578 144 H756', 'M578 236 C 654 236, 668 144, 756 144']" :key="d" :d="d" class="dg-line v" marker-end="url(#arrv-s11)"/>
  <text x="668" y="24" text-anchor="middle" class="dg-note">verdict</text>
  <IxGlyph kind="agent" :x="798" :y="144" :s="2.6" />
  <text x="798" y="204" text-anchor="middle" class="dg-b">main agent</text>
  <text x="798" y="224" text-anchor="middle" class="dg-note">large model · combines</text>
</svg>

<p v-click class="sm-say" style="text-align: center; margin-top: 12px">2 of 3 failures share one cause: <span style="font-family: ui-monospace, Menlo, monospace; font-size: 20px">customer_id</span> renamed upstream</p>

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
label: 'Designing a subagent'
class: sm
clicks: 4
---

# Split where each piece stands on its own

<div style="display: flex; flex-direction: column; gap: 14px; margin-top: 14px">
  <div v-click="1"><div :class="{ 'ix-done': $clicks > 1 }" style="display: grid; grid-template-columns: 400px 1fr; gap: 28px; align-items: center">
    <svg class="dg" viewBox="0 0 400 70">
      <rect x="2" y="4" width="396" height="62" rx="10" class="dg-window"/>
      <g class="dg-slab-s"><g v-for="(log, i) in ['orders_daily', 'customers', 'inventory']" :key="log"><rect :x="14 + i * 128" y="16" width="116" height="38" rx="5"/><text :x="72 + i * 128" y="40" text-anchor="middle" style="font-family:ui-monospace,Menlo,monospace;font-size:13px">{{ log }}</text></g></g>
    </svg>
    <div class="sm-tag sm-plain"><b>One subagent, all logs</b><span>✗ Its context fills up, like the main agent's did</span></div>
  </div></div>
  <div v-click="2" style="display: grid; grid-template-columns: 400px 1fr; gap: 28px; align-items: center">
    <svg class="dg" viewBox="0 0 400 70">
      <g v-for="(log, i) in ['orders_daily', 'customers', 'inventory']" :key="log">
        <rect :x="2 + i * 134" y="4" width="128" height="62" rx="10" class="dg-window"/>
        <g class="dg-slab-v"><rect :x="10 + i * 134" y="16" width="112" height="38" rx="5"/><text :x="66 + i * 134" y="40" text-anchor="middle" style="font-family:ui-monospace,Menlo,monospace;font-size:13px">{{ log }}</text></g>
      </g>
    </svg>
    <div class="sm-tag"><b style="color: #543edc">One per pipeline</b><span>✓ Each verdict stands alone, and they can be compared</span></div>
  </div>
  <div v-click="3" style="display: grid; grid-template-columns: 400px 1fr; gap: 28px; align-items: center">
    <svg class="dg" viewBox="0 0 400 70">
      <g v-for="n in 10" :key="n">
        <rect :x="2 + (n - 1) * 40" y="4" width="32" height="62" rx="7" class="dg-window"/>
        <g class="dg-slab-s"><rect :x="9 + (n - 1) * 40" y="16" width="18" height="38" rx="3"/></g>
      </g>
    </svg>
    <div class="sm-tag sm-plain"><b>One per 500 log lines</b><span>✗ The error and the retries before it end up apart</span></div>
  </div>
</div>

<p v-click="4" class="sm-say" style="margin-top: 22px">Keep together what must be read together.</p>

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
label: 'When to delegate'
class: sm
---

# Subagents are one kind of multi-agent system

<p class="ix-line" style="margin: 0 0 14px; font-size: 20px">A <b>multi-agent system</b>: several agents, each with its own context, working on one task.</p>

<svg class="dg" viewBox="0 0 868 250">
  <rect x="220" y="0" width="210" height="250" rx="12" style="fill:#f3f3f7"/>
  <g class="dg-line g">
    <path d="M53 58 L98 104 M108 58 V104 M163 58 L118 104"/>
    <path d="M500 40 H590 M500 125 H590 M500 40 V125 M590 40 V125 M500 40 L590 125 M590 40 L500 125"/>
    <path d="M767 58 L712 108 M767 58 V108 M767 58 L822 108"/>
  </g>
  <path d="M712 125 H822" class="dg-line g dash"/>
  <path d="M325 60 L270 108 M325 60 V108 M325 60 L380 108" class="dg-line v"/>
  <IxGlyph v-for="x in [53, 108, 163]" :key="'i' + x" kind="agent" tone="grey" :x="x" :y="40" :s="1.2" />
  <g class="dg-slab-s"><rect x="78" y="108" width="60" height="24" rx="5"/><text x="108" y="124.5" text-anchor="middle" style="font-size:13px">merged</text></g>
  <IxGlyph kind="agent" :x="325" :y="38" :s="1.6" />
  <IxGlyph v-for="x in [270, 325, 380]" :key="'c' + x" kind="agent" :x="x" :y="125" :s="1.2" />
  <IxGlyph v-for="p in [[500, 40], [590, 40], [500, 125], [590, 125]]" :key="'d' + p.join()" kind="agent" tone="grey" :x="p[0]" :y="p[1]" :s="1.2" />
  <IxGlyph kind="agent" tone="grey" :x="767" :y="38" :s="1.6" />
  <IxGlyph v-for="x in [712, 767, 822]" :key="'h' + x" kind="agent" tone="grey" :x="x" :y="125" :s="1.2" />
  <g v-for="t in [{ x: 108, n: 'Independent', d: ['Parallel, no lead,', 'outputs merged'] }, { x: 325, n: 'Centralized', d: ['A lead splits', 'and combines'], on: true }, { x: 545, n: 'Decentralized', d: ['Peers talk', 'to each other'] }, { x: 767, n: 'Hybrid', d: ['A lead, plus', 'peer talk'] }]" :key="t.n">
    <text :x="t.x" y="186" text-anchor="middle" class="dg-b" :style="{ fontSize: '19px', fill: t.on ? '#543edc' : '#080635' }">{{ t.n }}</text>
    <text :x="t.x" y="210" text-anchor="middle" class="dg-note" style="font-size:15px">{{ t.d[0] }}</text>
    <text :x="t.x" y="230" text-anchor="middle" class="dg-note" style="font-size:15px">{{ t.d[1] }}</text>
  </g>
</svg>

<p class="sm-src">Taxonomy from Google Research, <a href="https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/">Towards a science of scaling agent systems</a></p>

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
label: 'When to delegate'
class: sm
---

# A multi-agent run can cost 15× a chat

<svg class="dg" viewBox="0 0 868 240" style="margin-top: 18px">
  <text x="0" y="14" class="dg-note">token use, relative to a chat</text>
  <g v-for="(r, i) in [{ n: 'Chat', w: 40, v: '1×' }, { n: 'Single agent', w: 160, v: '~4×' }, { n: 'Multi-agent', w: 600, v: '~15×', on: true }]" :key="r.n">
    <text x="150" :y="64 + i * 70" text-anchor="end" class="dg-b" style="font-size:19px">{{ r.n }}</text>
    <rect x="170" :y="38 + i * 70" :width="r.w" height="40" rx="4" :style="{ fill: r.on ? '#543edc' : '#b4b2c6' }"/>
    <text :x="186 + r.w" :y="68 + i * 70" class="dg-serif" :style="{ fontSize: '28px', fill: r.on ? '#543edc' : '#8a88a3' }">{{ r.v }}</text>
  </g>
</svg>

<p class="sm-say" style="margin-top: 24px">Delegate when the task is worth that price.</p>

<p class="sm-src">Token usage relative to a chat interaction. Source: Anthropic, <a href="https://www.anthropic.com/engineering/multi-agent-research-system">How we built our multi-agent research system</a>, June 2025</p>

<!--
~2 min. Now the judgement part. Isolation has a price: every subagent starts empty, so it has to read its way in, and every one of those reads costs tokens.

Anthropic measured this on their own research product: agents use about 4x the tokens of a chat, multi-agent systems about 15x. In return, their multi-agent setup (Opus lead, Sonnet subagents) beat a single Opus agent by 90% on their internal research eval. Research is a task where that trade is worth it.

So the main context gets smaller, but the total bill usually gets bigger. Delegation buys a clean main context and parallelism. It rarely buys a lower cost. And for a small, obvious fix, writing the brief takes longer than doing the work.
-->

---
layout: default
title: Split independent parts, not a chain
label: 'When to delegate'
class: sm
clicks: 2
---

# Split independent parts, not a chain

<svg class="dg" viewBox="0 0 868 330">
  <defs>
    <marker id="arrv-s15" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
    <marker id="arrg-s15" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#b4b2c6"/></marker>
  </defs>
  <text x="868" y="14" text-anchor="end" class="dg-note">Google benchmarks: multi-agent vs one agent</text>
  <text x="0" y="82" class="dg-b" style="font-size:19px">Independent parts</text>
  <text x="0" y="106" class="dg-note">Each needs nothing</text>
  <text x="0" y="126" class="dg-note">from the others</text>
  <IxGlyph kind="agent" :x="250" :y="96" :s="1.6" />
  <path v-for="d in ['M272 96 C 296 96, 300 56, 324 56', 'M272 96 H324', 'M272 96 C 296 96, 300 136, 324 136']" :key="d" :d="d" class="dg-line v" marker-end="url(#arrv-s15)"/>
  <g v-for="(dag, i) in ['orders_daily', 'customers', 'inventory']" :key="dag" class="dg-slab-v"><rect x="330" :y="42 + i * 40" width="140" height="28" rx="5"/><text x="400" :y="61 + i * 40" text-anchor="middle" style="font-family:ui-monospace,Menlo,monospace;font-size:13px">{{ dag }}</text></g>
  <path v-for="d in ['M474 56 C 498 56, 502 96, 526 96', 'M474 96 H526', 'M474 136 C 498 136, 502 96, 526 96']" :key="d" :d="d" class="dg-line v" marker-end="url(#arrv-s15)"/>
  <IxGlyph kind="agent" :x="552" :y="96" :s="1.6" />
  <g v-click="2">
    <text x="868" y="102" text-anchor="end" class="dg-serif dg-violet" style="font-size:32px">+57 to +81%</text>
    <text x="868" y="126" text-anchor="end" class="dg-note">financial analysis</text>
  </g>
  <path d="M0 178 H868" style="stroke:#e4e3ec;stroke-width:1.5"/>
  <g v-click="1">
    <text x="0" y="232" class="dg-b" style="font-size:19px">A chain split</text>
    <text x="0" y="256" class="dg-b" style="font-size:19px">across agents</text>
    <text x="0" y="282" class="dg-note">Each step needs</text>
    <text x="0" y="302" class="dg-note">everything before it</text>
    <g v-for="(step, i) in ['read error', 'find change', 'check impact', 'write fix']" :key="step">
      <IxGlyph kind="agent" :x="270 + i * 120" :y="236" :s="1.4" />
      <text :x="270 + i * 120" :y="280" text-anchor="middle" style="font-size:15px">{{ step }}</text>
      <g v-if="i < 3">
        <path :d="`M${292 + i * 120} 236 H${368 + i * 120}`" class="dg-line g dash" marker-end="url(#arrg-s15)"/>
        <text :x="330 + i * 120" y="226" text-anchor="middle" class="dg-note" style="font-size:13px">brief</text>
      </g>
    </g>
  </g>
  <g v-click="2">
    <text x="868" y="242" text-anchor="end" class="dg-serif" style="font-size:32px">−39 to −70%</text>
    <text x="868" y="266" text-anchor="end" class="dg-note">planning</text>
  </g>
</svg>

<p class="sm-src">Benchmark results from Google Research, <a href="https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/">Towards a science of scaling agent systems</a></p>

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
label: 'When to delegate'
class: sm
---

# Workflow or agent?

<svg class="dg" viewBox="0 0 868 370">
  <defs>
    <marker id="arr-s16" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
    <marker id="arrv-s16" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
  </defs>
  <path d="M434 16 V356" class="dg-line g dash"/>
  <text x="0" y="28" class="dg-cap">WORKFLOW</text>
  <text x="0" y="58" class="dg-b" style="font-size:20px">Your code fixes the steps</text>
  <g class="dg-slab">
    <rect x="0" y="106" width="104" height="48" rx="8"/><text x="52" y="135" text-anchor="middle" style="font-family:ui-monospace,Menlo,monospace">extract</text>
    <rect x="144" y="106" width="116" height="48" rx="8"/><text x="202" y="135" text-anchor="middle" style="font-family:ui-monospace,Menlo,monospace">validate</text>
    <rect x="300" y="106" width="110" height="48" rx="8"/><text x="355" y="135" text-anchor="middle" style="font-family:ui-monospace,Menlo,monospace">summarise</text>
  </g>
  <path d="M106 130 H136" class="dg-line" marker-end="url(#arr-s16)"/>
  <path d="M262 130 H292" class="dg-line" marker-end="url(#arr-s16)"/>
  <text x="0" y="214" style="font-size:16px;fill:#5f5b78">Triage as a workflow: a for-loop over the</text>
  <text x="0" y="236" style="font-size:16px;fill:#5f5b78">scheduler's failed pipelines, one call per log</text>
  <path d="M0 278 H410" style="stroke:#e4e3ec;stroke-width:1.5"/>
  <text x="0" y="314" class="dg-b" style="font-size:18px">Use it when you know the steps</text>
  <text x="0" y="338" class="dg-b" style="font-size:18px">before you start</text>
  <text x="474" y="28" class="dg-cap dg-violet">AGENT</text>
  <text x="474" y="58" class="dg-b" style="font-size:20px">The model picks the steps</text>
  <IxGlyph kind="agent" :x="540" :y="130" :s="2.2" />
  <text x="540" y="182" text-anchor="middle" class="dg-b">model</text>
  <path d="M570 112 C 610 76, 660 76, 692 104" class="dg-line v" marker-end="url(#arrv-s16)"/>
  <path d="M692 156 C 660 184, 610 184, 572 150" class="dg-line v" marker-end="url(#arrv-s16)"/>
  <g class="dg-slab"><rect x="704" y="106" width="130" height="48" rx="8"/><text x="769" y="135" text-anchor="middle">tools</text></g>
  <text x="630" y="136" text-anchor="middle" class="dg-serif dg-violet" style="font-size:20px">loop</text>
  <text x="474" y="214" style="font-size:16px;fill:#5f5b78">Triage as an agent: it decides what to read,</text>
  <text x="474" y="236" style="font-size:16px;fill:#5f5b78">what to delegate and when it is done</text>
  <path d="M474 278 H868" style="stroke:#e4e3ec;stroke-width:1.5"/>
  <text x="474" y="314" class="dg-b" style="font-size:18px">Use it when the next step depends</text>
  <text x="474" y="338" class="dg-b" style="font-size:18px">on what it finds</text>
</svg>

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
label: 'When to delegate'
class: sm
---

# Delegate the work, keep the answer

<p class="ix-say" style="font-size: 26px; max-width: 92%; margin-top: 0">Use a subagent when the main agent needs the result of a piece of work, not the work itself.</p>

<div class="ix-rows" style="margin-top: 8px">
  <div style="font-size: 20px; padding: 9px 0"><b style="min-width: 112px; font-size: 22px">Delegate</b>side tasks that need only a brief and return only a result</div>
  <div style="font-size: 20px; padding: 9px 0"><b style="min-width: 112px; font-size: 22px">Keep</b>the chain of dependent steps in the main agent</div>
  <div style="font-size: 20px; padding: 9px 0"><b style="min-width: 112px; font-size: 22px">Brief</b>everything it needs, pointing at the original data</div>
  <div style="font-size: 20px; padding: 9px 0"><b style="min-width: 112px; font-size: 22px">Return</b>only what the main agent needs, with evidence</div>
</div>

<div v-click style="margin-top: 16px">
  <div class="ix-cap">THEN MEASURE IT ON YOUR TASK</div>
  <p class="ix-line" style="font-size: 19px; margin-top: 4px">Run the same eval with one agent and with subagents. Compare quality, tokens and time.</p>
</div>

<!--
~2 min. The one thing to remember: delegate the work, keep the answer. Use a subagent when the main thread needs the result of a piece of work, not the work itself.

Delegate the side tasks; keep the chain of dependent steps with the main agent. Then design the boundary: a brief with everything the subagent needs, a return with only what the main agent needs, with evidence it can check.

[click] And none of this is a law. The numbers in this chapter come from other people's tasks. Whether subagents pay off for yours is an empirical question: build an eval for your task, run it with one agent and with subagents, and compare answer quality, token cost and time. Keep the subagents only if they win on what you care about.

Bridge to the exercise: you will build exactly the triage from this chapter.
-->
