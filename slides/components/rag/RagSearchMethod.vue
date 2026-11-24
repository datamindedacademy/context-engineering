<!-- RAG, "Search method". One query, three search methods in three beats: by meaning, by exact words (keyword search), both merged (hybrid search); the pipeline small in the corner, search lit. State 01: the query (cap and tag, top left). Clicks: 1 the search by meaning: its cap, its two-line note (what it finds, what it misses) and its top three, ranked; the first (close in meaning, the wrong answer) turns coral; 2 keyword search: its cap, its note (what it finds, what it misses) and its only hit (violet at this click, navy outline after), with a grey note under it, and a grey "+" between the first two caps; 3 hybrid search: its cap, its note and its top three, the first violet, and a grey "=" before its cap; the first two columns dim. Each column's cap is violet at its click.
  diagram: query { cap, text }, meaning { cap, note: [lines], rows: [3 labels] }, words { cap, note: [lines], rows: [labels], none }, merged { cap, note: [lines], rows: [3 labels] }. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, now, clicks } = useDg()
const COL = [0, 300, 600]
const W = 268
const rowY = (i: number) => 186 + i * 44
// the merged list is the result: the two lists that feed it dim once it is shown
const merged = computed(() => clicks.value >= 3)
const tone = (c: number, i: number) => (c === 2 && i === 0 ? 'violet' : c === 0 && i === 0 ? 'coral' : c === 1 && i === 0 && now(2) ? 'violet' : 'ink')
const rank = (c: number, i: number) => (c === 2 && i === 0 ? '#543edc' : c === 0 && i === 0 ? '#c2412a' : c === 1 && i === 0 && now(2) ? '#543edc' : '#8a88a3')
</script>

<template>
  <RagPipeline small lit="search" />
  <svg class="dg" viewBox="0 0 868 320">
    <text x="0" y="14" class="dg-cap">{{ t.query.cap }}</text>
    <DgTag :x="0" :y="24" :w="240" :h="40" :lines="t.query.text" :size="17" bar="navy" />

    <!-- three columns: meaning, exact words, merged -->
    <g v-for="(col, c) in [t.meaning, t.words, t.merged]" :key="c" :class="{ 'dg-dim': c < 2 && merged }">
      <DgStep :at="c + 1" :cap="col.cap" :cx="COL[c]" :cy="128">
        <text v-for="(l, j) in [].concat(col.note)" :key="`n${j}`" :x="COL[c]" :y="150 + j * 19" class="dg-note">{{ l }}</text>
        <g v-for="(r, i) in col.rows" :key="i">
          <text :x="COL[c] + 8" :y="rowY(i) + 23" text-anchor="middle" class="dg-serif" :style="{ fontSize: '20px', fill: rank(c, i), transition: 'fill 0.4s' }">{{ i + 1 }}</text>
          <DgSlab :x="COL[c] + 24" :y="rowY(i)" :w="W - 24" :h="34" anchor="start" :size="14" :label="r" :tone="tone(c, i)" />
        </g>
        <text v-if="col.none" :x="COL[c] + 24" :y="rowY(1) + 22" class="dg-note">{{ col.none }}</text>
      </DgStep>
    </g>

    <!-- the merge, on the caps line: meaning + exact words = hybrid search -->
    <g v-click="2"><text x="276" y="135" text-anchor="middle" class="dg-serif" style="font-size:26px; fill:#8a88a3">+</text></g>
    <g v-click="3"><text x="576" y="135" text-anchor="middle" class="dg-serif" style="font-size:26px; fill:#8a88a3">=</text></g>
  </svg>
</template>
