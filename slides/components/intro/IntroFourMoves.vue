<!-- Introduction, "Four moves shape the window". The shared four moves diagram (DgFourMoves) in its slide form (ticket): the four moves on the support agent's ticket, one per click, and the window changes with each move.
  State 01: the window a few turns into the ticket: instructions, tool list, ticket and the turns so far (a tool call and a tool result). Clicks: 1 load it just in time (left): the orders tool returns one order, one slab comes in from the order history; 2 write it outside (right, bottom): the slab leaves to the case notes; 3 shrink what is there (bracket on the left): the old turns press into one slab, the case notes read back; 4 isolate it (right, top): a side window that holds the whole order history sends back one slab. Each move's name and its line on the ticket are violet at its click; earlier names navy, their marks grey.
  diagram: window { cap, base: [instructions, tool list, ticket] }, history, turns: [2 labels], order, notes, result, moves: [{ name, line: [lines], ticket: [lines] }] (four, in the order load, write, shrink, isolate). -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t } = useDg()
const names = computed(() => t.value.moves.map((m: any) => m.name))
const lines = computed(() => t.value.moves.map((m: any) => m.line))
const ticket = computed(() => ({
  doing: t.value.moves.map((m: any) => m.ticket),
  history: t.value.history, turns: t.value.turns, order: t.value.order, notes: t.value.notes, result: t.value.result,
}))
</script>

<template>
  <svg class="dg" viewBox="0 0 868 384">
    <DgFourMoves :at="1" :names="names" :lines="lines" :base="t.window.base" :cap="t.window.cap" :ticket="ticket" />
  </svg>
</template>
