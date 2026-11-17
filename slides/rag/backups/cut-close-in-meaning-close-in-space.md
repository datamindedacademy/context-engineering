---
layout: default
outline: 4
label: 'Embeddings'
clicks: 2
---

# Close in meaning, close in space

<svg class="dg" viewBox="0 0 868 380">
  <text x="868" y="22" text-anchor="end" class="dg-note">illustrative: invented documents and positions</text>
  <path d="M20 30 V360 H848" class="dg-line g"/>
  <text x="40" y="50" class="dg-cap">SAVED GUIDES</text>
  <text x="500" y="50" class="dg-cap">INSURANCE</text>
  <text x="40" y="240" class="dg-cap">EARLIER TRIPS</text>
  <g style="fill:#dcdbe8">
    <circle cx="180" cy="76" r="5"/><circle cx="60" cy="176" r="5"/><circle cx="300" cy="226" r="5"/>
    <circle cx="790" cy="96" r="5"/><circle cx="820" cy="210" r="5"/><circle cx="420" cy="72" r="5"/>
    <circle cx="200" cy="270" r="5"/><circle cx="64" cy="336" r="5"/>
    <circle cx="420" cy="300" r="5"/><circle cx="660" cy="330" r="5"/>
  </g>
  <g style="fill:#080635">
    <circle cx="100" cy="110" r="6"/><circle cx="180" cy="184" r="6"/>
    <circle cx="580" cy="138" r="6"/><circle cx="685" cy="140" r="6"/><circle cx="640" cy="236" r="6"/><circle cx="772" cy="282" r="6"/>
    <circle cx="80" cy="290" r="6"/><circle cx="300" cy="322" r="6"/>
  </g>
  <text x="90" y="96" style="font-size:14px">3 · Rental car desks</text>
  <text x="192" y="189" style="font-size:14px">Tram routes</text>
  <text x="562" y="122" style="font-size:14px">1 · Vehicle hire</text>
  <text x="708" y="145" style="font-size:14px">Personal liability</text>
  <text x="640" y="284" text-anchor="middle" style="font-size:14px">Medical cover</text>
  <text x="772" y="304" text-anchor="middle" style="font-size:14px">Cancellation</text>
  <text x="92" y="295" style="font-size:14px">The area below the castle</text>
  <text x="312" y="327" style="font-size:14px">Too many hills</text>
  <g v-click="1">
    <path d="M610 168 L108 112" class="dg-line g dash"/>
    <text x="310" y="180" class="dg-note">shares words, lands far away</text>
    <circle cx="620" cy="172" r="8" style="fill:#543edc"/>
    <text x="620" y="198" text-anchor="middle" class="dg-b dg-violet" style="font-size:14px">2 · question</text>
  </g>
  <g v-click="2">
    <circle cx="620" cy="172" r="90" style="fill:none;stroke:#543edc;stroke-width:2;stroke-dasharray:7 5"/>
    <text x="470" y="300" class="dg-b dg-violet" style="font-size:17px">top-k = 3</text>
    <text x="470" y="322" class="dg-note">the nearest chunks</text>
  </g>
</svg>

<!--
Here are pieces of the travel documents as points, in clusters by topic: the insurance policy, the trip files of earlier trips, the saved guides. The policy line and the guide line from the last slide, 1 and 3, are two of the points. Each piece is a chunk: a part of a document that is embedded and retrieved as one unit. Think of the filing cabinet from the Introduction, now sorted by subject, not by the words on the labels.

[click] The question, sentence 2, is embedded with the same model. It lands next to the vehicle-hire clause, in the insurance cluster, far from the rental car desks that share its words. Shared meaning, not shared words, decides the distance.

[click] The three nearest chunks, and the circle around them. That is similarity search: return the k nearest chunks. Top-k is that number. Documents and questions must use the same embedding model, because each model has its own space. Cosine similarity, the angle between two vectors, is the usual measure. Each point is a chunk. How large should a chunk be?
-->
