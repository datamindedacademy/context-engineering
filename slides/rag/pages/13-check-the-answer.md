---
layout: default
outline: 13
label: 'Knob 5'
clicks: 3
---

# Check the answer

<RagPipe :knob="5" small />

<svg class="dg" viewBox="0 0 868 380">
  <defs>
    <marker id="arr-r13" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
    <marker id="arrv-r13" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
  </defs>
  <g class="dg-slab"><rect x="0" y="162" width="140" height="48" rx="8"/><text x="70" y="191" text-anchor="middle" class="dg-b">retriever</text></g>
  <path d="M140 186 H262" class="dg-line" marker-end="url(#arr-r13)"/>
  <IxGlyph kind="agent" :x="300" :y="186" :s="2.6" />
  <text x="300" y="242" text-anchor="middle" class="dg-b">generator</text>
  <path d="M334 186 H418" class="dg-line" marker-end="url(#arr-r13)"/>
  <rect x="424" y="148" width="396" height="76" rx="8" style="fill:#fff;stroke:#b4b2c6;stroke-width:1.5"/>
  <text x="440" y="172" class="dg-note">answer</text>
  <g v-click="1">
    <text x="424" y="78" :class="$clicks === 1 ? 'dg-cap dg-violet' : 'dg-cap'">SELF-REFLECTION</text>
    <text x="440" y="204" class="dg-b" style="font-size:17px">Your passport expired in 2024.</text>
    <circle cx="726" cy="198" r="12" style="fill:#b4b2c6;stroke:#fff;stroke-width:2"/><path d="M720.5 192.5 L731.5 203.5 M731.5 192.5 L720.5 203.5" style="stroke:#fff;stroke-width:2.4;stroke-linecap:round"/>
    <rect x="424" y="92" width="208" height="28" rx="5" style="fill:#fff;stroke:#080635;stroke-width:1.5"/>
    <text x="436" y="111" style="font-size:14px">passport · replaced 2024</text>
    <path d="M528 120 V146" class="dg-line g"/>
    <text x="410" y="111" text-anchor="end" class="dg-note">its source was replaced</text>
  </g>
  <g v-click="2">
    <g :class="{ 'ix-done': $clicks > 2 }">
      <rect x="480" y="240" width="380" height="58" rx="6" class="ix-tag"/><rect x="480" y="240" width="4" height="58" class="ix-bar"/>
      <text x="498" y="263">After each search: relevant? enough to answer?</text>
      <text x="498" y="286">If not: what is missing? Search again.</text>
    </g>
  </g>
  <g v-click="3">
    <text x="258" y="282" text-anchor="middle" class="dg-cap dg-violet">AGENTIC RAG</text>
    <path d="M446 226 C 446 360, 70 360, 70 214" class="dg-line v" style="stroke-width:2.5" marker-end="url(#arrv-r13)"/>
    <text x="258" y="316" text-anchor="middle" class="dg-serif dg-violet">again</text>
  </g>
</svg>

<p v-click="1" class="sm-src">Asai et al., Self-RAG, 2023</p>

<!--
Knob five sits between the draft and the traveller.

[click] Take the plain pipeline with only this knob on, so the old passport reaches the draft as before. In self-reflection the generator checks its own draft against its passages. Corrective retrieval graded the passages before the answer; self-reflection reads the answer after. Here the draft says your passport expired in 2024, and its only source is the old passport, marked replaced in 2024. The claim has no current source, so the draft does not go out. It is the same as rereading your answer against the cards before you hand it over (https://arxiv.org/abs/2310.11511).

[click] You write this check into the instructions as a short checklist. After each search: are the passages relevant, and are they enough to answer? If not: what is missing? Search again. It is better to search twice and answer well.

[click] Search again is an arrow from the answer back to the retriever, and the straight pipeline bends into a loop. Corrective retrieval also searched again, as a fixed step inside the pipeline. Here the model decides when to search and what to search for, so the model that wrote the answers also chooses the searches. That is agentic RAG. The itinerary question needed this: its second search waits for the area that the first search finds. The generalist librarian did one lookup for every request; this one chains lookups and decides where to look next, like the specialist. The loop is the agent loop this course started with, and the trip planner already runs in it.
-->
