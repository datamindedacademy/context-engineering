---
layout: default
outline: 18
label: 'Four moves'
clicks: 4
---

# Shrink what is there

<svg class="dg" viewBox="0 0 868 380">
  <defs>
    <marker id="arrv-18" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
    <marker id="arrg-18" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#b4b2c6"/></marker>
  </defs>
  <text x="0" y="16" class="dg-cap" :class="{ 'dg-violet': $clicks === 0 }">GOAL</text>
  <text x="0" y="40" class="dg-b" style="font-size:17px">Keep the trip planner going</text>
  <text x="0" y="62" class="dg-b" style="font-size:17px">when the window fills</text>
  <text x="434" y="36" text-anchor="middle" class="dg-cap">CONTEXT WINDOW</text>
  <rect x="344" y="50" width="180" height="232" rx="12" class="dg-window" style="stroke:#b4b2c6"/>
  <g class="dg-slab-s"><rect x="356" y="244" width="156" height="28" rx="5"/><text x="434" y="263" text-anchor="middle">instructions</text><rect x="356" y="212" width="156" height="28" rx="5"/><text x="434" y="231" text-anchor="middle">tool list</text></g>
  <g v-for="s in [{ k: 'q', t: 'question', y: $clicks >= 2 ? 178 : 184, h: $clicks >= 2 ? 30 : 24, v: $clicks === 2, txt: $clicks < 2 }, { k: 'c1', t: 'tool call', y: $clicks >= 2 ? 178 : 158, h: $clicks >= 2 ? 30 : 22, v: $clicks === 2, txt: $clicks < 2 }, { k: 'r1', t: $clicks >= 1 ? 'reference' : 'tool result', y: $clicks >= 2 ? 178 : $clicks >= 1 ? 136 : 120, h: $clicks >= 2 ? 30 : $clicks >= 1 ? 18 : 34, v: $clicks === 1 || $clicks === 2, txt: $clicks < 2 }, { k: 'c2', t: 'tool call', y: $clicks >= 2 ? 152 : $clicks >= 1 ? 110 : 94, h: 22, v: false, txt: true }, { k: 'r2', t: $clicks >= 1 ? 'reference' : 'tool result', y: $clicks >= 2 ? 130 : $clicks >= 1 ? 88 : 56, h: $clicks >= 1 ? 18 : 34, v: $clicks === 1, txt: true }]" :key="s.k" :class="s.v ? 'dg-slab-v' : 'dg-slab-s'">
    <rect x="356" width="156" rx="4" :style="{ y: s.y + 'px', height: s.h + 'px', transition: 'y 0.5s, height 0.5s' }"/>
    <text v-if="s.txt" x="434" y="0" text-anchor="middle" :style="{ transform: `translateY(${s.y + s.h / 2 + (s.h < 20 ? 4.5 : 5)}px)`, fontSize: s.h < 20 ? '13px' : '15px', transition: 'transform 0.5s' }">{{ s.t }}</text>
  </g>
  <g v-if="$clicks >= 2" :class="$clicks === 2 ? 'dg-slab-v' : 'dg-slab-s'"><text x="434" y="198" text-anchor="middle">summary</text></g>
  <g v-click="1">
    <path d="M530 104 H566" :class="$clicks === 1 ? 'dg-line v' : 'dg-line g'" :marker-end="$clicks === 1 ? 'url(#arrv-18)' : 'url(#arrg-18)'"/>
    <IxGlyph kind="doc" :tone="$clicks === 1 || $clicks === 2 ? 'violet' : 'grey'" :x="590" :y="104" :s="1.5" />
    <text x="620" y="100" class="dg-b" :style="{ fill: $clicks === 1 ? '#543edc' : '#8a88a3', fontSize: '17px' }">1. Replace with a reference</text>
    <text x="620" y="122" class="dg-note">full result in a file, nothing lost</text>
  </g>
  <g v-click="2">
    <path d="M530 193 C 562 193, 588 168, 590 132" :class="$clicks === 2 ? 'dg-line v dash' : 'dg-line g dash'" :marker-end="$clicks === 2 ? 'url(#arrv-18)' : 'url(#arrg-18)'"/>
    <text x="548" y="236" class="dg-b" :style="{ fill: $clicks === 2 ? '#543edc' : '#8a88a3', fontSize: '17px' }">2. Summarise</text>
    <text x="548" y="258" class="dg-note">detail is lost</text>
    <text x="548" y="278" class="dg-note">it can go to the file too</text>
  </g>
  <g v-click="3">
    <text x="24" y="180" class="dg-serif" :style="{ fill: $clicks === 3 ? '#543edc' : '#8a88a3' }">References first,</text>
    <text x="24" y="210" class="dg-serif" :style="{ fill: $clicks === 3 ? '#543edc' : '#8a88a3' }">summary last</text>
  </g>
  <g v-click="4">
    <text x="434" y="308" text-anchor="middle" class="dg-cap dg-violet">RESULT</text>
    <text x="434" y="332" text-anchor="middle" class="dg-b dg-violet" style="font-size:17px">The window has room again</text>
  </g>
</svg>

<p v-click="3" class="sm-src">Philipp Schmid, Context engineering for AI agents: part 2, 2025</p>

<!--
Even with both moves, a long task fills the window. For the trip planner, every search adds a search result, and here the window is nearly at the limit. The goal is to keep the agent working when that happens.

[click] The first way to make the pile smaller loses nothing. An old tool result that has done its job goes to a file, and in the window only a short reference stays: where the file is and what is in it. If a later step needs a part, the agent reads just that part. On the desk, the timetable printout goes into a drawer, and a sticky note on the desk says which drawer. One production team puts it as a rule: their compression strategies are always designed to be restorable. You can build this into the harness, so it happens as the window fills.

[click] The second way is a summary, and it has a name: compaction. When the window nears its limit, the older part of the conversation is replaced by a short summary, and work goes on from there. The trip request is part of that older part, so a good summary keeps it, with the 1,500 euro, word for word. The summary can be written to a file as well, so a later step or a later conversation can read it back. Compaction saves the most space, but it loses detail, and one model provider warns that overly aggressive compaction can lose subtle but critical context whose importance only becomes apparent later. On the desk, you clear it and keep one summary page, and whatever that page leaves out is gone.

[click] So use references first, and a summary only when references no longer free enough space. A developer advocate at another model provider puts it in one line: keep the full result while it fits, then the kind you can undo, and the summary last.

[click] Either way, the window has room again. Shrinking deals with what is already in the window. Some work should never enter this window at all.
-->
