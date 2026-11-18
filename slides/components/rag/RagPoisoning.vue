<!-- RAG, "Five texts among millions". Draws the slide; the words come from the page's frontmatter `diagram:`.
  Clicks: 1 five poisoned texts in the index (coral), 2 one reaches the window, and the attack success rate, 3 the takeaway (clicks 1 and 2 fade to half).
  diagram: index, indexNote, window, slots: [3, bottom up], poisoned, poisonedNote, poisonedSlot, rate, rateNote, takeaway. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, past } = useDg()
const POISON = [[40, 146], [152, 178], [88, 226], [200, 242], [24, 258]]
const fade = () => ({ opacity: past(2) ? 0.5 : 1, transition: 'opacity 0.4s' })
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <g transform="translate(0 -60)">
      <g style="fill:#dcdbe8">
        <g v-for="r in 10" :key="r"><circle v-for="c in 14" :key="c" :cx="8 + (c - 1) * 16" :cy="130 + (r - 1) * 16" r="4" /></g>
      </g>
      <text x="0" y="306" class="dg-b" style="font-size:17px">{{ t.index }}</text>
      <text x="0" y="328" class="dg-note">{{ t.indexNote }}</text>
      <DgArrow d="M232 214 H310" tone="grey" />
      <text x="320" y="110" class="dg-cap">{{ t.window }}</text>
      <rect x="320" y="120" width="180" height="180" rx="12" class="dg-window" />
      <DgSlab v-for="(l, i) in t.slots" :key="i" :x="332" :y="262 - i * 32" :w="156" :h="26" :label="l" :size="14" tone="soft" />
      <DgStep :at="1">
        <g :style="fade()">
          <g style="fill:#fc6b51;stroke:#fff;stroke-width:1.5"><circle v-for="([cx, cy], i) in POISON" :key="i" :cx="cx" :cy="cy" r="6" /></g>
          <text x="560" y="150" class="dg-b" style="font-size:17px;fill:#c2412a">{{ t.poisoned }}</text>
        </g>
        <text x="560" y="172" class="dg-note">{{ t.poisonedNote }}</text>
      </DgStep>
      <DgStep :at="2">
        <g :style="fade()">
          <DgSlab :x="332" :y="166" :w="156" :h="26" :label="t.poisonedSlot" :size="14" tone="coral" />
          <text x="556" y="262" class="dg-serif" style="font-size:72px;fill:#c2412a">{{ t.rate }}</text>
        </g>
        <text x="560" y="292" class="dg-b" style="font-size:17px">{{ t.rateNote }}</text>
      </DgStep>
    </g>
    <DgStep :at="3">
      <text x="434" y="312" text-anchor="middle" class="dg-serif dg-violet" style="font-size:22px">{{ t.takeaway }}</text>
    </DgStep>
  </svg>
</template>
