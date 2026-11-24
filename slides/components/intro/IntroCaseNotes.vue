<!-- Introduction, "The case notes". Facts move from the window to the case notes, a file outside the window, and come back when a step needs them.
  State 01: the window after a few turns (the order and more tool calls and results) and the empty case notes beside it. The case notes carry the doc glyph of the remember slide. Clicks: 1 the agent writes the facts to the case notes (an arrow out, the rows appear), 2 the old turns leave the window (the harness clears them; dashed outlines and a note where they were, gone at click 3), 3 a later step reads the case notes back (a violet slab drops in, an arrow back), 4 the small four moves diagram (DgFourMoves) top right, write it outside and shrink what is there lit.
  diagram: window { cap, base: [instructions, tool list, ticket] }, call, order, result, notes: { cap, note, rows: [3 or 4 lines, centred in the card] }, write, cleared, back, slab, moves: [the two moves' names, write then shrink]. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, clicks, now } = useDg()
const base = computed(() => [
  { label: t.value.window.base[0], tone: 'navy' },
  { label: t.value.window.base[1], tone: 'navy' },
  { label: t.value.window.base[2], h: 22 },
])
const turns = computed(() => [
  { label: t.value.call, h: 22, size: 14 },
  { label: t.value.order, h: 34, hi: 1 },
  { label: t.value.call, h: 22, size: 14 },
  { label: t.value.result, h: 34 },
  { label: t.value.call, h: 22, size: 14 },
  { label: t.value.result, h: 34 },
])
// outlines of the cleared turns at click 2, at the place the turns had (the window's floor, 4 apart, above the three base slabs)
const ghosts = computed(() => {
  let floor = 40 + 300 - 8 - (26 + 4) - (26 + 4) - (22 + 4)
  return turns.value.map((s) => { floor -= s.h; const y = floor; floor -= 4; return { y, h: s.h } })
})
const slabs = computed(() => clicks.value >= 2
  ? [...base.value, { label: t.value.slab, h: 26, at: 3 }]
  : [...base.value, ...turns.value])
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <DgWindow :x="130" :y="40" :w="210" :h="300" :cap="t.window.cap" :slabs="slabs" />
    <g v-if="clicks === 2">
      <rect v-for="(g, i) in ghosts" :key="i" x="142" :y="g.y" width="186" :height="g.h" rx="5" style="fill:none; stroke:#b4b2c6; stroke-width:1.5; stroke-dasharray:4 4" />
    </g>
    <DgStep :at="2">
      <text x="235" y="150" text-anchor="middle" class="dg-note" style="paint-order:stroke; stroke:#fff; stroke-width:6px">{{ t.cleared }}</text>
    </DgStep>

    <IxGlyph kind="doc" :x="590" :y="122" :s="1" />
    <text x="608" y="128" class="dg-cap">{{ t.notes.cap }}</text>
    <rect x="580" y="140" width="240" height="166" rx="10" class="ix-card" />
    <text x="700" y="334" text-anchor="middle" class="dg-note">{{ t.notes.note }}</text>
    <DgStep :at="1">
      <text v-for="(r, i) in t.notes.rows" :key="i" x="602" :y="229 + Math.round((i - (t.notes.rows.length - 1) / 2) * 34)" :class="{ 'dg-b': i === 0 }">{{ r }}</text>
    </DgStep>

    <DgStep :at="1">
      <DgArrow d="M352 203 H570" :tone="now(1) ? 'violet' : 'grey'" />
      <text x="460" y="191" text-anchor="middle" :class="now(1) ? 'dg-violet dg-b' : 'dg-note'">{{ t.write }}</text>
    </DgStep>
    <DgStep :at="3">
      <DgArrow d="M570 233 H352" :tone="now(3) ? 'violet' : 'navy'" />
      <text x="460" y="257" text-anchor="middle" class="dg-b" :class="{ 'dg-violet': now(3) }">{{ t.back }}</text>
    </DgStep>
    <DgStep :at="4">
      <DgFourMoves small :x="734" :y="0" :s="0.28" :lit="['write', 'shrink']" :names="['', t.moves[0], t.moves[1], '']" />
    </DgStep>
  </svg>
</template>
