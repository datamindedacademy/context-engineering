<!-- Skills, "Back to the ticket". The headphones ticket and the silent earbud ticket side by side, and the same steps of the broken-item skill for both, one row per step: the skill that loads, the facts from the script, the resolution, the reply in the team's form (a reply card with its four points).
  State 01: the two tickets (quoted, serif) with their customers. Clicks: 1 to 4 one row each (SKILL, FACTS, RESOLUTION, REPLY); the row of the current click is violet, earlier rows stay navy (the picture builds up). The divider between the columns grows with the rows.
  diagram: tickets: [{ lines: [3 lines], customer }] (two), rows: [{ cap, mono?, cells: [two], notes?: [two] }] (four; the last row's cells are lists of four short lines, drawn as reply cards). -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t } = useDg()
// the two ticket columns: left edge of the quote and the cells
const COL = [150, 530]
// baseline of each text row; the last row (the reply) is a card from CARD.y
const ROW = [140, 178, 216]
const CARD = { y: 234, w: 250, h: 90, lh: 19 }
// bottom of each row, for the divider between the columns and the rule under the row
const BOT = [156, 194, 232, 326]
const MONO = { fontFamily: 'ui-monospace, Menlo, monospace' }
</script>

<template>
  <svg class="dg" viewBox="0 0 868 330">
    <g v-for="(tk, k) in t.tickets" :key="k">
      <text v-for="(l, j) in tk.lines" :key="j" :x="COL[k]" :y="22 + j * 24" class="dg-serif" style="font-size:18px">{{ l }}</text>
      <text :x="COL[k]" y="96" class="dg-note">{{ tk.customer }}</text>
    </g>
    <path d="M510 0 V116" class="dg-line g" style="stroke-width:1" />
    <path d="M0 116 H868" class="dg-line g" style="stroke-width:1" />

    <DgStep v-for="(r, i) in t.rows" :key="i" v-slot="{ now: n }" :at="i + 1" :cap="r.cap" :cx="0" :cy="ROW[i] ?? CARD.y + 22">
      <path :d="`M510 ${i === 0 ? 116 : BOT[i - 1]} V${BOT[i]}`" class="dg-line g" style="stroke-width:1" />
      <template v-for="(c, k) in r.cells" :key="k">
        <DgTag v-if="Array.isArray(c)" :x="COL[k]" :y="CARD.y" :w="CARD.w" :h="CARD.h" :lines="c" :size="15" :lh="CARD.lh" :bold="false" :hi="n" :bar="n ? 'violet' : 'navy'" />
        <template v-else>
          <text :x="COL[k]" :y="ROW[i]" class="dg-b" :class="{ 'dg-violet': n }" :style="{ fontSize: '16px', ...(r.mono ? MONO : {}) }">{{ c }}</text>
          <text v-if="r.notes && r.notes[k]" :x="COL[k] + 130" :y="ROW[i]" class="dg-note">{{ r.notes[k] }}</text>
        </template>
      </template>
      <path v-if="i < t.rows.length - 1" :d="`M0 ${BOT[i]} H868`" style="stroke:#e4e3ec; stroke-width:1" />
    </DgStep>
  </svg>
</template>
