<!-- Introduction, "Four moves shape the window". The shared four moves diagram (DgFourMoves) in its slide form: the four moves in general terms, one per click, and the window changes with each move. Each move shows its name and its one line; the optional third line per move (ticket) is left out since feedback round 2.
  State 01: the window a few turns into a task: instructions, tool list, user message and the turns so far (a tool call and a tool result). Clicks: 1 load it just in time (left): one slab comes in from all the data; 2 write it outside (right, bottom): the slab leaves to the notes; 3 shrink what is there (bracket on the left): the old turns press into one slab, the notes read back; 4 isolate it (right, top): a side window that holds all the data sends back one slab. Each move's name is violet at its click; earlier names navy, their marks grey.
  diagram: window { cap, base: [instructions, tool list, user message] }, history (the data stack's note), turns: [2 labels], order (the slab that comes in), notes, result, moves: [{ name, line: [lines], ticket?: [lines] }] (four, in the order load, write, shrink, isolate). -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t } = useDg()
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
  </svg>
</template>
