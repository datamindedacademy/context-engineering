<!-- RAG, "Texts with a similar meaning have similar vectors" (30 November 2026). The 16 words of the exercise notebook on the plot of the slide before (RagPlot, the same axes), and the similarity of two pairs as one number each. The positions are the two PCA directions of the course's embedding model (BAAI/bge-small-en-v1.5), measured 27 November 2026, not drawn by hand; the similarities use all 384 numbers (the notebook's `similarity` function).
  State 01: the plot with every word as a point (violet at this state, then navy). Clicks: 1 the first pair: a violet line between its two points, and on the right its row (the pair, a bar, the value); 2 the second pair: a grey dashed line between its points and its row with a grey bar; the first pair turns navy.
  diagram: words: [16 words, the notebook's list in its order: refund, money back, reimbursement, parcel, package, delivery, sweater, jacket, t-shirt, kettle, toaster, blender, work, water cooler, amazon, complaint], similarity { cap, note (one grey line under the cap), pairs: [{ a, b (two words of the list), v (0 to 1) }] (two, high to low) }. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, clicks, now } = useDg()
// PCA of the notebook's words with the course model (x, y), and the side of each label
const PCA: [number, number, 'r' | 'l'][] = [
  [-0.362, 0.242, 'l'], [-0.303, 0.258, 'r'], [-0.449, 0.087, 'r'],
  [-0.193, -0.343, 'r'], [-0.077, -0.220, 'l'], [-0.176, -0.277, 'l'],
  [0.319, -0.169, 'r'], [0.281, -0.266, 'r'], [0.134, -0.158, 'r'],
  [0.305, 0.152, 'r'], [0.261, 0.205, 'l'], [0.129, 0.258, 'r'],
  [0.090, 0.081, 'r'], [0.299, 0.244, 'r'], [-0.065, -0.067, 'l'], [-0.194, -0.025, 'l'],
]
const pts = computed(() => (t.value.words ?? []).map((w: string, i: number) => ({ label: w, vx: PCA[i][0], vy: PCA[i][1], side: PCA[i][2], tone: now(0) ? 'violet' : 'navy' })))
const at = (w: string) => PCA[(t.value.words ?? []).indexOf(w)] ?? [0, 0]
const BAR = 176
</script>

<template>
  <svg class="dg" viewBox="0 0 868 346">
    <RagPlot :x="20" :y="8" :w="560" :h="320" :points="pts" plain>
      <template #default="{ px, py }">
        <g v-for="(p, i) in t.similarity.pairs" :key="i">
          <path v-if="clicks >= i + 1" :d="`M${px(at(p.a)[0])} ${py(at(p.a)[1])} L${px(at(p.b)[0])} ${py(at(p.b)[1])}`"
            :style="{ stroke: i === 0 ? (now(1) ? '#543edc' : '#080635') : '#8a88a3', strokeWidth: 2.5, strokeDasharray: i === 0 ? 'none' : '5 5' }" />
        </g>
      </template>
    </RagPlot>

    <!-- the similarity of two pairs: one number each -->
    <DgStep :at="1">
      <text x="640" y="30" class="dg-cap" :class="{ 'dg-violet': now(1) }">{{ t.similarity.cap }}</text>
      <text x="640" y="54" style="font-size:14px; fill:#8a88a3">{{ t.similarity.note }}</text>
    </DgStep>
    <g v-for="(p, i) in t.similarity.pairs" :key="i">
      <DgStep :at="i + 1">
        <text x="640" :y="104 + i * 84" style="font-size:17px; fill:#080635">{{ p.a }} · {{ p.b }}</text>
        <rect x="640" :y="116 + i * 84" :width="BAR" height="14" rx="3" style="fill:#efeef4" />
        <rect x="640" :y="116 + i * 84" :width="BAR * p.v" height="14" rx="3" :style="{ fill: i === 1 ? '#b4b2c6' : (now(1) ? '#543edc' : '#080635'), transition: 'fill 0.4s' }" />
        <text x="868" :y="129 + i * 84" text-anchor="end" class="dg-b" style="font-size:17px">{{ p.v.toFixed(2) }}</text>
      </DgStep>
    </g>
  </svg>
</template>
