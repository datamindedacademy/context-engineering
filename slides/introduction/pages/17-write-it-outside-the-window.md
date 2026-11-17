---
layout: default
outline: 17
label: 'Four moves'
clicks: 3
---

# Write it outside the window

<svg class="dg" viewBox="0 0 868 380">
  <defs>
    <marker id="arrv-17" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
    <marker id="arrg-17" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#b4b2c6"/></marker>
  </defs>
  <text x="0" y="16" class="dg-cap" :class="{ 'dg-violet': $clicks === 0 }">GOAL</text>
  <text x="0" y="40" class="dg-b" style="font-size:17px">Keep the trip planner's decisions</text>
  <text x="0" y="62" class="dg-b" style="font-size:17px">for later</text>
  <text x="434" y="36" text-anchor="middle" class="dg-cap">CONTEXT WINDOW</text>
  <rect x="344" y="50" width="180" height="232" rx="12" class="dg-window" style="stroke:#b4b2c6"/>
  <g class="dg-slab-s"><rect x="356" y="244" width="156" height="28" rx="5"/><text x="434" y="263" text-anchor="middle">instructions</text><rect x="356" y="212" width="156" height="28" rx="5"/><text x="434" y="231" text-anchor="middle">tool list</text><rect x="356" y="184" width="156" height="24" rx="5"/><text x="434" y="201" text-anchor="middle">question</text></g>
  <g class="dg-slab-s" :style="{ transform: $clicks >= 1 ? 'translateY(24px)' : 'none', transition: 'transform 0.5s 0.3s' }"><rect x="356" y="134" width="156" height="22" rx="5"/><text x="434" y="150" text-anchor="middle">tool call</text><rect x="356" y="100" width="156" height="30" rx="5"/><text x="434" y="120" text-anchor="middle">tool result</text></g>
  <g class="dg-slab-v" :style="{ transform: $clicks >= 1 ? 'translate(166px, 30px)' : 'none', opacity: $clicks >= 1 ? 0 : 1, transition: 'transform 0.6s, opacity 0.6s' }"><rect x="356" y="160" width="156" height="20" rx="4"/><text x="434" y="174.5" text-anchor="middle" style="font-size:13px">plan, decisions</text></g>
  <g v-click="1">
    <path d="M530 170 C 552 170, 556 198, 574 198" :class="$clicks === 1 ? 'dg-line v' : 'dg-line g'" :marker-end="$clicks === 1 ? 'url(#arrv-17)' : 'url(#arrg-17)'"/>
    <IxGlyph kind="doc" :tone="$clicks === 1 ? 'violet' : 'grey'" :x="600" :y="200" :s="1.8" />
    <text x="600" y="250" text-anchor="middle" class="dg-b" :style="{ fill: $clicks === 1 ? '#543edc' : '#8a88a3', fontSize: '17px' }">notes</text>
    <text x="600" y="270" text-anchor="middle" class="dg-note">plan, progress,</text>
    <text x="600" y="288" text-anchor="middle" class="dg-note">decisions</text>
  </g>
  <g v-click="2">
    <path d="M594 174 C 580 120, 566 111, 536 111" :class="$clicks === 2 ? 'dg-line v' : 'dg-line g'" :marker-end="$clicks === 2 ? 'url(#arrv-17)' : 'url(#arrg-17)'"/>
    <g :class="$clicks === 2 ? 'dg-slab-v' : 'dg-slab-s'"><rect x="356" y="102" width="156" height="18" rx="4"/><text x="434" y="115.5" text-anchor="middle" style="font-size:13px">for this step</text></g>
  </g>
  <g v-click="3">
    <path d="M622 204 C 660 204, 676 233, 704 233" class="dg-line v" marker-end="url(#arrv-17)"/>
    <text x="767" y="152" text-anchor="middle" class="dg-cap dg-violet">NEXT CONVERSATION</text>
    <rect x="712" y="166" width="110" height="116" rx="10" class="dg-window" style="stroke:#543edc"/>
    <g class="dg-slab-s"><rect x="722" y="250" width="90" height="22" rx="4"/><text x="767" y="265.5" text-anchor="middle" style="font-size:13px">instructions</text></g>
    <g class="dg-slab-v"><rect x="722" y="222" width="90" height="22" rx="4"/><text x="767" y="237.5" text-anchor="middle" style="font-size:13px">notes</text></g>
    <text x="434" y="308" text-anchor="middle" class="dg-cap dg-violet">RESULT</text>
    <text x="434" y="332" text-anchor="middle" class="dg-b dg-violet" style="font-size:17px">The window stays small, and the notes outlast it</text>
  </g>
</svg>

<!--
A long task produces things the agent needs later: its plan, how far it got, what it decided. For the trip planner, those are its decisions: the flight it chose, and what is still open. The goal is to keep them for later steps, and for later trips. Kept only in the window, they sink into the middle of the pile, the part that is read worst. On the desk, the answer is a notebook next to it.

[click] So the agent writes them to a file, its notes, with a tool you give it. They leave the pile. A file is outside the window: it has no size limit, and what is in it doesn't sink. One production team calls the file system the ultimate context: unlimited in size, persistent by nature, and directly operable by the agent itself.

[click] When a later step needs them, the agent reads back only that part, or searches the file for one line. What it reads back lands on top of the pile, the newest part, and the end of the pile is read better than the middle.

[click] The notes also outlast the window. When the pile gets shrunk, or a new conversation starts from a blank page, the agent reads its notes and picks up where it left off. The model keeps no memory between conversations, and the file keeps it instead. For the trip planner, the notes of this trip are still there when the traveller sends the next trip request, and later in the course the agent searches them as past trips. So the window stays small, and the notes outlast it. Keeping the notes up to date costs steps and tokens of its own.
-->
