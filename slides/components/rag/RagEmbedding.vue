<!-- RAG, "Embedding". The index as one embedding model places it: every chunk a point, close in meaning is close together; the pipeline small in the corner, embedding lit. A drawing, not measured positions. Since the polish of 29 November 2026 the map is 350 high (the positions stretched from the 304-high grid) with larger labels, and the rule tag sits lower, under the corner pipeline.
  State 01: the map (a pale panel with its cap) with four groups of grey points and their names; the returns rule sits at the edge of the returns group, the size guide at the edge of the sizes group (navy points). Clicks: 1 the query lands as a violet point between them, nearer the size guide; two violet lines join it to both, which get their labels (with their ranks); a small grey point nearer still is the first result (old, a grey label: the archived returns page, said on "Refining"); 2 the size guide's point and label turn coral (the near miss; what the model decided is in the notes); 3 the rule, as a tag with a violet bar, on the right of the map: another model gives the same texts another similarity (since the second polish pass of 29 November 2026; the training data and the languages behind it are in the notes).
  diagram: cap, groups: [{ name }] (four: payments, late parcels, returns, sizes and care), query, answer, miss, first (the small label of the first result, optional), rule: [lines]. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, now, clicks } = useDg()
const missOn = computed(() => clicks.value >= 2)
// four groups of chunks: points and where the group's name sits
// the map is drawn on a 304-high grid and stretched to the panel's height (H) by K
const H = 350, K = H / 304
const GROUPS = [
  { pts: [[90, 92], [118, 82], [134, 108], [102, 120], [76, 112]], lx: 60, ly: 148 },
  { pts: [[100, 226], [130, 216], [148, 242], [114, 256], [86, 246]], lx: 64, ly: 286 },
  { pts: [[372, 104], [398, 122], [388, 84], [352, 94]], lx: 410, ly: 80 },
  { pts: [[420, 236], [450, 226], [462, 254], [432, 264]], lx: 400, ly: 292 },
].map(g => ({ pts: g.pts.map(p => [p[0], p[1] * K]), lx: g.lx, ly: g.ly * K }))
const Q = [376, 176 * K]
const CUR = [340, 128 * K]
const ARC = [380, 206 * K]
// the first result: the archived returns page, a little nearer the query than the size guide
const OLD = [398, 158 * K]
</script>

<template>
  <RagPipeline small lit="embedding" />
  <svg class="dg" :viewBox="`0 0 868 ${H}`">
    <rect x="0" y="0" width="520" :height="H" rx="12" style="fill:#f3f3f7" />
    <text x="20" y="30" class="dg-cap">{{ t.cap }}</text>

    <g v-for="(g, i) in GROUPS" :key="i">
      <circle v-for="(p, j) in g.pts" :key="j" :cx="p[0]" :cy="p[1]" r="5" style="fill:#b4b2c6" />
      <text :x="g.lx" :y="g.ly" class="dg-note" style="font-size:15px">{{ t.groups[i].name }}</text>
    </g>

    <!-- the returns rule and the size guide -->
    <circle :cx="CUR[0]" :cy="CUR[1]" r="6" style="fill:#080635" />
    <circle :cx="ARC[0]" :cy="ARC[1]" r="6" :style="{ fill: missOn ? '#c2412a' : '#080635', transition: 'fill 0.4s' }" />

    <!-- 1 · the query lands next to both -->
    <g v-click="1">
      <DgArrow :d="`M${Q[0]} ${Q[1]} L${CUR[0]} ${CUR[1]}`" tone="violet" :head="false" :width="1.5" />
      <DgArrow :d="`M${Q[0]} ${Q[1]} L${ARC[0]} ${ARC[1]}`" tone="violet" :head="false" :width="1.5" />
      <g v-if="t.first">
        <circle :cx="OLD[0]" :cy="OLD[1]" r="4" style="fill:#8a88a3" />
        <text :x="OLD[0] + 10" :y="OLD[1] + 4" class="dg-note" style="font-size:14px">{{ t.first }}</text>
      </g>
      <circle :cx="Q[0]" :cy="Q[1]" r="7" style="fill:#543edc" />
      <text :x="Q[0] - 14" :y="Q[1] + 5" text-anchor="end" class="dg-b" style="font-size:16px; fill:#543edc">{{ t.query }}</text>
      <text :x="CUR[0] - 12" :y="CUR[1] + 5" text-anchor="end" class="dg-b" style="font-size:15px; fill:#080635">{{ t.answer }}</text>
      <text :x="ARC[0] + 14" :y="ARC[1] + 5" class="dg-b" :style="{ fontSize: '15px', fill: missOn ? '#c2412a' : '#080635', transition: 'fill 0.4s' }">{{ t.miss }}</text>
    </g>

    <!-- 2 · the near miss turns coral (above); 3 · the rule -->
    <g v-click="3">
      <DgTag :x="552" :y="186" :w="316" :h="72" :lines="t.rule" :size="19" :lh="26" bar="violet" :hi="now(3)" />
    </g>
  </svg>
</template>
