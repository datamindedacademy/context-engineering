---
layout: default
outline: 2
label: 'The problem'
clicks: 3
---

# The instructions grow

<svg class="dg" viewBox="0 0 868 380">
  <text x="143" y="20" text-anchor="middle" class="dg-cap">CONTEXT WINDOW</text>
  <rect x="46" y="30" width="194" height="310" rx="12" class="dg-window"/>
  <g class="dg-slab"><rect x="60" y="300" width="166" height="28" rx="5"/><text x="143" y="319" text-anchor="middle">instructions</text></g>
  <g class="dg-slab"><rect x="60" y="274" width="166" height="22" rx="5"/><text x="143" y="290" text-anchor="middle" style="font-size:14px">preferences</text></g>
  <g class="dg-slab" :style="{ transform: $clicks >= 1 ? 'translateY(-160px)' : 'none', transition: 'transform 0.6s' }"><rect x="60" y="248" width="166" height="22" rx="5"/><text x="143" y="264" text-anchor="middle" style="font-size:14px">tool list</text></g>
  <g v-click="1">
    <g :class="$clicks === 1 ? 'dg-slab-v' : 'dg-slab'"><g v-for="(t, i) in ['planning steps', 'itinerary format', 'adding up the costs', 'multi-city trips', 'trips with children']" :key="t"><rect x="60" :y="242 - i * 32" width="166" height="28" rx="5"/><text x="143" :y="261 - i * 32" text-anchor="middle" style="font-size:14px">{{ t }}</text></g></g>
    <path d="M256 114 h8 V328 h-8" class="dg-line" :class="$clicks > 1 ? 'g' : 'v'"/>
    <text x="280" y="236" class="dg-b" style="font-size:17px" :style="{ fill: $clicks > 1 ? '#8a88a3' : '#543edc' }">there from the start</text>
    <text x="280" y="258" class="dg-note">read on every turn</text>
  </g>
  <g v-click="2">
    <g v-if="$clicks === 2">
      <rect x="55" y="111.5" width="176" height="65" rx="7" class="dg-frame"/>
      <path d="M232 112 L248 98 H272" class="dg-line g"/>
      <text x="280" y="103" class="dg-note">not this trip</text>
    </g>
    <g :style="{ opacity: $clicks === 2 ? 1 : 0, transition: 'opacity 0.4s' }" class="dg-slab-v"><rect x="60" y="58" width="166" height="26" rx="5"/><text x="143" y="76" text-anchor="middle">trip request</text></g>
  </g>
  <g v-click="3">
    <rect x="55" y="111.5" width="176" height="162" rx="7" style="fill:none;stroke:#543edc;stroke-width:1.5;stroke-dasharray:6 5"/>
    <g class="dg-slab-v"><rect x="60" y="44" width="166" height="40" rx="5"/><text x="143" y="60" text-anchor="middle" style="font-size:14px">Is it warm in</text><text x="143" y="77" text-anchor="middle" style="font-size:14px">Lisbon in May?</text></g>
    <text x="330" y="180" class="dg-serif dg-violet" style="font-size:28px">Every message pays for all five.</text>
  </g>
</svg>

<!--
The instructions are the text you put at the start of every context; some call it the system prompt. The preferences are already there: no flights before 08:00, vegetarian, walks a lot.

[click] Then the procedure goes in, section by section: the planning steps, the itinerary format, adding up the costs. Then a section for trips to more than one city, and one for trips with children. Each section went in for a good reason, and now every trip gets the same procedure in the same words. But this part is there from the start, and the model rereads it on every turn. Everything in this bracket is the instructions now. The bottom slab is the rest of the instructions; the preferences and the five sections are part of them too.

[click] Now the Lisbon trip request arrives. It needs the steps, the format and the costs. It does not need the multi-city section or the children section. It pays for them anyway, on every turn.

[click] The traveller also sends messages that are no trip request at all, such as: is it warm in Lisbon in May? That message needs none of the five sections, and it pays for all five. And the more the model reads, the worse it answers, because its attention is spread over everything in the window. So the procedure costs budget and quality on every message. It needs a place where it is written once and read only when a trip needs it.
-->
