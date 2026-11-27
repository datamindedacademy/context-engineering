<!-- RAG, "An embedding is a vector". One word becomes a vector; the words of the exercise notebook as points; the similarity of three pairs. The map is the notebook's own picture: the positions are the two PCA directions of the course's embedding model (BAAI/bge-small-en-v1.5), measured 27 November 2026, not drawn by hand. State 01: left, a word (a tag), the embedding model (navy box) and the vector it returns (white box, monospace), with its note. Clicks: 1 the map: a pale panel with its cap and the notebook's words as points, close in meaning close together; 2 SIMILARITY: under the map, one row per pair, high to low: the pair, a bar of its similarity (violet for the close pairs, grey for the far one at this click, navy after) and its value; under the rows, a grey line on what a low value means.
  diagram: text, model, vector, vectorNote, map { cap }, words: [16 words, the notebook's list in its order: refund, money back, reimbursement, parcel, package, delivery, sweater, jacket, t-shirt, kettle, toaster, blender, work, water cooler, amazon, complaint], similarity { cap, pairs: [{ a, v (0 to 1) }] (three, high to low; the last, lowest, is grey), low (a grey line under the rows: what a low value means) }. -->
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
const py = (y: number) => 62 + ((0.29 - y) / 0.65) * 128
const pts = computed(() => (t.value.words ?? []).map((w: string, i: number) => ({ w, x: px(PCA[i][0]), y: py(PCA[i][1]), side: PCA[i][2] })))
const low = computed(() => Math.min(...(t.value.similarity?.pairs ?? []).map((p: any) => p.v)))
const BAR = 200
</script>

<template>
  <svg class="dg" viewBox="0 0 868 344">
    <!-- the word, the model, the vector -->
    <DgTag :x="0" :y="40" :w="150" :h="42" :lines="t.text" serif :size="21" :bold="false" bar="navy" />
    <DgArrow d="M75 88 V116" />
    <DgSlab :x="0" :y="120" :w="190" :h="42" :rx="8" :label="t.model" tone="navy" :size="16" />
    <DgArrow d="M75 168 V196" />
    <rect x="0" y="200" width="270" height="42" rx="5" style="fill:#fff; stroke:#080635; stroke-width:1.5" />
    <text x="14" y="226" style="font-family: 'DM Mono', ui-monospace, Menlo, monospace; font-size: 15px; fill: #080635">{{ t.vector }}</text>
    <text x="0" y="270" class="dg-b" style="font-size:16px">{{ t.vectorNote }}</text>

    <!-- 1 · the map -->
    <DgStep :at="1">
      <rect x="316" y="0" width="552" height="212" rx="12" style="fill:#f3f3f7" />
      <text x="336" y="28" class="dg-cap" :class="{ 'dg-violet': now(1) }">{{ t.map.cap }}</text>
      <g v-for="(p, i) in pts" :key="i">
        <circle :cx="p.x" :cy="p.y" r="5" :style="{ fill: now(1) ? '#543edc' : '#080635', transition: 'fill 0.4s' }" />
        <text :x="p.side === 'r' ? p.x + 10 : p.x - 10" :y="p.y + 5" :text-anchor="p.side === 'r' ? 'start' : 'end'" style="font-size:14px; fill:#080635">{{ p.w }}</text>
      </g>
    </DgStep>

    <!-- 2 · similarity: one number per pair -->
    <DgStep :at="2" :cap="t.similarity.cap" :cx="316" :cy="240">
      <g v-for="(p, i) in t.similarity.pairs" :key="i">
        <text x="316" :y="266 + i * 25" style="font-size:15px; fill:#080635">{{ p.a }}</text>
        <rect x="616" :y="255 + i * 25" :width="BAR" height="12" rx="3" style="fill:#efeef4" />
        <rect x="616" :y="255 + i * 25" :width="BAR * p.v" height="12" rx="3"
          :style="{ fill: now(2) ? (p.v === low ? '#b4b2c6' : '#543edc') : '#080635', transition: 'fill 0.4s' }" />
        <text x="868" :y="266 + i * 25" text-anchor="end" class="dg-b" style="font-size:15px">{{ p.v.toFixed(2) }}</text>
      </g>
      <text x="316" y="340" class="dg-note">{{ t.similarity.low }}</text>
    </DgStep>
  </svg>
</template>
