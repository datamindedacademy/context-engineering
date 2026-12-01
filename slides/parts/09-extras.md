---
layout: section
class: course-divider
title: "Extras"
---

<p class="section-index">After the course</p>

# Extras

<!--
Not in the flow. Slides for questions and for the time that is left, in four groups, each with its own divider: the extras of the Introduction, of RAG, of Skills and of Subagents. The RAG, Skills and Subagents groups start with their flowchart (when to use RAG, a skill, a subagent). Each slide stands alone; its notes say where it fits.
-->

---
layout: section
class: course-divider
title: "Extra: Introduction"
---

<p class="section-index">Extras</p>

# Extra: Introduction

<!--
The extras of the Introduction, in the order of the chapter: why a full window hurts (more tools, how much an agent reads, the middle, attention), context compaction up close, then the repair of the support agent's ticket (back to the ticket and its two close-ups).
-->

---
src: ../introduction/extras/pages/25-more-tools-worse-choices.md
---

---
src: ../introduction/extras/pages/22-how-much-an-agent-reads.md
---

---
src: ../introduction/extras/pages/24-the-middle-is-read-worst.md
---

---
src: ../introduction/extras/pages/23-attention-is-shared.md
---

---
src: ../introduction/extras/pages/21-context-compaction.md
---

---
src: ../introduction/extras/pages/18-back-to-the-ticket.md
---

---
src: ../introduction/extras/pages/19-one-order-not-the-history.md
---

---
src: ../introduction/extras/pages/20-the-case-notes.md
---

---
layout: section
class: course-divider
title: "Extra: RAG"
---

<p class="section-index">Extras</p>

# Extra: RAG

<!--
The extras of the RAG chapter. The flowchart first: when to use RAG.
-->

---
src: ../rag/extras/pages/20-three-questions-decide.md
---

---
src: ../rag/extras/pages/25-answer-only-from-the-passages.md
---

---
src: ../rag/extras/pages/26-check-the-draft-against-its-passages.md
---

---
src: ../rag/extras/pages/27-rewrite-the-query.md
---

---
src: ../rag/extras/pages/28-compress-a-passage.md
---

---
src: ../rag/extras/pages/29-search-a-page-as-an-image.md
---

---
src: ../rag/extras/pages/30-a-long-window-against-rag.md
---

---
src: ../rag/extras/pages/31-guard-who-writes.md
---

---
layout: section
class: course-divider
title: "Extra: Skills"
---

<p class="section-index">Extras</p>

# Extra: Skills

<!--
The extras of the Skills chapter. The flowchart first: when to use a skill.
-->

---
src: ../skills/extras/pages/18-four-questions.md
---

---
src: ../skills/extras/pages/25-deterministic-where-you-can.md
---

---
src: ../skills/extras/pages/26-progressive-disclosure-table.md
---

---
layout: section
class: course-divider
title: "Extra: Subagents"
---

<p class="section-index">Extras</p>

# Extra: Subagents

<!--
The extras of the Subagents chapter. The flowchart first: when to use a subagent. Then the support agent's ticket put back together with subagents.
-->

---
layout: default
title: Four questions decide if work goes to a subagent
label: 'Extras'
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
Extra for the Subagents chapter, after "Workflow or agent?". ~2.5 min. Part 3 in four questions, for any piece of work your agent does. Left to right: a yes moves on, a no stops.

Must the model pick the steps? If you know the steps before you start, write them in code: a workflow, as on "Workflow or agent?". Fixed checks per issue type need no agent, so no subagents either; each model call already has its own context.

[click] Does the main agent need only the result? Deciding the refund is not a piece of work that returns a result: it is the main agent's own job, and the reply depends on it. Keep it.

[click] Can a brief carry everything it needs? A step of the chain needs everything decided so far, and that does not fit in a brief. Keep it in the main agent, or decide what the pieces share first, as with the orders in step 1 of the chain.

[click] Is it big, heavy or parallel? Big: 150 records for a few lines of finding. Heavy: six photos. Parallel: three investigations at once. If it is one delivery date, writing the brief costs more than looking it up: do it inline. Yes to all four: a subagent.

[click] Most work stays in the main agent. When in doubt, keep it there: a subagent you didn't need costs tokens and a handoff; a main agent that reads a little more costs some context.

Ask the room: which piece of your own agent's work passes all four?
-->

---
layout: default
title: 'Back to the ticket: findings, not records'
label: 'Extras'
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
Extra for the Subagents chapter, after "Fan out, then let the main agent connect the dots". ~2 min. Back to the ticket from the first slide of the chapter, with everything in place. Same context window, same picture: it fills from the floor up.

The main agent split the ticket and wrote the orders to the case notes. Left: the side tasks it handed off. Three investigations run in parallel on a small model, read only; each reads about 150 records. The stock check starts after the main agent decided to send the charger.

[click] What comes back is four findings of a few lines each, not the hundreds of records of the first slide. They land on top of the ticket and the case notes.

[click] So the reply gets written with most of the window still free, instead of at the end of a nearly full one. And it is right: the duplicate 64 euro and the 4.99 euro shipping of the late order, 68.99 euro within the 100 euro limit, and the charger ships tomorrow from the warehouse the stock check found. No mix-up between 5120 and 5133.

Deciding and writing stayed with the main agent; only the reading went out. The chapter in one line: delegate the work, keep the answer. Use a subagent when the main agent needs the result of a piece of work, not the work itself.

-->
