---
layout: default
outline: 17
label: 'Four strategies'
clicks: 3
---

# Shrink what is there

<svg class="dg" viewBox="0 0 868 380">
  <defs>
    <marker id="arrv-18" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
    <marker id="arrg-18" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#b4b2c6"/></marker>
  </defs>
  <text x="434" y="36" text-anchor="middle" class="dg-cap">CONTEXT WINDOW</text>
  <rect x="344" y="50" width="180" height="232" rx="12" class="dg-window" style="stroke:#b4b2c6"/>
  <g class="dg-slab-s"><rect x="356" y="244" width="156" height="28" rx="5"/><text x="434" y="263" text-anchor="middle">instructions</text><rect x="356" y="212" width="156" height="28" rx="5"/><text x="434" y="231" text-anchor="middle">tool list</text></g>
  <g v-for="s in [{ k: 'q', t: 'question', y: $clicks >= 2 ? 178 : 184, h: $clicks >= 2 ? 30 : 24, v: $clicks === 2, txt: $clicks < 2 }, { k: 'c1', t: 'tool call', y: $clicks >= 2 ? 178 : 158, h: $clicks >= 2 ? 30 : 22, v: $clicks === 2, txt: $clicks < 2 }, { k: 'r1', t: $clicks >= 1 ? 'reference' : 'result', y: $clicks >= 2 ? 178 : $clicks >= 1 ? 136 : 120, h: $clicks >= 2 ? 30 : $clicks >= 1 ? 18 : 34, v: $clicks === 1 || $clicks === 2, txt: $clicks < 2 }, { k: 'c2', t: 'tool call', y: $clicks >= 2 ? 152 : $clicks >= 1 ? 110 : 94, h: 22, v: false, txt: true }, { k: 'r2', t: $clicks >= 1 ? 'reference' : 'result', y: $clicks >= 2 ? 130 : $clicks >= 1 ? 88 : 56, h: $clicks >= 1 ? 18 : 34, v: $clicks === 1, txt: true }]" :key="s.k" :class="s.v ? 'dg-slab-v' : 'dg-slab-s'">
    <rect x="356" width="156" rx="4" :style="{ y: s.y + 'px', height: s.h + 'px', transition: 'y 0.5s, height 0.5s' }"/>
    <text v-if="s.txt" x="434" y="0" text-anchor="middle" :style="{ transform: `translateY(${s.y + s.h / 2 + (s.h < 20 ? 4.5 : 5)}px)`, fontSize: s.h < 20 ? '13px' : '15px', transition: 'transform 0.5s' }">{{ s.t }}</text>
  </g>
  <g v-if="$clicks >= 2" :class="$clicks === 2 ? 'dg-slab-v' : 'dg-slab-s'"><text x="434" y="198" text-anchor="middle">summary</text></g>
  <g v-click="1">
    <path d="M530 104 H566" :class="$clicks === 1 ? 'dg-line v' : 'dg-line g'" :marker-end="$clicks === 1 ? 'url(#arrv-18)' : 'url(#arrg-18)'"/>
    <IxGlyph kind="doc" :tone="$clicks === 1 ? 'violet' : 'grey'" :x="590" :y="104" :s="1.5" />
    <text x="620" y="100" class="dg-b" :style="{ fill: $clicks === 1 ? '#543edc' : '#8a88a3', fontSize: '17px' }">1. Replace with a reference</text>
    <text x="620" y="122" class="dg-note">full result in a file, nothing lost</text>
  </g>
  <g v-click="2">
    <text x="548" y="196" class="dg-b" :style="{ fill: $clicks === 2 ? '#543edc' : '#8a88a3', fontSize: '17px' }">2. Summarise</text>
    <text x="548" y="218" class="dg-note">detail is lost</text>
  </g>
  <g v-click="3">
    <text x="24" y="180" class="dg-serif dg-violet">References first,</text>
    <text x="24" y="210" class="dg-serif dg-violet">summary last</text>
  </g>
</svg>

<!--
Even with both moves, a long task fills the window. Every call and every result stays on the pile, and here it is nearly at the limit.

[click] The first way to make it smaller loses nothing. An old tool result that has done its job goes to a file, the same kind of file the notes went to, and in the window only a short reference stays: where the file is and what is in it. If a later step needs a part, the agent reads just that part. One production team puts it as a rule: their compression strategies are always designed to be restorable. You can build this into the harness, so it happens as the window fills.

[click] The second way is a summary, and it has a name: compaction. When the window nears its limit, the older part of the conversation is replaced by a short summary, and work goes on from there. It saves the most space, but it loses detail, and one model provider warns that overly aggressive compaction can lose subtle but critical context whose importance only becomes apparent later. Like clearing the desk and keeping one page of notes: what is not on that page is gone.

[click] So the order is: references first, and a summary only when references no longer free enough space. A developer advocate at another model provider puts it in one line: raw first, then the kind you can undo, and the summary last. Shrinking deals with what is already in the window. Some work should never enter this window at all.
-->
