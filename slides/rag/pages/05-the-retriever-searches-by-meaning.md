---
layout: default
outline: 5
label: 'The core idea'
clicks: 3
---

# The retriever searches by meaning

<svg class="dg" viewBox="0 0 868 380">
  <defs>
    <marker id="arr-r5" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
    <marker id="arrg-r5" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#b4b2c6"/></marker>
  </defs>
  <g :class="{ 'ix-done': $clicks > 0 }">
    <rect x="0" y="28" width="360" height="58" rx="8" class="ix-tag"/>
    <text x="16" y="52">Your passport must be valid for three months</text>
    <text x="16" y="74">after the day you leave.</text>
    <path d="M360 57 H410" class="dg-line" :class="{ g: $clicks > 0 }" :marker-end="$clicks > 0 ? 'url(#arrg-r5)' : 'url(#arr-r5)'"/>
    <g :class="$clicks > 0 ? 'dg-slab-s' : 'dg-slab'"><rect x="416" y="35" width="170" height="44" rx="8"/><text x="501" y="62" text-anchor="middle" class="dg-b">embedding model</text></g>
    <path d="M586 57 H630" class="dg-line" :class="{ g: $clicks > 0 }" :marker-end="$clicks > 0 ? 'url(#arrg-r5)' : 'url(#arr-r5)'"/>
    <text x="638" y="62">0.021, −0.047, 0.113, …</text>
  </g>
  <g v-click="3">
    <circle cx="620" cy="236" r="115" style="fill:none;stroke:#543edc;stroke-width:2;stroke-dasharray:7 5"/>
  </g>
  <g v-click="1">
    <path d="M10 112 V362 H818" class="dg-line g"/>
    <g style="fill:#e4e3ec">
      <circle cx="300" cy="140" r="4"/><circle cx="420" cy="300" r="4"/><circle cx="770" cy="140" r="4"/><circle cx="800" cy="250" r="4"/>
      <circle cx="250" cy="250" r="4"/><circle cx="380" cy="180" r="4"/><circle cx="460" cy="340" r="4"/><circle cx="812" cy="290" r="4"/>
      <circle cx="40" cy="232" r="4"/><circle cx="520" cy="150" r="4"/><circle cx="340" cy="340" r="4"/><circle cx="540" cy="346" r="4"/>
    </g>
    <text x="30" y="128" class="dg-cap">GETTING AROUND</text>
    <text x="30" y="268" class="dg-cap">PAST TRIPS</text>
    <text x="520" y="112" class="dg-cap">ENTRY AND PAPERS</text>
    <g style="fill:#080635">
      <circle cx="44" cy="166" r="6"/><circle cx="150" cy="206" r="6"/>
      <circle cx="44" cy="294" r="6"/><circle cx="160" cy="322" r="6"/><circle cx="60" cy="350" r="6"/>
      <circle cx="560" cy="200" r="6"/><circle cx="684" cy="240" r="6"/><circle cx="614" cy="294" r="6"/><circle cx="776" cy="318" r="6"/>
    </g>
    <g style="paint-order:stroke;stroke:#fff;stroke-width:6px;stroke-linejoin:round">
    <text x="44" y="152" style="font-size:14px">passport control is slow</text>
    <text x="162" y="211" style="font-size:14px">tram routes</text>
    <text x="56" y="299" style="font-size:14px">the area below the castle</text>
    <text x="172" y="327" style="font-size:14px">too many hills</text>
    <text x="72" y="355" style="font-size:14px">small family hotel</text>
    <text x="570" y="190" style="font-size:14px">entry rules · Japan</text>
    <text x="684" y="226" text-anchor="middle" style="font-size:14px">passport · old</text>
    <text x="614" y="316" text-anchor="middle" style="font-size:14px">visa · earlier trip</text>
    <text x="776" y="342" text-anchor="middle" style="font-size:14px">passport · current</text>
    </g>
  </g>
  <g v-click="2">
    <path d="M612 234 L54 168" class="dg-line g dash"/>
    <text x="300" y="244" class="dg-note">shares a word, lands far away</text>
    <circle cx="620" cy="236" r="8" style="fill:#543edc"/>
    <text x="620" y="262" text-anchor="middle" class="dg-b dg-violet" style="font-size:15px">question</text>
  </g>
  <g v-click="3">
    <text x="738" y="160" class="dg-b dg-violet" style="font-size:17px">top-k = 3</text>
  </g>
</svg>

<!--
An embedding model reads a text and returns a list of numbers, the embedding. Here the text is the entry rule from the traveller's saved guide: your passport must be valid for three months after the day you leave. Real embeddings have hundreds or thousands of numbers. Nobody decided what each number means. The model learned them from large amounts of text, so that texts with a similar meaning get similar lists.

[click] A list of numbers is a point in a space, drawn here in two dimensions. Each point is a chunk: a short piece of a document, embedded and searched as one unit. A chunk that a search returns is a passage. How short is a choice that comes later. Chunks on the same subject land close together: the passports, the entry rules and the old visa papers in one cluster, the past trips in another, the guides for getting around in a third. The filing cabinet is now sorted by subject.

[click] The question goes through the same embedding model and lands among the passports. The line "Passport control at arrivals can be slow" shares the word passport, and it lands far away, because it is about airports.

[click] The retriever returns the k closest points; here k is three. Inside the circle: the entry rules, the old passport and the visa papers from an earlier trip. The current passport sits just outside. The search measures closeness in meaning, and the old passport means almost the same as the new one. Which of the two lands closer depends on small differences in wording; here the old one wins. Run this pipeline as it comes, on both questions, and both answers go wrong.
-->
