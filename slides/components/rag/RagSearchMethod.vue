<!-- RAG, "Search method". One query, three search methods in three beats: by meaning, by exact words (keyword search), both merged (hybrid search); the pipeline small in the corner, search lit. No grey notes under the caps (what each finds and misses is in the notes, simplification of 29 November 2026), so the ranked lists are larger.
  Each list ranked 1st, 2nd, 3rd, written as ranks left of the rows (29 November 2026). State 01: the query (cap and tag, top left). Clicks: 1 the search by meaning: its cap and its top three, ranked; the first (close in meaning, the wrong answer) turns coral; 2 keyword search: its cap and its only hit (violet at this click, navy outline after), and a grey "+" between the first two caps; 3 hybrid search: its cap and its top three, the first violet, and a grey "=" before its cap; the first two columns dim. Each column's cap is violet at its click.
  diagram: query { cap, text }, meaning { cap, rows: [3 labels] }, words { cap, rows: [labels] }, merged { cap, rows: [3 labels] }. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, now, clicks } = useDg()
const COL = [0, 300, 600]
const W = 280
// a rank, written as a rank: 1st, 2nd, 3rd
const ord = (n: number | string) => { const k = Number(n); const s = k % 100 >= 11 && k % 100 <= 13 ? 'th' : ['th', 'st', 'nd', 'rd'][k % 10] ?? 'th'; return `${k}${s}` }
const rowY = (i: number) => 146 + i * 58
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
      <DgStep :at="c + 1" :cap="col.cap" :cx="COL[c]" :cy="122">
        <g v-for="(r, i) in col.rows" :key="i">
          <text :x="COL[c] + 30" :y="rowY(i) + 29" text-anchor="end" class="dg-serif" :style="{ fontSize: '18px', fill: rank(c, i), transition: 'fill 0.4s' }">{{ ord(i + 1) }}</text>
          <DgSlab :x="COL[c] + 38" :y="rowY(i)" :w="W - 38" :h="46" anchor="start" :size="15" :label="r" :tone="tone(c, i)" />
        </g>
      </DgStep>
    </g>

    <!-- the merge, on the caps line: meaning + exact words = hybrid search -->
    <g v-click="2"><text x="276" y="129" text-anchor="middle" class="dg-serif" style="font-size:26px; fill:#8a88a3">+</text></g>
    <g v-click="3"><text x="576" y="129" text-anchor="middle" class="dg-serif" style="font-size:26px; fill:#8a88a3">=</text></g>
  </svg>
</template>
