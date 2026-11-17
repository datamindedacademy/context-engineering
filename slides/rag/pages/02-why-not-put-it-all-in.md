---
layout: default
outline: 2
label: 'The problem'
clicks: 3
---

# Why not put it all in

<svg class="dg" viewBox="0 0 868 380">
  <rect x="110" y="80" width="220" height="258" rx="12" class="dg-window"/>
  <text x="98" y="316" text-anchor="end" class="dg-cap">CONTEXT</text>
  <text x="98" y="334" text-anchor="end" class="dg-cap">WINDOW</text>
  <g class="dg-slab-s">
    <rect x="122" y="302" width="196" height="24" rx="5"/><text x="220" y="319" text-anchor="middle">instructions</text>
    <rect x="122" y="274" width="196" height="24" rx="5"/><text x="220" y="291" text-anchor="middle">tool list</text>
    <rect x="122" y="246" width="196" height="24" rx="5"/><text x="220" y="263" text-anchor="middle">skill description</text>
    <rect x="122" y="218" width="196" height="24" rx="5"/><text x="220" y="235" text-anchor="middle">trip request</text>
    <rect x="122" y="190" width="196" height="24" rx="5"/><text x="220" y="207" text-anchor="middle">shortlists</text>
  </g>
  <g v-click="1">
    <g :class="$clicks > 1 ? 'dg-slab-s' : 'dg-slab-v'">
      <rect x="122" y="158" width="196" height="28" rx="5"/><text x="220" y="177" text-anchor="middle">hotel reviews</text>
      <rect x="122" y="126" width="196" height="28" rx="5"/><text x="220" y="145" text-anchor="middle">map reviews</text>
    </g>
    <path d="M346 128 h8 V184 h-8" class="dg-line" :class="$clicks > 1 ? 'g' : 'v'"/>
    <text x="370" y="150" class="dg-note">from the hotels and</text>
    <text x="370" y="170" class="dg-note">maps providers</text>
  </g>
  <g v-click="2">
    <g :class="$clicks > 2 ? 'dg-slab-s' : 'dg-slab-v'">
      <rect x="122" y="2" width="196" height="118" rx="5"/><text x="220" y="52" text-anchor="middle">all the travel documents</text>
    </g>
    <rect x="110" y="80" width="220" height="258" rx="12" class="dg-window" style="fill:none"/>
    <path d="M346 4 h8 V118 h-8" class="dg-line" :class="$clicks > 2 ? 'g' : 'v'"/>
    <text x="370" y="38" class="dg-note">every question pays</text>
    <text x="370" y="58" class="dg-note">for all of it</text>
  </g>
  <g v-click="3">
    <text x="560" y="206" class="dg-serif dg-violet">Under about 200,000 tokens,</text>
    <text x="560" y="238" class="dg-serif dg-violet">skip retrieval.</text>
    <text x="560" y="278" class="dg-serif" style="fill:#8a88a3">Above it, search.</text>
  </g>
</svg>

<p v-click="3" class="sm-src">Anthropic, Introducing Contextual Retrieval, 2024</p>

<!--
The trip window comes back, in grey, with what it carries before any document: the instructions, the tool list, the description of the planning skill, the trip request and the shortlists.

[click] The hotels and maps providers add more. Every hotel search and every maps search returns reviews, and the reviews read like answers: lovely area, close to the tram. For the itinerary question, most of them are near misses. They look like an answer about which area is nice, and they tell you what other people liked.

[click] Now add all the travel documents on top. They push past the top of the window, and every question pays for all of them, on every turn. Quality also falls as the window fills, as the published tests in the Introduction showed, so a window that fits can still give worse answers.

[click] For a small set of documents, putting it all in is still the right call. One model provider gives a rule of thumb: under about 200,000 tokens, skip retrieval. Retrieval means searching the documents and putting only the passages found into the window. Put all of it in the window, and use prompt caching, which stores the repeated start of the prompt between calls and cuts its cost. Source: https://www.anthropic.com/news/contextual-retrieval Two hundred thousand tokens is a whole window of the size the Introduction used, so the advice holds only when the window carries little else. With one passport and the trip files of a few trips, follow that advice. A history of many trips, saved guides and scanned pages grows past it, and a trip planner used by many travellers holds far more. The file tool does not solve this either. It opens a file when the agent knows which file to open. Across many trips, finding the right passage is the problem. So only a few passages should enter the window, and two goals decide which ones.
-->
