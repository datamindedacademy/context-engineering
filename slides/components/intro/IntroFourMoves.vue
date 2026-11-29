<!-- Introduction, "Four moves shape the window". The shared four moves diagram (DgFourMoves) in its slide form: the four moves in general terms, one per click, and the window changes with each move. Each move shows its name and its one line; the optional third line per move (ticket) is left out since feedback round 2.
  State 01: the window a few turns into a task: instructions, tool list, user message and the turns so far (a tool call and a tool result). Clicks: 1 load it just in time (left): one slab comes in from all the data; 2 write it outside (right, bottom): a copy of the slab goes to the notes, and the loaded slab stays in the window (grey) until the end, so the load and write arrows end on it (the slab is narrower than the others, so the isolate arrow passes beside it); 3 shrink what is there (bracket on the left): the old turns press into one slab, the notes read back; 4 isolate it (right, top): a side window that holds all the data sends back one slab. Each move's name is violet at its click; earlier names navy, their marks grey.
  diagram: window { cap, base: [instructions, tool list, user message] }, history (the data stack's note), turns: [2 labels], order (the slab that comes in), notes, result, moves: [{ name, line: [lines], ticket?: [lines] }] (four, in the order load, write, shrink, isolate). -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
// the kept slab is narrow: its label on two lines, split at the last space
const kept = computed(() => { const o = String(t.value.order ?? ''); const k = o.lastIndexOf(' '); return k < 0 ? [o] : [o.slice(0, k), o.slice(k + 1)] })
const names = computed(() => t.value.moves.map((m: any) => m.name))
const lines = computed(() => t.value.moves.map((m: any) => m.line))
const ticket = computed(() => ({
  doing: t.value.moves.map((m: any) => m.ticket ?? []),
  history: t.value.history, turns: t.value.turns, order: t.value.order, notes: t.value.notes, result: t.value.result,
}))
</script>

<template>
  <svg class="dg" viewBox="0 0 868 384">
    <DgFourMoves :at="1" :names="names" :lines="lines" :base="t.window.base" :cap="t.window.cap" :ticket="ticket" />
    <!-- the loaded slab stays in the window from write on: write it outside keeps a copy of the facts outside, so the load and write arrows keep ending on a slab -->
    <!-- narrower than the window so the isolate arrow (x 482) passes beside it; a short line joins it to the write arrow -->
    <template v-if="clicks >= 2">
      <DgSlab :x="362" :y="178" :w="112" :h="30" tone="soft" :label="kept" :size="12" :lh="13" muted />
      <path d="M476 192 H522" class="dg-line" :style="{ stroke: clicks === 2 ? '#543edc' : '#b4b2c6', transition: 'stroke 0.4s' }" />
    </template>
  </svg>
</template>
