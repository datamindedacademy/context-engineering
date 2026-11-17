---
layout: default
outline: 9
label: 'Why not everything'
clicks: 2
---

# More to read, less attention for each

<svg class="dg" viewBox="0 0 868 380">
  <rect x="46" y="30" width="194" height="310" rx="12" class="dg-window"/>
  <IxGlyph kind="agent" :x="330" :y="150" :s="2.2" />
  <text x="330" y="200" text-anchor="middle" class="dg-b">model</text>
  <g v-click="1">
    <g class="dg-slab-s"><rect x="60" y="306" width="120" height="28" rx="5"/><rect x="60" y="274" width="120" height="28" rx="5"/><rect x="60" y="242" width="120" height="28" rx="5"/></g>
    <g :style="{ fill: 'none', stroke: $clicks > 1 ? '#b4b2c6' : '#543edc', strokeWidth: 4, strokeLinecap: 'round', transition: 'stroke 0.4s' }">
      <path d="M182 320 C 196 320, 196 288, 182 288"/><path d="M182 288 C 196 288, 196 256, 182 256"/><path d="M182 320 C 220 320, 220 256, 182 256"/>
    </g>
    <text x="276" y="292" class="dg-b" style="font-size:17px" :style="{ fill: $clicks > 1 ? '#8a88a3' : '#080635' }">few pages</text>
    <text x="276" y="314" class="dg-note">each gets a good look</text>
  </g>
  <g v-click="2">
    <rect x="470" y="30" width="194" height="310" rx="12" class="dg-window"/>
    <IxGlyph kind="agent" :x="754" :y="150" :s="2.2" />
    <text x="754" y="200" text-anchor="middle" class="dg-b">model</text>
    <g class="dg-slab-s"><rect v-for="i in 20" :key="i" x="484" :y="324 - 14.5 * (i - 1)" width="120" height="10" rx="3"/></g>
    <g style="fill:none;stroke:#543edc;stroke-width:0.6;opacity:0.55">
      <g v-for="i in 19" :key="i"><path v-for="j in 20 - i" :key="j" :d="`M606 ${329 - 14.5 * (i - 1)} C ${606 + 6 + 2.6 * j} ${329 - 14.5 * (i - 1)}, ${606 + 6 + 2.6 * j} ${329 - 14.5 * (i + j - 1)}, 606 ${329 - 14.5 * (i + j - 1)}`"/></g>
    </g>
    <text x="700" y="292" class="dg-b" style="font-size:17px">more pages</text>
    <text x="700" y="314" class="dg-note">less for each</text>
  </g>
</svg>

<!--
Here is the best explanation we have. To write its answer, the model looks across everything on the desk, and weighs every piece against every other piece. There is only so much looking to go around. Call that attention. One provider calls it an attention budget.

[click] With a few pages on the desk, there are few pairs to weigh, and each one gets a good look.

[click] Put more pages on the same desk, and the pairs multiply while the budget stays the same, so each gets less: the budget is stretched thin. Nothing is deleted. Every page is still there; it just gets less of a look. That is the one cause behind everything else in this part. You see it in three places, and the first is that the look is not even.
-->
