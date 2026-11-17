---
layout: default
outline: 16
label: 'In practice'
clicks: 2
---

# Skills in a product agent

<svg class="dg" viewBox="0 0 868 380">
  <defs>
    <marker id="arrv-s16" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
  </defs>
  <text x="0" y="22" class="dg-cap">QUESTION SKILLS</text>
  <text x="152" y="22" class="dg-note">one for each type of question</text>
  <g v-for="(t, i) in [['Find a known', 'document'], ['List all documents', 'on a topic'], ['Explain', 'a topic'], ['Find', 'an expert']]" :key="t[0]" :class="$clicks >= 2 ? (i === 1 ? 'dg-slab-v' : 'dg-slab-s') : 'dg-slab'">
    <rect :x="i * 224" y="36" width="196" height="76" rx="8"/>
    <text :x="i * 224 + 98" y="70" text-anchor="middle">{{ t[0] }}</text>
    <text :x="i * 224 + 98" y="92" text-anchor="middle">{{ t[1] }}</text>
  </g>
  <g v-click="1">
    <text x="0" y="214" class="dg-cap">SEARCH SKILLS</text>
    <text x="134" y="214" class="dg-note">one for each search method</text>
    <g v-for="(t, i) in [['Search', 'by meaning'], ['Filter', 'by metadata'], ['Survey', 'a topic'], ['Read the visual', 'content of a page']]" :key="t[0]" :class="$clicks >= 2 ? (i === 2 ? 'dg-slab-v' : 'dg-slab-s') : 'dg-slab'">
      <rect :x="i * 224" y="228" width="196" height="76" rx="8"/>
      <text :x="i * 224 + 98" y="262" text-anchor="middle">{{ t[0] }}</text>
      <text :x="i * 224 + 98" y="284" text-anchor="middle">{{ t[1] }}</text>
    </g>
  </g>
  <g v-click="2">
    <path d="M322 112 V160 H546 V222" class="dg-line v" marker-end="url(#arrv-s16)"/>
    <text x="560" y="156" class="dg-b dg-violet">points to the search it needs</text>
  </g>
  <text x="0" y="350" class="dg-note">a real project · names generalised</text>
</svg>

<!--
S-32
An assistant that answers questions about internal documents, from a real project. Two groups of skills. Question skills: one skill for each type of question.

[click] Search skills: one skill for each search method.

[click] A question arrives, one question skill loads, and it points to the search skills that it needs. The arrow on the slide shows one such link. This is progressive disclosure again: the question skill is level 2, the search skill it names is level 3.
Each question type needs a different retrieval procedure: a count needs a survey of all documents, and an explanation needs a few passages with evidence. The description of each question skill lists the question forms that trigger it. Most of these skills are under 50 lines. The names and details are generalised.
The Subagents chapter shows the vision subagent of the same assistant, and the RAG chapter returns to it in R-42.
Picture: no public picture of this project exists, so the slide keeps the house diagram.
Bridge: "Skills are easy to share and easy to install. That is also the risk."
-->
