<!-- Introduction, "One order, not the history". The orders tool before and after: the same tool, called with the item and the month, finds the order in code and returns only it.
  State 01: the old call, the tool and its result (the whole order history), grey: a callback of the first ticket. Clicks: 1 the new call, with the item and the month, 2 the arrow into the tool, the tool and its note: code finds the order, 3 the result: the same document with one row, violet, with its facts, 4 the small four moves diagram (DgFourMoves) top right, load it just in time lit.
  diagram: before: [cap, call], after: [cap, call], tool, history: [2 lines], find: [2 lines], order: [label, then note lines], move: the move's name under the small diagram. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
const MONO = 'font-family:ui-monospace, Menlo, monospace; font-size:14px'
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <!-- before: grey, the first ticket's call -->
    <text x="40" y="34" class="dg-cap">{{ t.before[0] }}</text>
    <g class="ix-done">
      <DgTag :x="40" :y="56" :w="334" :h="40" :lines="''" bar="navy" />
      <text x="56" y="81" :style="MONO + '; fill:#8a88a3'">{{ t.before[1] }}</text>
    </g>
    <DgArrow d="M378 76 H418" tone="grey" />
    <DgSlab :x="424" :y="52" :w="130" :h="48" :rx="8" tone="paper" :label="t.tool" muted />
    <DgArrow d="M558 76 H604" tone="grey" />
    <g class="dg-slab-s">
      <rect x="610" y="38" width="96" height="140" rx="5" />
      <rect v-for="r in 9" :key="r" x="622" :y="40 + r * 13" width="72" height="6" rx="3" style="fill:#e4e3ec; stroke:none" />
    </g>
    <text x="722" y="150" class="dg-b" style="font-size:17px; fill:#8a88a3">{{ t.history[0] }}</text>
    <text x="722" y="172" class="dg-note">{{ t.history[1] }}</text>

    <path d="M40 210 H828" class="dg-line g" style="stroke-width:1" />

    <!-- after: the same tool, with the item and the month -->
    <DgStep :at="1">
      <text x="40" y="250" class="dg-cap" :class="{ 'dg-violet': now(1) }">{{ t.after[0] }}</text>
      <DgTag :x="40" :y="272" :w="334" :h="40" :lines="''" :bar="now(1) ? 'violet' : 'navy'" />
      <text x="56" y="297" :style="MONO" :class="{ 'dg-violet': now(1) }">{{ t.after[1] }}</text>
    </DgStep>
    <DgStep :at="2">
      <DgArrow d="M378 292 H418" :tone="now(2) ? 'violet' : 'navy'" />
      <DgSlab :x="424" :y="268" :w="130" :h="48" :rx="8" :tone="now(2) ? 'violet' : 'navy'" :label="t.tool" bold />
      <text x="489" y="342" text-anchor="middle" class="dg-b" :class="{ 'dg-violet': now(2) }">{{ t.find[0] }}</text>
      <text x="489" y="364" text-anchor="middle" class="dg-note">{{ t.find[1] }}</text>
    </DgStep>
    <DgStep :at="3">
      <DgArrow d="M558 292 H604" :tone="now(3) ? 'violet' : 'navy'" />
      <g class="dg-slab-v">
        <rect x="610" y="270" width="96" height="44" rx="5" />
        <rect x="622" y="289" width="72" height="6" rx="3" style="fill:#c9c1f5; stroke:none" />
      </g>
      <text x="722" y="290" class="dg-b dg-violet" style="font-size:17px">{{ t.order[0] }}</text>
      <text v-for="(l, j) in t.order.slice(1)" :key="j" x="722" :y="312 + j * 20" class="dg-note">{{ l }}</text>
    </DgStep>
    <DgStep :at="4">
      <DgFourMoves small :x="734" :y="0" :s="0.28" lit="load" :names="[t.move, '', '', '']" />
    </DgStep>
  </svg>
</template>
