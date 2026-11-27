<!-- Skills, "Back to the ticket". The headphones ticket and the silent earbud ticket side by side, and the same steps of the refund skill for both, one row per step (for example the skill that loads, the resolution, the reply). A row with `span` holds one line that both tickets share, across both columns (the divider stops above it). Text only, few words: the exact values are in the notes.
  State 01: the two tickets (quoted, serif). Clicks: one row per click; the row of the current click is violet, earlier rows stay navy (the picture builds up). The divider between the columns grows with the rows.
  diagram: tickets: [{ lines: [lines] }] (two), rows: [{ cap, mono?, cells: [two] } | { cap, span }]. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t } = useDg()
// the two ticket columns: left edge of the quote and the cells
const COL = [170, 540], MID = 520, RH = 90
const MONO = { fontFamily: 'ui-monospace, Menlo, monospace' }
// the rule under the tickets, from the longest ticket
const RULE = computed(() => 24 + (Math.max(...(t.value.tickets ?? []).map((k: any) => k.lines.length)) - 1) * 30 + 34)
// baseline and bottom of each row
const base = (i: number) => RULE.value + i * RH + 54
const bot = (i: number) => RULE.value + (i + 1) * RH
const H = computed(() => bot((t.value.rows ?? []).length - 1) + 8)
</script>

<template>
  <svg class="dg" :viewBox="`0 0 868 ${H}`" style="margin-top: 18px">
    <g v-for="(tk, k) in t.tickets" :key="k">
      <text v-for="(l, j) in tk.lines" :key="j" :x="COL[k]" :y="24 + j * 30" class="dg-serif" style="font-size:22px">{{ l }}</text>
    </g>
    <path :d="`M${MID} 0 V${RULE}`" class="dg-line g" style="stroke-width:1" />
    <path :d="`M0 ${RULE} H868`" class="dg-line g" style="stroke-width:1" />

    <DgStep v-for="(r, i) in t.rows" :key="i" v-slot="{ now: n }" :at="i + 1" :cap="r.cap" :cx="0" :cy="base(i)">
      <path v-if="!r.span" :d="`M${MID} ${i === 0 ? RULE : bot(i - 1)} V${bot(i)}`" class="dg-line g" style="stroke-width:1" />
      <text v-if="r.span" :x="(COL[0] + 868) / 2" :y="base(i)" text-anchor="middle" class="dg-serif" :class="{ 'dg-violet': n }" style="font-size:22px">{{ r.span }}</text>
      <template v-else>
        <text v-for="(c, k) in r.cells" :key="k" :x="COL[k]" :y="base(i)" class="dg-b" :class="{ 'dg-violet': n }" :style="{ fontSize: '20px', ...(r.mono ? MONO : {}) }">{{ c }}</text>
      </template>
      <path v-if="i < t.rows.length - 1" :d="`M0 ${bot(i)} H868`" style="stroke:#e4e3ec; stroke-width:1" />
    </DgStep>
  </svg>
</template>
