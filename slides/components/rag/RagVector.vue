<!-- RAG, "An embedding is a vector". One word becomes a vector; the words of the exercise notebook as points; the similarity of two pairs. The map is the notebook's own picture: the positions are the two PCA directions of the course's embedding model (BAAI/bge-small-en-v1.5), measured 27 November 2026, not drawn by hand. State 01: left, a word (a tag), the embedding model (navy box) and the vector it returns (white box, monospace), with its size (one bold line). Clicks: 1 the map: a pale panel with its cap and the notebook's words as points, close in meaning close together; 2 SIMILARITY: under the map, one row per pair, high to low: the pair, a bar of its similarity (violet for the close pair, grey for the far one at this click, navy after) and its value. What a low value means is in the notes. Since the polish of 29 November 2026 the map is taller (262) with 15px labels, and the left column and the similarity rows are larger.
  diagram: text, model, vector, vectorNote, map { cap }, words: [16 words, the notebook's list in its order: refund, money back, reimbursement, parcel, package, delivery, sweater, jacket, t-shirt, kettle, toaster, blender, work, water cooler, amazon, complaint], similarity { cap, pairs: [{ a, v (0 to 1) }] (two, high to low; the last, lowest, is grey) }. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
// PCA of the notebook's words with the course model (x, y), and the side of each label
const PCA: [number, number, 'r' | 'l'][] = [
  [-0.362, 0.242, 'l'], [-0.303, 0.258, 'r'], [-0.449, 0.087, 'r'],
  [-0.193, -0.343, 'r'], [-0.077, -0.220, 'r'], [-0.176, -0.277, 'l'],
  [0.319, -0.169, 'r'], [0.281, -0.266, 'r'], [0.134, -0.158, 'r'],
  [0.305, 0.152, 'r'], [0.261, 0.205, 'l'], [0.129, 0.258, 'l'],
  [0.090, 0.081, 'r'], [0.299, 0.244, 'r'], [-0.065, -0.067, 'r'], [-0.194, -0.025, 'l'],
]
const px = (x: number) => 344 + ((x + 0.47) / 0.82) * 440
const py = (y: number) => 72 + ((0.29 - y) / 0.65) * 162
const pts = computed(() => (t.value.words ?? []).map((w: string, i: number) => ({ w, x: px(PCA[i][0]), y: py(PCA[i][1]), side: PCA[i][2] })))
const low = computed(() => Math.min(...(t.value.similarity?.pairs ?? []).map((p: any) => p.v)))
const BAR = 220
</script>

<template>
  <svg class="dg" viewBox="0 0 868 354">
    <!-- the word, the model, the vector -->
    <DgTag :x="0" :y="56" :w="160" :h="46" :lines="t.text" serif :size="22" :bold="false" bar="navy" />
    <DgArrow d="M80 108 V140" />
    <DgSlab :x="0" :y="146" :w="200" :h="46" :rx="8" :label="t.model" tone="navy" :size="17" />
    <DgArrow d="M80 198 V230" />
    <rect x="0" y="236" width="280" height="46" rx="5" style="fill:#fff; stroke:#080635; stroke-width:1.5" />
    <text x="14" y="265" style="font-family: 'DM Mono', ui-monospace, Menlo, monospace; font-size: 16px; fill: #080635">{{ t.vector }}</text>
    <text x="0" y="316" class="dg-b" style="font-size:17px">{{ t.vectorNote }}</text>

    <!-- 1 · the map -->
    <DgStep :at="1">
      <rect x="316" y="0" width="552" height="262" rx="12" style="fill:#f3f3f7" />
      <text x="336" y="30" class="dg-cap" :class="{ 'dg-violet': now(1) }">{{ t.map.cap }}</text>
      <g v-for="(p, i) in pts" :key="i">
        <circle :cx="p.x" :cy="p.y" r="5" :style="{ fill: now(1) ? '#543edc' : '#080635', transition: 'fill 0.4s' }" />
        <text :x="p.side === 'r' ? p.x + 10 : p.x - 10" :y="p.y + 5" :text-anchor="p.side === 'r' ? 'start' : 'end'" style="font-size:15px; fill:#080635">{{ p.w }}</text>
      </g>
    </DgStep>

    <!-- 2 · similarity: one number per pair -->
    <DgStep :at="2" :cap="t.similarity.cap" :cx="316" :cy="292">
      <g v-for="(p, i) in t.similarity.pairs" :key="i">
        <text x="316" :y="320 + i * 28" style="font-size:16px; fill:#080635">{{ p.a }}</text>
        <rect x="596" :y="308 + i * 28" :width="BAR" height="14" rx="3" style="fill:#efeef4" />
        <rect x="596" :y="308 + i * 28" :width="BAR * p.v" height="14" rx="3"
          :style="{ fill: now(2) ? (p.v === low ? '#b4b2c6' : '#543edc') : '#080635', transition: 'fill 0.4s' }" />
        <text x="868" :y="320 + i * 28" text-anchor="end" class="dg-b" style="font-size:16px">{{ p.v.toFixed(2) }}</text>
      </g>
    </DgStep>
  </svg>
</template>
