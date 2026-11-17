---
layout: default
outline: 8
label: 'How a skill loads'
clicks: 2
---

# Five sections, one description

<svg class="dg" viewBox="0 0 868 380">
  <text x="143" y="20" text-anchor="middle" class="dg-cap">CONTEXT WINDOW</text>
  <rect x="46" y="30" width="194" height="310" rx="12" class="dg-window"/>
  <g class="dg-slab-s"><rect x="60" y="300" width="166" height="28" rx="5"/><text x="143" y="319" text-anchor="middle">instructions</text></g>
  <g class="dg-slab-s"><rect x="60" y="274" width="166" height="22" rx="5"/><text x="143" y="290" text-anchor="middle" style="font-size:14px">preferences</text></g>
  <g class="dg-slab-s" :style="{ opacity: $clicks >= 1 ? 0 : 1, transform: $clicks >= 1 ? 'translateX(60px)' : 'none', transition: 'opacity 0.6s, transform 0.6s' }"><g v-for="(t, i) in ['planning steps', 'itinerary format', 'adding up the costs', 'multi-city trips', 'trips with children']" :key="t"><rect x="60" :y="242 - i * 32" width="166" height="28" rx="5"/><text x="143" :y="261 - i * 32" text-anchor="middle" style="font-size:14px">{{ t }}</text></g></g>
  <g :style="{ transform: $clicks >= 1 ? 'translateY(134px)' : 'none', transition: 'transform 0.7s 0.3s' }">
    <g class="dg-slab-s"><rect x="60" y="88" width="166" height="22" rx="5"/><text x="143" y="104" text-anchor="middle" style="font-size:14px">tool list</text></g>
    <g class="dg-slab-s"><rect x="60" y="44" width="166" height="40" rx="5"/><text x="143" y="60" text-anchor="middle" style="font-size:14px">Is it warm in</text><text x="143" y="77" text-anchor="middle" style="font-size:14px">Lisbon in May?</text></g>
  </g>
  <path d="M256 44 h8 V328 h-8" vector-effect="non-scaling-stroke" class="dg-line" :class="$clicks === 1 ? 'v' : 'g'" :style="{ transformBox: 'fill-box', transformOrigin: 'bottom', transform: $clicks >= 1 ? 'scaleY(0.528)' : 'none', transition: 'transform 0.7s 0.3s, stroke 0.4s' }"/>
  <text x="280" y="266" class="dg-b" style="font-size:17px" :style="{ fill: $clicks === 1 ? '#543edc' : '#8a88a3', transition: 'fill 0.4s' }">read on every turn</text>
  <g v-click="1">
    <g :class="$clicks === 1 ? 'dg-slab-v' : 'dg-slab-s'"><rect x="60" y="248" width="166" height="22" rx="5"/><text x="143" y="264" text-anchor="middle" style="font-size:14px">skill description</text></g>
    <text x="280" y="288" class="dg-note">five sections became one line</text>
    <text x="143" y="110" text-anchor="middle" class="dg-note">free for the task</text>
  </g>
  <g v-click="2">
    <path d="M584 96 V300" class="dg-line g"/>
    <text x="604" y="120" class="dg-cap" style="fill:#080635">INSTRUCTIONS</text>
    <text x="604" y="148" class="dg-b" style="font-size:17px">every message</text>
    <text x="604" y="170" class="dg-note">nobody decides</text>
    <text x="604" y="230" class="dg-cap dg-violet">SKILL</text>
    <text x="604" y="258" class="dg-b dg-violet" style="font-size:17px">when a trip request matches</text>
    <text x="604" y="280" class="dg-note">the agent decides</text>
  </g>
</svg>

<!--
This is the window with the weather question, as it was before the skill, in grey: the instructions with their five sections, the tool list and the question on top. The model reads all of it on every turn.

[click] The five sections leave the window and wait in the skill, on disk. One line of description takes their place, and everything above it drops down. What the model reads on every turn is now much shorter, and the space at the top is free for the work of the task. The preferences stay at full size, because every message needs them; only trip requests need the planning steps. The weather question now pays for one line instead of five sections.

[click] Compare the two homes. The instructions are loaded for every message, and nobody decides. A skill loads when a trip request matches its description, and the agent decides. When the Lisbon trip request comes, the agent loads what this trip needs: SKILL.md and the itinerary format. The traveller types only the trip request, and every trip gets the same procedure in the same words. One step of that procedure, adding up the costs, runs a script instead of the model. The first trip's itinerary shows why.
-->
