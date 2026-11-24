---
layout: section
class: course-divider
title: "Subagents"
---

<p class="section-index">Day 2</p>

# Subagents

<!--
Owner: Mario. About 40 min of slides; the exercise follows.

The flow, the same for every chapter:
1. The problem (~6 min): side work fills the main context, and the reply gets written at the end of a full window. Context isolation is the fix: the reading happens in another context and only the findings come back. It buys a clean context and costs a handoff.
2. How subagents work (~7 min): a subagent is a tool call that runs a second agent loop with an empty context. The definition, skill vs subagent.
3. Designing a subagent (~11.5 min), in two blocks. One subagent: the brief, the return, heavy inputs, tools and model. Splitting the work: cut where each piece stands alone, fan out and combine.
4. When to delegate (~13.5 min): delegate side tasks and keep the chain; subagents are one kind of multi-agent system; splitting a chain hurts; a workflow when code can fix the steps. Four questions decide, then back to the ticket: findings, not records. It ends on the real test: compare with one agent on your own tickets.
5. One summary slide.

Slides that can go fast if time is short: "Keep heavy inputs out of the main context", "Subagents are one kind of multi-agent system", "Workflow or agent?".

Takeaway: delegate the work, keep the answer. Use a subagent when the main agent needs the result of a piece of work, not the work itself.

Running example: the store's customer support agent, the agent that runs through the whole course. By now it has the orders tool and the case notes (Introduction), the search over the policies and past cases (RAG), the store's systems (MCP: orders, payments and shipping as MCP servers, returns as a CLI) and one skill per procedure (Skills). In this chapter it gets its first subagents.
The ticket: "Order 5120 came without the charger, 5133 is late, and I was charged twice." Three issues, three investigations: the missing charger (the order and its packing scans), the late parcel (the tracking events of 5133), the double charge (the customer's payments).
- Problem: each investigation reads about 150 raw records. Three investigations fill one context window, the agent mixes up which fact belongs to which issue, and the reply gets written at the end of it.
- Method: context isolation, subagents in general (Part 1 steps back from the example).
- Repair: the main agent first fixes what the investigations share (which issue is about which order: the charger and the double charge are 5120, the late parcel is 5133) and writes it to the case notes. Then one subagent per investigation, each returns a finding, and the main agent combines the three findings into one resolution (Part 2). The last slide of Part 3 shows the whole agent put together.
- The obvious objection ("doesn't the double charge depend on the missing charger?") is answered in the notes of "Delegate side tasks, keep the reasoning chain" (Part 3): the decisions depend on each other, the investigations don't once step 1 fixes which order each issue is about. Investigating is split, deciding stays in the main agent. The Google slide in Part 3 shows the same pattern on Google's own benchmarks: splitting a chain across agents hurts.
- A store rule used in Part 2: the agent may refund up to 100 euro per ticket; above that, a person approves (the same limit as its payments account in the MCP chapter).

Visual style: the Introduction's (styles/introduction.css, introduction/patterns.md), with the HTML helpers in styles/subagents-mcp.css. The context window is the Introduction's vertical frame that fills from the floor up.
-->

---
layout: default
title: Three investigations fill the context
label: 'Subagents'
class: sm
clicks: 5
---

# Three investigations fill the context

<svg class="dg" viewBox="0 0 868 380">
  <text x="160" y="106" text-anchor="middle" class="dg-serif" style="font-size:21px">“Order 5120 came without</text>
  <text x="160" y="132" text-anchor="middle" class="dg-serif" style="font-size:21px">the charger, 5133 is late,</text>
  <text x="160" y="158" text-anchor="middle" class="dg-serif" style="font-size:21px">and I was charged twice.”</text>
  <IxGlyph kind="agent" :x="160" :y="222" :s="2.6" />
  <text x="160" y="282" text-anchor="middle" class="dg-b">agent</text>
  <path d="M200 222 H316" class="dg-line g dash"/>
  <text x="435" y="20" text-anchor="middle" class="dg-cap">CONTEXT WINDOW</text>
  <rect x="330" y="30" width="210" height="310" rx="12" class="dg-window"/>
  <g class="dg-slab"><rect x="342" y="306" width="186" height="26" rx="5"/><text x="435" y="324" text-anchor="middle">instructions</text><rect x="342" y="276" width="186" height="26" rx="5"/><text x="435" y="294" text-anchor="middle">tool list</text></g>
  <g class="dg-slab-s"><rect x="342" y="250" width="186" height="22" rx="5"/><text x="435" y="266" text-anchor="middle">ticket</text></g>
  <g v-click="1"><g :class="$clicks === 1 ? 'dg-slab-v' : 'dg-slab-s'" :style="{ transform: $clicks >= 1 ? 'none' : 'translateY(-36px)', transition: 'transform 0.5s ease-out' }"><rect x="342" y="186" width="186" height="60" rx="5"/><text x="435" y="212" text-anchor="middle">missing charger</text><text x="435" y="232" text-anchor="middle" style="font-size:13px">raw records</text></g></g>
  <g v-click="2"><g :class="$clicks === 2 ? 'dg-slab-v' : 'dg-slab-s'" :style="{ transform: $clicks >= 2 ? 'none' : 'translateY(-36px)', transition: 'transform 0.5s ease-out' }"><rect x="342" y="122" width="186" height="60" rx="5"/><text x="435" y="148" text-anchor="middle">late parcel</text><text x="435" y="168" text-anchor="middle" style="font-size:13px">raw records</text></g></g>
  <g v-click="3"><g :class="$clicks === 3 ? 'dg-slab-v' : 'dg-slab-s'" :style="{ transform: $clicks >= 3 ? 'none' : 'translateY(-36px)', transition: 'transform 0.5s ease-out' }"><rect x="342" y="58" width="186" height="60" rx="5"/><text x="435" y="84" text-anchor="middle">double charge</text><text x="435" y="104" text-anchor="middle" style="font-size:13px">raw records</text></g></g>
  <g v-click="4">
    <g class="dg-slab-v" :style="{ transform: $clicks >= 4 ? 'none' : 'translateY(-24px)', transition: 'transform 0.5s ease-out' }"><rect x="342" y="40" width="186" height="14" rx="4"/></g>
    <path d="M556 58 h8 V246 h-8" class="dg-line g"/>
    <text x="580" y="146" class="dg-b" style="font-size:17px">~450 records</text>
    <text x="580" y="168" class="dg-note">read, about 150 per issue</text>
    <path d="M534 47 H566" class="dg-line v"/>
    <text x="580" y="44" class="dg-b dg-violet" style="font-size:17px">3 findings</text>
    <text x="580" y="66" class="dg-note">the resolution needs</text>
  </g>
  <g v-click="5">
    <path d="M342 30 H528" :style="{ stroke: '#fc6b51', strokeWidth: 4, strokeLinecap: 'round', strokeDasharray: 186, strokeDashoffset: $clicks >= 5 ? 0 : 186, transition: 'stroke-dashoffset 0.7s ease-out' }"/>
    <text x="312" y="44" text-anchor="end" class="dg-b" style="font-size:17px;fill:#c2412a">reply written</text>
    <text x="312" y="66" text-anchor="end" class="dg-note">at the end of a nearly full window</text>
  </g>
</svg>

<!--
~2 min. The support agent again, with a new ticket. It has everything from the earlier chapters: the orders tool, the policy search, the store's systems and the skills. This ticket holds three issues in one message.

The agent does the right thing: it investigates each one. [click] The missing charger: order 5120 and its packing scans, about 150 records. [click] The late parcel: every tracking event of order 5133, about 150 more. [click] The double charge: the customer's payment history, about 150 more. In the introduction the agent learned to keep only what the step needs. But to know what it needs, it first has to read the raw records, and that reading happens in its own context.

[click] So by the time the agent writes the resolution, about 450 records sit in the context, and the resolution needs three findings of a few lines each.

[click] And look where the reply gets written: at the very end of a nearly full context window. Link back to the introduction: quality drops as the context fills, so the most important output of the task is produced exactly where the model performs worst. Here it shows as mix-ups: two orders, two parcels and a stack of charges sit in one window, and the reply tells the customer that order 5133 was delivered on 9 March. That was the scan of order 5120.

The resolution needs three findings; the context holds hundreds of records. The problem is not that the agent can't investigate, it is where the reading of the raw records happens. The question for the rest of the chapter: can we do the reading somewhere else and only keep the findings?
-->

---
layout: default
title: Isolate each investigation in its own context
label: 'Subagents'
class: sm
clicks: 2
---

# Isolate each investigation in its own context

<svg class="dg" viewBox="0 0 868 330">
  <defs>
    <marker id="arr-s02" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
    <marker id="arrv-s02" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
  </defs>
  <IxGlyph kind="agent" :x="135" :y="22" :s="1.4" />
  <rect x="40" y="44" width="190" height="262" rx="12" class="dg-window"/>
  <g class="dg-slab"><rect x="52" y="272" width="166" height="26" rx="5"/><text x="135" y="290" text-anchor="middle">instructions</text><rect x="52" y="242" width="166" height="26" rx="5"/><text x="135" y="260" text-anchor="middle">tool list</text></g>
  <g class="dg-slab-s"><rect x="52" y="216" width="166" height="22" rx="5"/><text x="135" y="232" text-anchor="middle">ticket</text></g>
  <text x="135" y="326" text-anchor="middle" class="dg-cap">MAIN AGENT</text>
  <g v-click="1">
    <path d="M232 140 H380" class="dg-line" marker-end="url(#arr-s02)"/>
    <text x="306" y="128" text-anchor="middle">a brief each</text>
    <rect x="392" y="40" width="468" height="268" rx="16" class="dg-frame"/>
    <text x="392" y="28" class="dg-cap">SUBAGENTS</text>
    <text x="488" y="28" class="dg-note">one per issue</text>
    <g v-for="(search, i) in ['charger', 'parcel', 'payment']" :key="search">
      <IxGlyph kind="agent" :x="477 + i * 150" :y="66" :s="1.1" />
      <rect :x="410 + i * 150" y="86" width="134" height="206" rx="10" class="dg-window"/>
      <g :class="$clicks === 1 ? 'dg-slab-v' : 'dg-slab-s'" :style="{ transform: $clicks >= 1 ? 'none' : `translate(${-342 - i * 150}px, -46px)`, transition: `transform 0.8s ease-in-out ${0.15 * i}s` }"><rect :x="420 + i * 150" y="262" width="114" height="22" rx="5"/><text :x="477 + i * 150" y="277.5" text-anchor="middle" style="font-size:13px">brief</text></g>
      <g class="dg-slab-s"><rect :x="420 + i * 150" y="168" width="114" height="90" rx="5"/><text :x="477 + i * 150" y="210" text-anchor="middle" style="font-size:14px">{{ search }}</text><text :x="477 + i * 150" y="230" text-anchor="middle" style="font-size:13px">raw records</text></g>
    </g>
  </g>
  <g v-click="2">
    <g v-for="i in 3" :key="i" class="dg-slab-v"><rect :x="420 + (i - 1) * 150" y="146" width="114" height="18" rx="4"/><text :x="477 + (i - 1) * 150" y="159.5" text-anchor="middle" style="font-size:13px">finding</text></g>
    <g v-for="(y, i) in [194, 174, 154]" :key="y" class="dg-slab-v" :style="{ transform: $clicks >= 2 ? 'none' : `translate(${342 + i * 150}px, ${146 - y}px)`, transition: `transform 0.9s ease-in-out ${0.35 + 0.12 * i}s` }"><rect x="52" :y="y" width="166" height="18" rx="4"/><text x="135" :y="y + 13.5" text-anchor="middle" style="font-size:13px">finding</text></g>
    <path d="M390 232 C 330 232, 300 184, 236 182" class="dg-line v" marker-end="url(#arrv-s02)"/>
    <text x="312" y="262" text-anchor="middle" class="dg-b dg-violet">only the findings</text>
  </g>
</svg>

<div v-click="2" style="display: flex; align-items: baseline; gap: 14px; margin-top: 6px">
  <span class="ix-cap">CONTEXT ISOLATION</span>
  <span class="ix-line" style="margin: 0; font-size: 19px">the raw records stay with the subagents, only the findings travel back</span>
</div>

<!--
~2 min. Same ticket, different shape.

[click] The main agent hands each investigation to a subagent. Each subagent gets its own context window: a short brief from the main agent (the issue, the order it is about, what the customer wrote), then the raw records it gets back from its own tools. All 150 records land there. Part 3 comes back to why the main agent has to fix which order each issue is about before it can split.

[click] Each subagent sends back one finding: what it found and what it proposes, in a few lines. The main agent's context holds the ticket and three findings, and stays mostly free for deciding the resolution, writing the reply and the customer's follow-up questions.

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
      <div class="sm-tag"><b>A clean main context</b><span>Only the findings come back</span></div>
      <div class="sm-tag"><b>Parallel work</b><span>Three investigations at the same time</span></div>
      <div class="sm-tag"><b>A fresh look</b><span>No hunches carried over from the main agent</span></div>
    </div>
  </div>
  <div v-click="1">
    <div class="ix-cap">WHAT YOU PAY</div>
    <div style="display: flex; flex-direction: column; gap: 12px; margin-top: 12px">
      <div class="sm-tag"><b>More tokens</b><span>Each subagent reads its way in from zero</span></div>
      <div class="sm-tag"><b>A lossy brief</b><span>It knows only what the brief says</span></div>
      <div class="sm-tag"><b>A thin result</b><span>The main agent never sees the work</span></div>
    </div>
  </div>
</div>

<!--
~2 min. Before we look at how it works: isolation is a trade, and both sides follow from the picture we just saw.

What you get. The main context stays clean, because only the findings come back. The three investigations run at the same time instead of one after another. And each subagent looks at its records without the main agent's hunches: the payment subagent does not know that the main agent already suspects a duplicate, so it checks the charges on their own merits.

[click] What you pay. Every subagent starts with an empty context, so it has to read its way in: more tokens in total, even though the main context is smaller. The subagent knows only what the brief tells it: if the brief says "the latest order" instead of 5120, the payment subagent checks order 5133 and finds no double charge. And the main agent gets the finding, not the 150 records behind it: if the finding is thin, it cannot check it.

Parts 2 and 3 come back to each cost: how to write the brief and the finding, and when the extra tokens are worth it.

Bridge: isolation is worth it for some pieces of work and not for others; Part 3 answers which. First, what a subagent is under the hood.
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

<div style="display: grid; grid-template-columns: 300px 1fr; align-items: center; margin-top: 30px">
<svg class="dg" viewBox="0 0 300 240">
  <text x="0" y="34" class="dg-cap">THE MAIN AGENT CALLS</text>
  <g class="dg-slab-v"><rect x="0" y="50" width="262" height="46" rx="8" style="stroke-width:2"/><text x="20" y="79" style="font-family:ui-monospace,Menlo,monospace;font-size:16px">subagent(brief)</text></g>
  <DgArrow d="M266 73 H298" tone="violet" />
  <g :style="{ opacity: $clicks >= 3 ? 1 : 0, transition: 'opacity 0.4s' }">
    <text x="0" y="164" class="dg-cap">AND GETS BACK</text>
    <g class="dg-slab-v"><rect x="0" y="180" width="262" height="46" rx="8"/><text x="20" y="209" style="font-size:16px">only the final reply</text></g>
    <DgArrow d="M298 203 H268" tone="violet" />
  </g>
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

Left: to the main agent, a subagent is one more tool. It calls it the way it calls read_orders or shipment, with one argument: the brief.

[click] Behind that tool, a new context starts. It holds the subagent's own system prompt and the brief: none of the main conversation.

[click] Then it runs the same agent loop as in the introduction: call the model, run the tools it asks for, add the results to its own context, repeat. All the reading of the raw records happens here.

[click] When the model answers without calling a tool, that reply is the tool's result, and the only thing that goes back to the main agent (bottom left). The subagent's context, with every tool result in it, is thrown away.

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
<p style="font-size: 15px; color: #8a88a3; margin: 0 0 8px">In Claude Code: <code>.claude/agents/payment-check.md</code></p>

```md
---
name: payment-check
description: Checks the charges and refunds of
  one order and returns a finding. Use for every
  payment issue. Returns what it found, the
  transaction IDs and what it proposes.
tools: find_charges
model: haiku
---

You check the payments of one order. Compare
every charge with the order total, and skip
authorisations, before you call a duplicate.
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

The support agent checks payments on many tickets, so the payment check is worth defining once.

Map it back to the template: the description is what the main agent reads to decide when to delegate, so it says what it does, when to use it and what comes back. Tools and model are the subagent's own: it can only call find_charges (it can look, not refund), and it runs on a small model, because comparing about 150 transactions with an order total is narrow work. The body is its system prompt.

Another classic subagent is a reviewer: it checks work in a fresh context, without the reasoning of the agent that did the work. For the support agent: a subagent that reads the draft reply against the ticket and the policies before it goes out.

It looks a lot like a SKILL.md. That raises the obvious question: when is it a skill and when is it a subagent? Next slide.

Format of the definition from the subagents client workshop, exercise 2 (Ege, Jan).
Docs: https://code.claude.com/docs/en/sub-agents
-->

---
layout: default
title: Skill or subagent?
label: 'How subagents work'
class: sm
---

# Skill or subagent?

<svg class="dg" viewBox="0 0 868 358" style="height: 326px">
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
  <g class="dg-slab-v"><rect x="502" y="176" width="166" height="18" rx="4"/><text x="585" y="189.5" text-anchor="middle" style="font-size:13px">result</text></g>
  <rect x="722" y="120" width="140" height="168" rx="10" class="dg-window"/>
  <g class="dg-slab-s"><rect x="732" y="258" width="120" height="22" rx="5"/><text x="792" y="274" text-anchor="middle">brief</text><rect x="732" y="170" width="120" height="84" rx="5"/><text x="792" y="217" text-anchor="middle">work</text></g>
  <g class="dg-slab-v"><rect x="732" y="148" width="120" height="18" rx="4"/><text x="792" y="161.5" text-anchor="middle" style="font-size:13px">result</text></g>
  <path d="M728 157 C 708 157, 704 185, 684 185" class="dg-line v" marker-end="url(#arrv-s07)"/>
  <text x="676" y="322" text-anchor="middle" style="font-size:19px">Work runs in <tspan class="dg-b">another</tspan> context</text>
  <text x="205" y="350" text-anchor="middle" class="dg-b dg-violet" style="font-size:17px">Use it when the user steers each step</text>
  <text x="676" y="350" text-anchor="middle" class="dg-b dg-violet" style="font-size:17px">Use it when only the outcome matters</text>
</svg>

<p v-click class="sm-say" style="text-align: center; margin-top: 6px">A skill can dispatch subagents.</p>

<!--
~2 min. Connect to the Skills chapter, using the same context windows as before.

Left: a skill changes what the current agent knows. Its instructions load into this context, and all the work that follows happens there too, with the user in the loop.
Right: a subagent changes where the work happens. The work runs in another context and only the result comes back.

The rule of thumb, in violet: if the user needs to follow along and steer each step, use a skill. If the user only needs the outcome, use a subagent.

[click] They combine. The support agent already has one skill per procedure from the Skills chapter. The procedure for a ticket with several issues now says in its first step: investigate each issue as a subagent. The skill holds the procedure; the subagents do the investigating. In Claude Code a skill can also run itself in a forked subagent context with `context: fork`.
-->

---
layout: section
class: course-divider
title: "Subagents · Designing a subagent"
---

<p class="section-index">Subagents · Part 2 of 3</p>

# Designing a subagent

<!--
Part 2 of 3, about 11.5 min, in two blocks, from one subagent to several.
- Design one subagent (top-right label "Designing a subagent"): what goes in, what comes back, heavy inputs, which tools and model it gets.
- Split the work (label "Splitting the work"): where to cut, and how the main agent combines the findings.

What to remember from this part: the brief carries everything the subagent needs, the return only what the main agent needs, and each subagent gets the tools and model its job requires; then cut where each piece stands alone, and let the main agent combine the findings.
-->

---
layout: default
title: It knows only what you send it
label: 'Designing a subagent'
class: sm
clicks: 4
---

# It knows only what you send it

<svg class="dg" viewBox="0 0 868 330" style="margin-top: 12px">
  <text x="130" y="14" text-anchor="middle" class="dg-cap">SUBAGENT'S CONTEXT</text>
  <rect x="20" y="24" width="220" height="298" rx="12" class="dg-window"/>
  <text x="130" y="116" text-anchor="middle" class="dg-note">nothing from the</text>
  <text x="130" y="138" text-anchor="middle" class="dg-note">main conversation</text>
  <g :class="$clicks >= 1 && $clicks <= 2 ? 'dg-slab-v' : 'dg-slab-s'"><rect x="32" y="222" width="196" height="40" rx="6"/><text x="130" y="247" text-anchor="middle">brief</text></g>
  <g :class="$clicks >= 3 ? 'dg-slab-v' : 'dg-slab'"><rect x="32" y="270" width="196" height="40" rx="6"/><text x="130" y="295" text-anchor="middle">definition</text></g>
  <path d="M232 242 C 266 242, 262 64, 296 64" class="dg-line" :class="$clicks >= 1 && $clicks <= 2 ? 'v' : 'g'"/>
  <path d="M232 290 C 266 290, 262 206, 296 206" class="dg-line" :class="$clicks >= 3 ? 'v' : 'g'"/>
  <text x="310" y="70" class="dg-cap" :class="{ 'dg-violet': $clicks >= 1 && $clicks <= 2 }">THE BRIEF</text>
  <text x="420" y="70" class="dg-note" style="font-size:15px">the main agent writes it, every call</text>
  <g v-for="(r, i) in [['TASK', 'Was order 5120 charged twice?'], ['INPUT', 'Order 5120: read the charges yourself']]" :key="r[0]" :style="{ opacity: $clicks >= i + 1 ? 1 : 0, transition: 'opacity 0.4s' }">
    <text x="310" :y="112 + i * 40" class="dg-cap" :style="{ fill: $clicks === i + 1 ? '#543edc' : '#8a88a3' }">{{ r[0] }}</text>
    <text x="400" :y="112 + i * 40" style="font-size:19px">{{ r[1] }}</text>
  </g>
  <text x="310" y="212" class="dg-cap" :class="{ 'dg-violet': $clicks >= 3 }">THE DEFINITION</text>
  <text x="452" y="212" class="dg-note" style="font-size:15px">you write it once</text>
  <g v-for="(r, i) in [['LIMITS', 'Read charges, never refund'], ['RETURN', 'One finding, with the record IDs']]" :key="r[0]" :style="{ opacity: $clicks >= i + 3 ? 1 : 0, transition: 'opacity 0.4s' }">
    <text x="310" :y="254 + i * 40" class="dg-cap" :style="{ fill: $clicks === i + 3 ? '#543edc' : '#8a88a3' }">{{ r[0] }}</text>
    <text x="400" :y="254 + i * 40" style="font-size:19px">{{ r[1] }}</text>
  </g>
</svg>

<p v-click="2" class="sm-say" style="margin-top: 14px">Point it at the data, don't retell it.</p>

<!--
~2.5 min. This is the subagent's context window when it starts. Two things are in it, and nothing else: none of the conversation with the customer, none of the other investigations, none of the main agent's hunches. The isolation that protects the main agent also means the subagent knows only these two.

The brief changes with every call, and the main agent writes it. The definition stays the same, and you write it once.

[click] Task: one bounded question, with the issue and the order it is about. The main agent tells it which order: it worked that out from the ticket before splitting. Part 3 comes back to that step.
[click] Input: point at the original data and let the subagent read it itself. The most common mistake: the main agent retells the data in the brief to "save" the subagent work. A retelling can drop the one detail that matters: "the customer was charged 64 euro, check whether that's a duplicate" leaves out the second charge, two minutes later, that the subagent would have found in the raw charges.
[click] Limits, in the definition: what it must not do. It reads charges; it never refunds. The prompt only asks; the tool list in the definition decides what it can actually do, and this one only has find_charges.
[click] Return, in the definition: the exact shape of the answer. That is the next slide.

Design both sides like an interface. The description in the definition tells the main agent when to call the subagent and what to pass it, the same way a skill's description decides when the skill loads. If the main agent keeps sending the wrong input, fix the description.

Phil Schmid puts it as: share context by communicating, don't communicate by sharing context. https://www.philschmid.de/context-engineering-part-2
Card structure adapted from the subagents client workshop (Ege, Jan) and the Agent Skills workshop failure-triage skill.
-->

---
layout: default
title: Only the finding comes back
label: 'Designing a subagent'
class: sm
---

# Only the finding comes back

<div style="display: grid; grid-template-columns: 1fr 56px 1.1fr; align-items: center; margin-top: 10px">
  <div style="min-width: 0">
    <div class="sm-cap" style="margin-bottom: 8px">What the subagent read</div>
    <div class="sm-raw">
      <p>tx_88120  5120  charge  64 €  12 Mar 10:02</p>
      <p>tx_88121  5120  auth    64 €  12 Mar 10:02</p>
      <p>tx_88175  5120  charge  64 €  12 Mar 10:04</p>
      <p>...</p>
      <p>tx_90311  5133  charge  49 €  14 Mar 18:20</p>
      <p>...</p>
      <b>162 records read</b>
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
  "issue": "double charge, order 5120",
  "found": "64 € charged twice, 2 min apart",
  "evidence": ["tx_88120", "tx_88175"],
  "propose": "refund tx_88175, 64 €"
}
```

  </div>
</div>

<p class="sm-say" style="margin-top: 24px">Ask for the record IDs, so the main agent can check each claim.</p>

<!--
~2 min. The other side of the boundary: the final reply is the only thing that crosses back, so design it. The payment subagent read 162 records. The main agent gets one finding: what it found and what it proposes.

Define the return as precisely as you would an API response: fields, types, what "propose" may contain (an action and an amount, never an action already taken). A structured return is easy to merge across several subagents and easy to check. The charger, parcel and payment findings have the same shape, so the main agent can lay them side by side and decide one resolution.

Include evidence: here the transaction IDs. The main agent, and you, can look them up instead of trusting the summary. Note the second line of the raw records: tx_88121 is an authorisation, not a charge. Card payments often show one, and a careless check counts it as a third charge. The subagent left it out. A good addition: "what you dropped and why".

When the findings are too long for a few lines, have the subagent write them to a file and return the path plus a short summary. The main agent reads the file only if it needs to, and so can a later subagent. The case notes work the same way.

Bridge: records are one heavy input. Photos are another.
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
  <text x="0" y="40" class="dg-serif" style="font-size:20px">“My kettle arrived broken.</text>
  <text x="0" y="66" class="dg-serif" style="font-size:20px">Photos attached.”</text>
  <IxGlyph kind="head" :x="60" :y="150" :s="2" />
  <text x="60" y="198" text-anchor="middle" class="dg-note">customer</text>
  <path d="M98 150 H232" class="dg-line" marker-end="url(#arr-s10)"/>
  <IxGlyph kind="agent" :x="290" :y="150" :s="2.6" />
  <text x="290" y="210" text-anchor="middle" class="dg-b">main agent</text>
  <text x="290" y="230" text-anchor="middle" class="dg-note">text only</text>
  <path d="M330 134 H494" class="dg-line" marker-end="url(#arr-s10)"/>
  <text x="412" y="122" text-anchor="middle" class="dg-note">what is damaged?</text>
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
  <text x="746" y="182" text-anchor="middle" class="dg-b dg-violet">photos stay here</text>
</svg>

<p class="sm-say" style="margin-top: 18px">Photos, PDFs, audio: read them in a subagent, send back text.</p>

<!--
~1.5 min. The finding slide was raw records in, short text out. The same boundary works for any heavy input, also images.

Another ticket: a customer reports a broken kettle and attaches six photos of the box, the jug and the base. The agent needs to know what the photos show, because the policies treat the two cases differently: is the box damaged too (likely in transit, a claim with the carrier) or only the kettle (likely packing)? Images are expensive and noisy in a context window, so the main agent never sees them. It delegates to a subagent on a smaller multimodal model, which looks at the photos and returns a text answer with photo references. Same pattern as the investigations: heavy input in, short text out. The same works for PDFs (an invoice), audio (a voicemail) or large query results.

From practice: we built the same pattern for an assistant that answers questions about internal documents, many of them slide decks. A vision subagent on a smaller model reads the slides; the main agent only sees text.

Bridge: the vision subagent runs on a different model than the main agent. Picking tools and model per agent is the next slide.
-->

---
layout: default
title: Give each subagent its own tools and model
label: 'Designing a subagent'
class: sm
clicks: 2
---

# Give each subagent its own tools and model

<svg class="dg" viewBox="0 0 868 282" style="margin-top: 14px">
  <rect x="0" y="6" width="330" height="270" rx="12" class="ix-tag"/>
  <IxGlyph kind="agent" :x="40" :y="46" :s="1.6" />
  <text x="72" y="40" class="dg-b" style="font-size:19px">main agent</text>
  <rect x="72" y="52" width="118" height="26" rx="13" :style="{ fill: $clicks === 2 ? '#080635' : '#e4e3ec', transition: 'fill 0.4s' }"/>
  <text x="131" y="70" text-anchor="middle" class="dg-b" :style="{ fontSize: '14px', fill: $clicks === 2 ? '#fff' : '#080635', transition: 'fill 0.4s' }">large model</text>
  <g v-for="(t, i) in ['read_orders', 'shipment', 'find_charges', 'refund', 'ship', 'cancel']" :key="t" class="dg-slab">
    <rect :x="18 + (i % 2) * 152" :y="104 + Math.floor(i / 2) * 46" width="140" height="36" rx="6"/>
    <text :x="88 + (i % 2) * 152" :y="127 + Math.floor(i / 2) * 46" text-anchor="middle" style="font-family:ui-monospace,Menlo,monospace;font-size:14px">{{ t }}</text>
  </g>
  <text x="18" y="258" class="dg-note" style="font-size:14px">every tool, also the ones that act</text>
  <DgArrow v-for="y in [46, 140, 234]" :key="y" :d="`M336 140 C 366 140, 366 ${y}, 398 ${y}`" tone="grey" />
  <g v-for="(s, i) in [['charger', 'read_orders'], ['parcel', 'shipment'], ['payment', 'find_charges']]" :key="s[0]">
    <rect x="404" :y="6 + i * 94" width="464" height="80" rx="8" class="ix-tag"/><rect x="404" :y="6 + i * 94" width="4" height="80" class="ix-bar"/>
    <IxGlyph kind="agent" :x="438" :y="46 + i * 94" :s="1.2" />
    <text x="466" :y="42 + i * 94" class="dg-b" style="font-size:17px">{{ s[0] }}</text>
    <text x="466" :y="63 + i * 94" class="dg-note" style="font-size:13px">subagent</text>
    <g :class="$clicks === 1 ? 'dg-slab-v' : 'dg-slab'"><rect x="566" :y="28 + i * 94" width="150" height="36" rx="6"/><text x="641" :y="51 + i * 94" text-anchor="middle" style="font-family:ui-monospace,Menlo,monospace;font-size:14px">{{ s[1] }}</text></g>
    <rect x="734" :y="33 + i * 94" width="118" height="26" rx="13" :style="{ fill: $clicks === 2 ? '#543edc' : '#e4e3ec', transition: 'fill 0.4s' }"/>
    <text x="793" :y="51 + i * 94" text-anchor="middle" class="dg-b" :style="{ fontSize: '14px', fill: $clicks === 2 ? '#fff' : '#080635', transition: 'fill 0.4s' }">small model</text>
  </g>
</svg>

<div style="display: grid; grid-template-columns: 1fr 1fr; gap: 28px; margin-top: 18px">
  <div v-click="1"><div class="sm-tag" :class="{ 'ix-done': $clicks > 1 }"><b>One read tool each</b><span>None can refund, whatever the prompt says</span></div></div>
  <div v-click="2"><div class="sm-tag"><b>Small models for narrow work</b><span>The strongest model plans and combines</span></div></div>
</div>

<!--
~1.5 min. Because each subagent runs its own loop, you choose its tools and its model per subagent.

Left: the main agent keeps every tool, also the ones that act: refund, ship, cancel. Right: the three subagents.

[click] Tools: each subagent gets only the read tool of its own system: read_orders for the charger, shipment for the parcel, find_charges for the payment. None can refund, cancel or ship. That limit is enforced by the harness, because the tool is not in the subagent's list, not by asking nicely in the prompt.

[click] Model: the subagents do narrow work (check 150 records against a few rules), so a small, cheap model is enough. The photo check from the previous slide is the same: a small multimodal model. The main agent plans and combines, so it gets the strongest model. A common setup: Opus for the main conversation, Haiku or Sonnet for subagents. Uber reports that defaulting subagents to a cheaper model was one of their most effective levers on token cost: https://www.uber.com/us/en/blog/efficient-software-factory

Model split as in the TechEx session "Building an AI Agent with Subagents and Skills" (Jesús, Jonny): https://www.youtube.com/watch?v=KExht8wZ2Ng

Bridge: that is one subagent designed. Now the work gets split across several. Where do you cut?
-->

---
layout: default
title: Split where each piece stands on its own
label: 'Splitting the work'
class: sm
clicks: 4
---

# Split where each piece stands on its own

<p class="sm-ask" style="font-size: 21px">“Why did refunds jump last week?” <span style="font-family: 'DM Sans', sans-serif; font-weight: 400; font-size: 17px; color: #8a88a3">600 tickets to read</span></p>

<div style="display: flex; flex-direction: column; gap: 12px; margin-top: 14px">
  <div v-click="1"><div :class="{ 'ix-done': $clicks > 1 }" style="display: grid; grid-template-columns: 400px 1fr; gap: 28px; align-items: center">
    <svg class="dg" viewBox="0 0 400 70">
      <rect x="2" y="4" width="396" height="62" rx="10" class="dg-window"/>
      <g class="dg-slab-s"><rect v-for="k in 18" :key="k" :x="14 + (k - 1) * 21" y="16" width="16" height="38" rx="3"/></g>
    </svg>
    <div class="sm-tag sm-plain"><b>One subagent, all 600 tickets</b><span>✗ Its context fills up, like the main agent's did</span></div>
  </div></div>
  <div v-click="2"><div :class="{ 'ix-done': $clicks > 2 }" style="display: grid; grid-template-columns: 400px 1fr; gap: 28px; align-items: center">
    <svg class="dg" viewBox="0 0 400 70">
      <g v-for="(s, i) in ['1–100', '101–200', '…', '501–600']" :key="s">
        <rect :x="2 + i * 100" y="4" width="94" height="62" rx="9" class="dg-window"/>
        <rect v-for="k in 4" :key="k" :x="10 + i * 100 + (k - 1) * 20" y="14" width="16" height="26" rx="3" :style="{ fill: k === (i % 4) + 1 ? '#543edc' : '#eeedf3' }"/>
        <text :x="49 + i * 100" y="58" text-anchor="middle" style="font-size:13px">{{ s }}</text>
      </g>
    </svg>
    <div class="sm-tag sm-plain"><b>One per 100 tickets</b><span>✗ Each sees a few late parcels, never the pattern</span></div>
  </div></div>
  <div v-click="3" style="display: grid; grid-template-columns: 400px 1fr; gap: 28px; align-items: center">
    <svg class="dg" viewBox="0 0 400 70">
      <g v-for="(s, i) in ['late parcels', 'missing items', 'double charges']" :key="s">
        <rect :x="2 + i * 134" y="4" width="128" height="62" rx="10" class="dg-window"/>
        <g :class="i === 0 ? 'dg-slab-v' : 'dg-slab-s'"><rect :x="10 + i * 134" y="16" width="112" height="38" rx="5"/><text :x="66 + i * 134" y="40" text-anchor="middle" style="font-size:14px">{{ s }}</text></g>
      </g>
    </svg>
    <div class="sm-tag"><b style="color: #543edc">One per kind of issue</b><span>✓ All 70 late parcels together: one depot</span></div>
  </div>
</div>

<p v-click="4" class="sm-say" style="margin-top: 20px">Cut along the work, not along the size.</p>

<!--
~2 min. Where you cut the work is a design decision, and it is yours. To see it clearly, step away from the single ticket for a moment. The support team asks the agent a bigger question: why did refunds jump last week? That means reading the week's 600 tickets. Three ways to split that.

[click] One subagent for all 600: the main context stays clean, but the subagent's own context fills up exactly like the main agent's did on the first slide. Nothing gained.

[click] Cut by size: six subagents, 100 tickets each, the way you would chunk a long log every 500 lines. It looks fair, but the cut has nothing to do with the work. The late parcels (in violet) are spread over every slice: each subagent sees ten or so, and each reports "a few late deliveries, nothing special". Nobody sees that they all went through the same depot.

[click] Cut by kind of issue: one subagent for the late parcels, one for missing items, one for double charges. The late-parcel subagent reads all 70 of them together, and the pattern jumps out: one depot. Each subagent can judge its piece on its own, and the main agent combines three findings into one answer.

[click] The rule: cut along the work, not along the size. Keep together what must be read together, and cut where each piece can be judged alone.

The same with logs: one subagent per failed pipeline, not one per 500 lines of log. And with a slide deck: one per section, not one per slide. On our ticket the cut was per issue for the same reason, after one small step: the customer wrote "I was charged twice" without the order, so the main agent first decides that it is 5120 and puts that in the payment brief. You make independent pieces by deciding what they share before you split.

Bridge: back to the ticket, cut per issue: three subagents run at once. Then the main agent combines what they find.
-->

---
layout: default
title: Fan out, then let the main agent connect the dots
label: 'Splitting the work'
class: sm
clicks: 2
---

# Fan out, then let the main agent connect the dots

<svg class="dg" viewBox="0 0 868 290">
  <IxGlyph kind="agent" :x="50" :y="140" :s="2.2" />
  <text x="50" y="194" text-anchor="middle" class="dg-b">main agent</text>
  <DgArrow v-for="y in [44, 140, 236]" :key="'b' + y" :d="`M84 140 C 130 140, 140 ${y}, 196 ${y}`" />
  <text x="140" y="20" text-anchor="middle" class="dg-note" style="font-size:14px">brief</text>
  <g v-for="(s, i) in ['charger', 'parcel', 'payment']" :key="s">
    <rect x="202" :y="12 + i * 96" width="170" height="64" rx="8" class="ix-tag"/><rect x="202" :y="12 + i * 96" width="4" height="64" class="ix-bar" style="fill:#080635"/>
    <IxGlyph kind="agent" :x="232" :y="44 + i * 96" :s="1" />
    <text x="256" :y="50 + i * 96" class="dg-b" style="font-size:17px">{{ s }}</text>
  </g>
  <DgArrow v-for="y in [44, 140, 236]" :key="'f' + y" :d="`M376 ${y} H404`" tone="violet" />
  <g v-for="(f, i) in [['send a new charger'], ['refund 49 €, or wait', 'and refund 4.99 €'], ['refund 64 €']]" :key="i">
    <DgTag :x="408" :y="12 + i * 96" :w="234" :h="64" :lines="f" :size="16" hi />
  </g>
  <text x="525" y="4" text-anchor="middle" class="dg-note" style="font-size:14px">finding</text>
  <DgArrow v-for="y in [44, 140, 236]" :key="'c' + y" :d="`M646 ${y} C 700 ${y}, 712 120, 752 120`" tone="violet" />
  <IxGlyph kind="agent" :x="790" :y="120" :s="2.2" />
  <text x="790" y="174" text-anchor="middle" class="dg-b">main agent</text>
  <g :style="{ opacity: $clicks === 1 ? 1 : 0, transition: 'opacity 0.4s' }">
    <text x="790" y="214" text-anchor="middle" class="dg-b" style="font-size:16px">64 € + 49 € = 113 €</text>
    <text x="790" y="236" text-anchor="middle" class="dg-note" style="font-size:14px">over the 100 € limit</text>
  </g>
  <g :style="{ opacity: $clicks >= 2 ? 1 : 0, transition: 'opacity 0.4s' }">
    <text x="790" y="214" text-anchor="middle" class="dg-b dg-violet" style="font-size:16px">64 € + 4.99 €</text>
    <text x="790" y="236" text-anchor="middle" class="dg-note" style="font-size:14px">within the limit</text>
  </g>
</svg>

<p v-click="2" class="sm-say" style="margin-top: 14px">Ask each subagent for alternatives, so the main agent can combine them.</p>

<!--
~2 min. Once each issue has its order, the three investigations do not depend on each other, so the main agent starts all three at once (in Claude Code: several Agent calls in one message). Each comes back with a finding that proposes what to do.

The payment subagent: refund the duplicate charge, 64 euro. The parcel subagent: order 5133, a 49 euro blender, is stuck at a depot; cancel it and refund 49 euro, or wait, because the carrier says Friday, and refund the 4.99 euro shipping. The charger subagent: send a new charger.

[click] Each finding is right on its own. But the store's rule: the agent may refund up to 100 euro per ticket; above that, a person approves. Both first proposals together make 113 euro. Neither subagent could see that, because neither saw the other's finding. Only the main agent sees all three.

[click] So the main agent combines them: it refunds the duplicate charge and takes the parcel's second proposal, 68.99 euro in total, within the limit. The charger goes out from the warehouse the stock check finds.

That is what the combining step is for, and why a finding should propose more than one way out: the alternatives let the main agent repair what the split could not see, without investigating again.

This is fan-out and synthesise, one of six workflow patterns in Anthropic's "A harness for every task": https://claude.com/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code

Bridge: that is how to build it. Part 3: when is it worth it?
-->

---
layout: section
class: course-divider
title: "Subagents · When to delegate"
---

<p class="section-index">Subagents · Part 3 of 3</p>

# When to delegate

<!--
Part 3 of 3, about 13.5 min: which work to delegate and which to keep, where subagents sit among multi-agent systems, when splitting hurts, and when a workflow is enough. Then four questions to decide, back to the ticket, and the real test: compare with one agent on the same tickets.

What to remember from this part: delegate side tasks and keep the chain of dependent steps; split independent parts, not a chain; use a workflow when code can fix the steps; and in the end, measure it: keep the subagents only where they beat one agent on your own tickets.
-->

---
layout: default
title: Delegate side tasks, keep the reasoning chain
label: 'When to delegate'
class: sm
clicks: 2
---

# Delegate side tasks, keep the reasoning chain

<p class="sm-ask" style="font-size: 21px">“Order 5120 came without the charger, 5133 is late, and I was charged twice.”</p>

<svg class="dg" viewBox="0 0 868 292" style="margin-top: 4px">
  <defs>
    <marker id="arr-s04" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <IxGlyph kind="agent" :x="22" :y="70" :s="1.3" />
  <text x="2" y="106" class="dg-note">main agent</text>
  <path d="M46 70 H848" class="dg-line" style="stroke-width:3" marker-end="url(#arr-s04)"/>
  <g style="fill:#5f5b78">
    <text x="180" y="108" text-anchor="middle" class="dg-b" style="font-size:14px;fill:inherit">3 issues, 2 orders</text>
    <text x="180" y="128" text-anchor="middle" style="font-size:14px;fill:inherit">in the case notes</text>
  </g>
  <g v-click="1"><g :class="{ 'ix-done': $clicks > 1 }">
    <path d="M390 84 C 390 130, 290 120, 290 150 M390 84 V150 M390 84 C 390 130, 490 120, 490 150" :class="$clicks === 1 ? 'dg-line v dash' : 'dg-line g dash'"/>
    <g :style="{ transform: $clicks >= 1 ? 'none' : 'translateY(40px)', transition: 'transform 0.6s ease-out 0.3s' }"><circle cx="390" cy="110" r="11" :style="{ fill: $clicks === 1 ? '#543edc' : '#b4b2c6' }"/><path d="M385 110 l3.5 3.5 l6.5 -7" style="fill:none;stroke:#fff;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round"/></g>
    <g v-for="(name, i) in ['charger', 'parcel', 'payment']" :key="name">
      <rect :x="245 + i * 100" y="150" width="90" height="56" rx="6" class="ix-tag"/><rect :x="245 + i * 100" y="150" width="4" height="56" class="ix-bar"/>
      <text :x="292 + i * 100" y="175" text-anchor="middle" class="dg-b" style="font-size:15px">{{ name }}</text>
      <text :x="292 + i * 100" y="195" text-anchor="middle" class="dg-note">subagent</text>
    </g>
  </g></g>
  <g v-click="2"><g :class="{ 'ix-done': $clicks > 2 }">
    <path d="M640 84 V150" :class="$clicks === 2 ? 'dg-line v dash' : 'dg-line g dash'"/>
    <g :style="{ transform: $clicks >= 2 ? 'none' : 'translateY(34px)', transition: 'transform 0.6s ease-out 0.3s' }"><circle cx="640" cy="118" r="11" :style="{ fill: $clicks === 2 ? '#543edc' : '#b4b2c6' }"/><path d="M635 118 l3.5 3.5 l6.5 -7" style="fill:none;stroke:#fff;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round"/></g>
    <rect x="560" y="150" width="160" height="56" rx="6" class="ix-tag"/><rect x="560" y="150" width="4" height="56" class="ix-bar"/>
    <text x="642" y="175" text-anchor="middle" class="dg-b">check stock</text>
    <text x="642" y="195" text-anchor="middle" class="dg-note">subagent</text>
  </g></g>
  <g v-for="(step, i) in ['split the issues', 'investigate', 'decide resolution', 'write the reply']" :key="step">
    <circle :cx="[180, 390, 640, 790][i]" cy="70" r="14" fill="#080635"/>
    <text :x="[180, 390, 640, 790][i]" y="75" text-anchor="middle" style="fill:#fff;font-weight:700;font-size:14px">{{ i + 1 }}</text>
    <text :x="[180, 390, 640, 790][i]" y="38" text-anchor="middle" class="dg-b" style="font-size:16px">{{ step }}</text>
  </g>
  <path d="M20 246 H58" class="dg-line" style="stroke-width:3"/>
  <text x="72" y="251" style="font-size:16px"><tspan class="dg-b">The chain</tspan><tspan dx="10" style="fill:#5f5b78">each step depends on the last: it stays with the main agent</tspan></text>
  <g v-click="1">
    <path d="M20 280 H58" class="dg-line v dash"/>
    <text x="72" y="285" style="font-size:16px"><tspan class="dg-b">Side tasks</tspan><tspan dx="10" style="fill:#5f5b78">need only a brief and send back only a result (✓): they go to subagents</tspan></text>
  </g>
</svg>


<!--
~2.5 min. The chapter opened with the trade: isolation buys a clean context and costs a handoff. So which pieces of a task are worth a handoff?

Same ticket. The main agent works through a chain: split the ticket into issues, investigate them, decide the resolution, write the reply. Each step depends on what the previous one decided. That chain stays with the main agent, because each step needs everything decided so far. Handing a step of the chain to a subagent would mean squeezing everything decided so far into a brief, and the brief is where things get lost.

Step 1 is small but it matters: the customer wrote "I was charged twice" without saying for which order. The main agent works out that the charger and the double charge are about 5120 and the late parcel is 5133, and writes that to the case notes. Without it, the payment investigation would not know which order to check.

Expect this question from the room, and if nobody asks, ask it yourself: "Doesn't the double charge depend on the missing charger?" The decisions do: if the store refunds money for both, the refunds have to fit the store's rules together. The investigations don't, as long as they know which order each issue is about. You don't find independent pieces lying around; you make them, by deciding what they share before you split.

[click] Step 2 holds three self-contained pieces: the charger, parcel and payment investigations. With the orders fixed in step 1, they don't need each other, so they go out at the same time, as on the fan-out slides. Each brief carries the issue and its order; only the finding comes back. The ✓ is the finding coming back into the chain.
[click] Step 3 holds another one: "find a warehouse that has the charger in stock and can ship it tomorrow". It can only start once the main agent has decided to send the missing charger, but then it is self-contained: the brief carries the item and the customer's address. One subagent, then the main agent continues.
Deciding and writing stay in the main agent: deciding is where the trade-offs between the findings happen (the 113 euro on the fan-out slide), and the reply is the decision the whole chain led to.

The test for a side task: it needs only a brief, and the main agent needs only its result. Two slides on, a study shows what happens when you split the chain itself instead.

Cognition makes the same argument in "Don't build multi-agents" and still accepts subagents that only answer a question: https://cognition.ai/blog/dont-build-multi-agents
Anthropic describes subagents the same way in "Effective context engineering for AI agents": a subagent explores with tens of thousands of tokens and returns a condensed summary. https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents

The other classic side task: a second opinion. A reviewer subagent does not carry the main agent's reasoning, so it does not inherit its blind spots. It can still miss the same thing, so combine it with tests.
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
~1.5 min. Step back and name what we built in Part 2: four agents working on one task.

A multi-agent system is any setup where several agents, each with its own context, work on one task. Google Research uses four shapes, and their benchmark of these shapes is the next slide:

- Independent: agents work in parallel without talking, and their outputs are merged at the end. Simple, but nobody checks anyone: in Google's study this shape amplified errors by 17x.
- Centralized: one orchestrator delegates and combines. This is what subagents are, and what this chapter is about. The main agent is the orchestrator.
- Decentralized: peers message each other directly to share information or reach consensus, for example debate setups or agent-to-agent handoffs.
- Hybrid: an orchestrator, and the workers can also talk to each other, for example agent teams where a lead coordinates teammates that message each other.

Why we focus on centralized: it is the easiest to reason about, debug and control, because every result passes through one place. Start there and move to the others only when you have a reason.

Bridge: Google measured these shapes against a single agent. Whether splitting helps depends on the shape of the work.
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
  <text x="0" y="66" class="dg-cap">FINANCIAL ANALYSIS</text>
  <text x="0" y="94" class="dg-b" style="font-size:19px">Independent parts</text>
  <text x="0" y="118" class="dg-note">Each needs nothing</text>
  <text x="0" y="138" class="dg-note">from the others</text>
  <IxGlyph kind="agent" :x="236" :y="96" :s="1.6" />
  <path v-for="d in ['M258 96 C 282 96, 286 56, 310 56', 'M258 96 H310', 'M258 96 C 282 96, 286 136, 310 136']" :key="d" :d="d" class="dg-line v" marker-end="url(#arrv-s15)"/>
  <g v-for="(part, i) in ['revenue trends', 'cost structures', 'market comparisons']" :key="part" class="dg-slab-v"><rect x="316" :y="42 + i * 40" width="176" height="28" rx="5"/><text x="404" :y="61 + i * 40" text-anchor="middle" style="font-size:14px">{{ part }}</text></g>
  <path v-for="d in ['M496 56 C 520 56, 524 96, 548 96', 'M496 96 H548', 'M496 136 C 520 136, 524 96, 548 96']" :key="d" :d="d" class="dg-line v" marker-end="url(#arrv-s15)"/>
  <IxGlyph kind="agent" :x="574" :y="96" :s="1.6" />
  <g v-click="2">
    <text x="868" y="104" text-anchor="end" class="dg-serif dg-violet" style="font-size:32px">up to +81%</text>
  </g>
  <path d="M0 178 H868" style="stroke:#e4e3ec;stroke-width:1.5"/>
  <g v-click="1">
    <text x="0" y="216" class="dg-cap">PLANNING: CRAFTING IN MINECRAFT</text>
    <text x="0" y="244" class="dg-b" style="font-size:19px">A chain split</text>
    <text x="0" y="268" class="dg-b" style="font-size:19px">across agents</text>
    <text x="0" y="292" class="dg-note">Each step needs what</text>
    <text x="0" y="312" class="dg-note">the last one left</text>
    <g v-for="(step, i) in ['check inventory', 'craft the parts', 'craft the item']" :key="step">
      <IxGlyph kind="agent" :x="276 + i * 150" :y="252" :s="1.4" />
      <text :x="276 + i * 150" :y="296" text-anchor="middle" style="font-size:15px">{{ step }}</text>
      <g v-if="i < 2">
        <path :d="`M${298 + i * 150} 252 H${404 + i * 150}`" class="dg-line g dash" marker-end="url(#arrg-s15)"/>
        <text :x="351 + i * 150" y="242" text-anchor="middle" class="dg-note" style="font-size:13px">message</text>
      </g>
    </g>
  </g>
  <g v-click="2">
    <text x="868" y="260" text-anchor="end" class="dg-serif" style="font-size:32px">−39 to −70%</text>
  </g>
</svg>

<p class="sm-src">Benchmark results from Google Research, <a href="https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/">Towards a science of scaling agent systems</a>, January 2026</p>

<!--
~2 min. Does splitting help at all? Google Research tested it: the same tasks, run by one agent and by the multi-agent shapes from the previous slide. The answer depends on the shape of the work.

Top: financial analysis (the Finance-Agent benchmark). The work splits into parts that don't need each other. Google's own example: separate agents analyse revenue trends, cost structures and market comparisons at the same time, and one agent combines what they found.

[click] Bottom: planning (the PlanCraft benchmark), crafting items in Minecraft. Every step depends on the one before: what you can craft next depends on what the last step left in the inventory. Split that across agents and every arrow is a message that has to carry the whole state. Google's explanation: the communication overhead fragmented the reasoning and left too little budget for the task itself.

[click] The results. Financial analysis: the best multi-agent setup (centralized, one agent coordinating the others) beat a single agent by 81%. Planning: every multi-agent setup did worse, by 39 to 70%. Google's summary: coordination helps on parallel tasks and hurts on sequential ones.

Subagents are not bad at sequential work: splitting a chain across agents is. That is why our support agent keeps its chain of decisions in the main agent and sends out only the investigations.

These are benchmark numbers on specific tasks, not a forecast for your use case. Paper: https://arxiv.org/abs/2512.08296
Benchmark first shown in the subagents client workshop (Ege, Jan).

Bridge: before splitting anything, one more choice.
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
    <rect x="0" y="106" width="104" height="48" rx="8"/><text x="52" y="135" text-anchor="middle" style="font-family:ui-monospace,Menlo,monospace">classify</text>
    <rect x="144" y="106" width="116" height="48" rx="8"/><text x="202" y="135" text-anchor="middle" style="font-family:ui-monospace,Menlo,monospace">check</text>
    <rect x="300" y="106" width="110" height="48" rx="8"/><text x="355" y="135" text-anchor="middle" style="font-family:ui-monospace,Menlo,monospace">reply</text>
  </g>
  <path d="M106 130 H136" class="dg-line" marker-end="url(#arr-s16)"/>
  <path d="M262 130 H292" class="dg-line" marker-end="url(#arr-s16)"/>
  <text x="0" y="214" style="font-size:16px;fill:#5f5b78">Support as a workflow: code routes each issue</text>
  <text x="0" y="236" style="font-size:16px;fill:#5f5b78">to a fixed check, one model call per finding</text>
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
  <text x="474" y="214" style="font-size:16px;fill:#5f5b78">Support as an agent: it decides what to check,</text>
  <text x="474" y="236" style="font-size:16px;fill:#5f5b78">what to delegate and when it is done</text>
  <path d="M474 278 H868" style="stroke:#e4e3ec;stroke-width:1.5"/>
  <text x="474" y="314" class="dg-b" style="font-size:18px">Use it when the next step depends</text>
  <text x="474" y="338" class="dg-b" style="font-size:18px">on what it finds</text>
</svg>

<!--
~1.5 min. One more choice comes before all of this: do you need an agent at all?

Anthropic's definitions from "Building effective agents": a workflow is LLM calls orchestrated through predefined code paths. An agent is an LLM that directs its own process and tool use. https://www.anthropic.com/engineering/building-effective-agents

Workflow: if the steps are fixed, write them in code. A chain of calls for sequential steps (Anthropic calls it prompt chaining), a for-loop for parallel parts. Each call has its own context, so you get context isolation too, and you design every handoff yourself. Our ticket could almost be a workflow: the issue types are known (missing item, late parcel, double charge), and once each issue has its order, code can run the three checks and ask the model for one finding per check.

Agent: if the next step depends on what it finds, the model has to decide. That is where subagents come in: the agent keeps the chain and delegates the side tasks it discovers along the way. An open ticket like "something is off with my last few orders" needs that: what to check depends on what the first checks return.

Rule of thumb: start with the simplest shape that works. Add an agent where the model really has to decide, and subagents where the agent finds self-contained work.

Bridge: four questions put this part together.
-->

---
layout: default
title: Four questions decide if work goes to a subagent
label: 'When to delegate'
class: sm
clicks: 4
---

# Four questions decide if work goes to a subagent

<svg class="dg" viewBox="0 0 868 318" style="margin-top: 0.6rem">
  <g class="dg-slab-s"><rect x="20" y="0" width="130" height="30" rx="15"/><text x="85" y="20" text-anchor="middle" style="font-size:14px">a piece of work</text></g>
  <DgArrow d="M85 30 V58" tone="grey" />
  <g v-for="(q, i) in [['Must the model', 'pick the steps?', 'fixed checks per issue'], ['Needs only', 'the result?', 'deciding the refund'], ['A brief carries', 'all it needs?', 'a step of the chain'], ['Big, heavy', 'or parallel?', 'one delivery date']]" :key="i" :style="{ opacity: $clicks >= i ? 1 : 0, transition: 'opacity 0.4s' }">
    <template v-if="i > 0">
      <DgArrow :d="`M${i * 180 - 20} 115 H${i * 180 + 8}`" tone="grey" />
      <text :x="i * 180 - 6" y="106" text-anchor="middle" class="dg-note" style="font-size:13px">yes</text>
    </template>
    <polygon :points="`${85 + i * 180},60 ${160 + i * 180},115 ${85 + i * 180},170 ${10 + i * 180},115`" style="fill:#fff;stroke:#080635;stroke-width:1.5"/>
    <text :x="85 + i * 180" y="112" text-anchor="middle" class="dg-b" style="font-size:14px">{{ q[0] }}</text>
    <text :x="85 + i * 180" y="130" text-anchor="middle" class="dg-b" style="font-size:14px">{{ q[1] }}</text>
    <DgArrow :d="`M${85 + i * 180} 170 V218`" :tone="i === 0 ? 'grey' : 'navy'" />
    <text :x="95 + i * 180" y="198" class="dg-note" style="font-size:13px">no</text>
    <text :x="85 + i * 180" y="300" text-anchor="middle" class="dg-note" style="font-size:13px">{{ q[2] }}</text>
  </g>
  <g class="dg-slab-s"><rect x="10" y="220" width="150" height="50" rx="8"/><text x="85" y="251" text-anchor="middle" style="font-size:18px">a workflow</text></g>
  <g :style="{ opacity: $clicks >= 1 ? 1 : 0, transition: 'opacity 0.4s' }">
    <g class="dg-slab"><rect x="190" y="220" height="50" rx="8" :style="{ width: [150, 150, 330, 510, 510][$clicks] + 'px', transition: 'width 0.4s' }"/><text :x="190 + [150, 150, 330, 510, 510][$clicks] / 2" y="251" text-anchor="middle" style="font-size:18px">{{ $clicks < 2 ? 'main agent' : 'keep it in the main agent' }}</text></g>
  </g>
  <g :style="{ opacity: $clicks >= 3 ? 1 : 0, transition: 'opacity 0.4s' }">
    <DgArrow d="M700 115 H726" tone="violet" />
    <text x="713" y="106" text-anchor="middle" class="dg-note" style="font-size:13px">yes</text>
    <g class="dg-slab-v"><rect x="728" y="88" width="136" height="54" rx="8"/><text x="796" y="121" text-anchor="middle" class="dg-b" style="font-size:18px">a subagent</text></g>
    <text x="796" y="166" text-anchor="middle" class="dg-note" style="font-size:13px">150 records to read</text>
  </g>
</svg>

<p v-click="4" class="sm-say" style="margin-top: 0.8rem">When in doubt, keep it in the main agent.</p>

<!--
~2.5 min. This part in four questions, for any piece of work your agent does. Left to right: a yes moves on, a no stops.

Must the model pick the steps? If you know the steps before you start, write them in code: a workflow, as on the previous slide. Fixed checks per issue type need no agent, so no subagents either; each model call already has its own context.

[click] Does the main agent need only the result? Deciding the refund is not a piece of work that returns a result: it is the main agent's own job, and the reply depends on it. Keep it.

[click] Can a brief carry everything it needs? A step of the chain needs everything decided so far, and that does not fit in a brief. Keep it in the main agent, or decide what the pieces share first, as with the orders in step 1 of the chain.

[click] Is it big, heavy or parallel? Big: 150 records for a few lines of finding. Heavy: six photos. Parallel: three investigations at once. If it is one delivery date, writing the brief costs more than looking it up: do it inline. Yes to all four: a subagent.

[click] Most work stays in the main agent. When in doubt, keep it there: a subagent you didn't need costs tokens and a handoff; a main agent that reads a little more costs some context.

Ask the room: which piece of your own agent's work passes all four?
-->

---
layout: default
title: 'Back to the ticket: findings, not records'
label: 'When to delegate'
class: sm
clicks: 2
---

# Back to the ticket: findings, not records

<svg class="dg" viewBox="0 0 868 330">
  <g v-for="(s, i) in [['charger', '150 records → 1 finding'], ['parcel', '150 records → 1 finding'], ['payment', '150 records → 1 finding'], ['stock check', 'after the decision']]" :key="s[0]">
    <rect x="0" :y="28 + i * 72" width="270" height="60" rx="8" class="ix-tag"/><rect x="0" :y="28 + i * 72" width="4" height="60" class="ix-bar"/>
    <IxGlyph kind="agent" :x="32" :y="58 + i * 72" :s="1" />
    <text x="56" :y="53 + i * 72" class="dg-b" style="font-size:16px">{{ s[0] }}</text>
    <text x="56" :y="74 + i * 72" class="dg-note" style="font-size:13px">{{ s[1] }}</text>
  </g>
  <text x="0" y="14" class="dg-cap">SUBAGENTS</text>
  <text x="435" y="14" text-anchor="middle" class="dg-cap">MAIN AGENT'S CONTEXT</text>
  <rect x="330" y="24" width="210" height="296" rx="12" class="dg-window"/>
  <g class="dg-slab"><rect x="342" y="284" width="186" height="26" rx="5"/><text x="435" y="302" text-anchor="middle">instructions</text><rect x="342" y="254" width="186" height="26" rx="5"/><text x="435" y="272" text-anchor="middle">tool list</text></g>
  <g class="dg-slab-s"><rect x="342" y="228" width="186" height="22" rx="5"/><text x="435" y="244" text-anchor="middle">ticket</text><rect x="342" y="202" width="186" height="22" rx="5"/><text x="435" y="218" text-anchor="middle">case notes</text></g>
  <g v-click="1">
    <DgArrow v-for="(y, i) in [58, 130, 202, 274]" :key="y" :d="`M276 ${y} C 312 ${y}, 300 ${128 + i * 20}, 336 ${128 + i * 20}`" tone="violet" />
    <g v-for="i in 4" :key="i" class="dg-slab-v"><rect x="342" :y="180 - (i - 1) * 20" width="186" height="16" rx="4"/><text x="435" :y="192 - (i - 1) * 20" text-anchor="middle" style="font-size:12.5px">finding</text></g>
  </g>
  <g v-click="2">
    <path d="M534 116 H566" class="dg-line v"/>
    <text x="580" y="112" class="dg-b dg-violet" style="font-size:17px">reply written</text>
    <text x="580" y="134" class="dg-note">with room to spare</text>
    <text x="580" y="190" class="dg-serif" style="font-size:18px">“We refund the double</text>
    <text x="580" y="214" class="dg-serif" style="font-size:18px">charge (64 €) and the</text>
    <text x="580" y="238" class="dg-serif" style="font-size:18px">shipping of 5133 (4.99 €).</text>
    <text x="580" y="262" class="dg-serif" style="font-size:18px">A new charger ships</text>
    <text x="580" y="286" class="dg-serif" style="font-size:18px">tomorrow.”</text>
  </g>
</svg>

<!--
~2 min. Back to the ticket from the first slide, with everything in place. Same context window, same picture: it fills from the floor up.

The main agent split the ticket and wrote the orders to the case notes. Left: the side tasks it handed off. Three investigations run in parallel on a small model, read only; each reads about 150 records. The stock check starts after the main agent decided to send the charger.

[click] What comes back is four findings of a few lines each, not the 450 records of the first slide. They land on top of the ticket and the case notes.

[click] So the reply gets written with most of the window still free, instead of at the end of a nearly full one. And it is right: the duplicate 64 euro and the 4.99 euro shipping of the late order, 68.99 euro within the 100 euro limit, and the charger ships tomorrow from the warehouse the stock check found. No mix-up between 5120 and 5133.

Deciding and writing stayed with the main agent; only the reading went out. The chapter in one line: delegate the work, keep the answer. Use a subagent when the main agent needs the result of a piece of work, not the work itself.

Bridge: that is one ticket. Does it hold over many?
-->

---
layout: default
title: Compare with one agent on the same tickets
label: 'When to delegate'
class: sm
clicks: 1
---

# Compare with one agent on the same tickets

<svg class="dg" viewBox="0 0 868 250" style="margin-top: 24px">
  <g v-for="k in 3" :key="k"><rect :x="4 + (k - 1) * 8" :y="84 + (k - 1) * 8" width="96" height="70" rx="6" style="fill:#fff;stroke:#b4b2c6;stroke-width:1.5"/></g>
  <text x="62" y="198" text-anchor="middle" class="dg-b" style="font-size:15px">the same</text>
  <text x="62" y="218" text-anchor="middle" class="dg-b" style="font-size:15px">real tickets</text>
  <DgArrow d="M124 128 C 150 128, 150 62, 178 62" />
  <DgArrow d="M124 128 C 150 128, 150 188, 178 188" />
  <rect x="184" y="30" width="256" height="64" rx="8" class="ix-tag"/><rect x="184" y="30" width="4" height="64" class="ix-bar" style="fill:#080635"/>
  <IxGlyph kind="agent" :x="220" :y="62" :s="1.2" />
  <text x="248" y="68" class="dg-b" style="font-size:17px">one agent</text>
  <rect x="184" y="156" width="256" height="64" rx="8" class="ix-tag"/><rect x="184" y="156" width="4" height="64" class="ix-bar"/>
  <IxGlyph kind="agent" :x="220" :y="188" :s="1.2" />
  <IxGlyph v-for="x in [252, 276, 300]" :key="x" kind="agent" :x="x" :y="188" :s="0.7" />
  <text x="322" y="194" class="dg-b" style="font-size:17px">+ subagents</text>
  <DgArrow d="M446 62 H486" tone="grey" />
  <DgArrow d="M446 188 H486" tone="grey" />
  <g v-for="(m, j) in ['QUALITY', 'TOKENS', 'TIME']" :key="m">
    <text :x="552 + j * 128" y="16" text-anchor="middle" class="dg-cap">{{ m }}</text>
    <g v-for="y in [32, 158]" :key="y">
      <rect :x="494 + j * 128" :y="y" width="116" height="60" rx="8" :style="{ fill: $clicks >= 1 ? '#f5f3fc' : '#f3f3f7', stroke: $clicks >= 1 ? '#543edc' : '#e4e3ec', strokeWidth: 1.5, transition: 'fill 0.4s, stroke 0.4s' }"/>
      <text :x="552 + j * 128" :y="y + 38" text-anchor="middle" class="dg-serif" :style="{ fontSize: '26px', fill: $clicks >= 1 ? '#543edc' : '#b4b2c6' }">?</text>
    </g>
  </g>
</svg>

<p v-click="1" class="sm-say" style="margin-top: 22px">Keep the subagents only where they beat one agent.</p>

<p v-click="1" class="ix-line" style="font-size: 19px; margin-top: 12px">Trace each subagent's brief, tool calls and finding, so you can see where a run went wrong.</p>

<!--
~1.5 min. One ticket came out right. Whether the subagents earn their place, you only see over many tickets. Everything in this part, the four questions and the Google numbers, tells you what is worth trying. This slide is what decides.

Run the same set of real tickets twice: once with one agent, once with the main agent and its subagents. Then compare three things. Quality: did it pick the right resolution and write the right reply? Tokens: how many did the whole run use, not only the main context? Time: how long from ticket to reply?

For scale on tokens: Anthropic measured about 4x the tokens of a chat for a single agent and about 15x for their multi-agent research system, which in return beat a single agent by 90% on their research eval. https://www.anthropic.com/engineering/multi-agent-research-system

[click] The question marks are yours to fill in, for your task. Keep the subagents only where they win on what you care about. The numbers in this chapter come from other people's tasks; the answer for yours is not always yes.

And trace every run: each subagent's brief, its tool calls and its finding, nested under the main agent. When a run loses, the trace shows where: a brief that pointed at the wrong order, a tool that returned too little, or a subagent that misread the records. Phoenix and Langfuse do this; in Claude Code, Ctrl+O shows the same. Plan for load too: one customer message here turned into four agents and dozens of model calls.

The one-agent comparison (quality, time, cost) comes from the subagents client workshop (Ege, Jan).

Bridge: four things to take home.
-->

---
layout: default
title: What to remember about subagents
label: 'Subagents'
class: sm
clicks: 3
---

# What to remember about subagents

<svg class="dg" viewBox="0 0 868 300" style="margin-top: 1.8rem">
  <g v-for="(lab, i) in [['A subagent is', 'a tool call with', 'its own loop'], ['Isolate the work:', 'only the finding', 'comes back'], ['Brief in, finding', 'out, cut where', 'pieces stand alone'], ['Delegate side tasks,', 'keep the chain,', 'then measure']]" :key="i">
    <g :style="{ opacity: $clicks >= i ? 1 : 0, transition: 'opacity 0.5s' }">
      <rect :x="4 + i * 218" y="6" width="204" height="288" rx="14" class="dg-frame" :style="{ stroke: $clicks === i ? '#543edc' : '#b4b2c6', strokeDasharray: 'none' }"/>
      <text v-for="(l, j) in lab" :key="j" :x="106 + i * 218" :y="234 - (lab.length - 2) * 12 + j * 24" text-anchor="middle" class="dg-b" style="font-size:16px" :style="{ fill: $clicks === i ? '#543edc' : '#080635' }">{{ l }}</text>
    </g>
  </g>
  <g transform="translate(218 0)" :style="{ opacity: $clicks >= 1 ? 1 : 0, transition: 'opacity 0.5s' }">
    <rect x="30" y="40" width="64" height="140" rx="8" class="dg-window"/>
    <g class="dg-slab"><rect x="36" y="160" width="52" height="14" rx="3"/></g>
    <g class="dg-slab-s"><rect x="36" y="142" width="52" height="14" rx="3"/></g>
    <g class="dg-slab-v"><rect x="36" y="124" width="52" height="14" rx="3"/></g>
    <rect x="124" y="60" width="62" height="120" rx="8" class="dg-window" style="stroke-dasharray:5 4"/>
    <g class="dg-slab-s"><rect x="130" y="98" width="50" height="76" rx="3"/></g>
    <g class="dg-slab-v"><rect x="130" y="80" width="50" height="14" rx="3"/></g>
    <DgArrow d="M128 87 C 110 87, 112 131, 94 131" tone="violet" />
  </g>
  <g transform="translate(-218 0)">
    <g class="dg-slab"><rect x="254" y="34" width="140" height="24" rx="5"/><rect x="254" y="64" width="140" height="24" rx="5"/></g>
    <g class="dg-slab-v"><rect x="254" y="94" width="140" height="24" rx="5"/><text x="324" y="111" text-anchor="middle" style="font-family:ui-monospace,Menlo,monospace;font-size:13px">subagent(brief)</text></g>
    <DgArrow d="M324 118 V138" tone="violet" />
    <IxGlyph kind="agent" :x="324" :y="160" :s="1" />
    <DgArrow d="M344 150 C 372 138, 372 182, 346 172" tone="violet" />
  </g>
  <g :style="{ opacity: $clicks >= 2 ? 1 : 0, transition: 'opacity 0.5s' }">
    <rect x="448" y="88" width="46" height="24" rx="5" style="fill:#fff;stroke:#b4b2c6;stroke-width:1.5"/>
    <DgArrow d="M496 100 H516" />
    <IxGlyph kind="agent" :x="542" :y="100" :s="1.1" />
    <DgArrow d="M566 100 H586" tone="violet" />
    <g class="dg-slab-v"><rect x="590" y="88" width="46" height="24" rx="5"/></g>
    <text x="471" y="134" text-anchor="middle" class="dg-note" style="font-size:13px">brief</text>
    <text x="613" y="134" text-anchor="middle" class="dg-note" style="font-size:13px">finding</text>
    <g v-for="x in [474, 522, 570]" :key="'w' + x">
      <rect :x="x" y="152" width="40" height="38" rx="6" class="dg-window"/>
      <g class="dg-slab-v"><rect :x="x + 6" y="170" width="28" height="14" rx="3"/></g>
    </g>
  </g>
  <g :style="{ opacity: $clicks >= 3 ? 1 : 0, transition: 'opacity 0.5s' }">
    <path d="M686 64 H836" class="dg-line" style="stroke-width:3"/>
    <circle v-for="x in [700, 760, 820]" :key="x" :cx="x" cy="64" r="8" fill="#080635"/>
    <path d="M760 72 C 760 100, 724 96, 724 120 M760 72 C 760 100, 796 96, 796 120" class="dg-line v dash"/>
    <g class="dg-slab-v"><rect x="700" y="122" width="48" height="26" rx="5"/><rect x="772" y="122" width="48" height="26" rx="5"/></g>
  </g>
</svg>

<!--
~1 min. Four things to take home, one picture each from the chapter.

Under the hood, a subagent is a tool call that runs its own agent loop in an empty context. You define it once: description, tools, model and prompt.

[click] That gives context isolation: the work happens in another context, and only the finding comes back. It buys a clean main context and costs a handoff.

[click] Design the boundary: a brief with everything the subagent needs, pointing at the original data, and a finding with only what the main agent needs, with evidence. Cut where each piece stands on its own.

[click] Delegate side tasks and keep the chain of dependent steps in the main agent. Then measure it on your own tickets: one agent against subagents, on quality, tokens and time.

Bridge to the exercise: you will give the support agent its investigation subagents.
-->
