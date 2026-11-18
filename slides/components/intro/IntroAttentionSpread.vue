<!-- Introduction, "More to read, less attention for each". Draws the slide; the words come from the page's frontmatter `diagram:`.
  Two windows, each read by a model. Left: three pages, each linked to the others by a thick arc. Right: twenty pages, a thin arc between every pair.
  Clicks: 1 the few pages (the arcs violet, grey from click 2), 2 the second window with many pages.
  diagram: model, few { head, note }, many { head, note }. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <rect x="46" y="30" width="194" height="310" rx="12" class="dg-window" />
    <DgArrow d="M244 150 H296" tone="grey" />
    <IxGlyph kind="agent" :x="330" :y="150" :s="2.2" />
    <text x="330" y="200" text-anchor="middle" class="dg-b">{{ t.model }}</text>
    <g v-click="1">
      <g class="dg-slab-s"><rect x="60" y="306" width="120" height="28" rx="5" /><rect x="60" y="274" width="120" height="28" rx="5" /><rect x="60" y="242" width="120" height="28" rx="5" /></g>
      <g :style="{ fill: 'none', stroke: clicks > 1 ? '#b4b2c6' : '#543edc', strokeWidth: 4, strokeLinecap: 'round', transition: 'stroke 0.4s' }">
        <path d="M182 320 C 196 320, 196 288, 182 288" /><path d="M182 288 C 196 288, 196 256, 182 256" /><path d="M182 320 C 220 320, 220 256, 182 256" />
      </g>
      <text x="276" y="292" class="dg-b" style="font-size:17px" :style="{ fill: clicks > 1 ? '#8a88a3' : '#080635' }">{{ t.few.head }}</text>
      <text x="276" y="314" class="dg-note">{{ t.few.note }}</text>
    </g>
    <g v-click="2">
      <rect x="470" y="30" width="194" height="310" rx="12" class="dg-window" />
      <DgArrow d="M668 150 H720" tone="grey" />
      <IxGlyph kind="agent" :x="754" :y="150" :s="2.2" />
      <text x="754" y="200" text-anchor="middle" class="dg-b">{{ t.model }}</text>
      <g class="dg-slab-s"><rect v-for="i in 20" :key="i" x="484" :y="324 - 14.5 * (i - 1)" width="120" height="10" rx="3" /></g>
      <g style="fill:none;stroke:#543edc;stroke-width:0.6;opacity:0.55">
        <g v-for="i in 19" :key="i"><path v-for="j in 20 - i" :key="j" :d="`M606 ${329 - 14.5 * (i - 1)} C ${606 + 6 + 2.6 * j} ${329 - 14.5 * (i - 1)}, ${606 + 6 + 2.6 * j} ${329 - 14.5 * (i + j - 1)}, 606 ${329 - 14.5 * (i + j - 1)}`" /></g>
      </g>
      <text x="700" y="292" class="dg-b" style="font-size:17px">{{ t.many.head }}</text>
      <text x="700" y="314" class="dg-note">{{ t.many.note }}</text>
    </g>
  </svg>
</template>
