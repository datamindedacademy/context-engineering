<!-- Skills, "Typed from memory". The same headphones ticket, typed in by two colleagues from memory, side by side; under each typed request, the resolution and the reply it led to. The table form of "Back to the ticket" (SkillBothTickets): row caps on the left, two columns, the divider grows with the rows. The resolution is one bold line per column, with a large "≠" on the divider between them; no grey note under it since the simplification of 29 November 2026 (in the notes).
  State 01: the ticket (quoted, serif). Clicks: 1 the two typed requests (colleague A and B, monospace in white cards), 2 the two resolutions and the "≠", 3 the two replies (serif, in reply cards). The row of the current click is violet; earlier rows stay navy (the picture builds up).
  diagram: ticket (one line), cols: [two column heads], typed: { cap, cells: [[lines], [lines]] }, resolution: { cap, cells: [{ main }] (two) }, reply: { cap, cells: [[lines], [lines]] }. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t } = useDg()
// the two columns: left edge of each cell
const COL = [150, 530], W = 300
// the rows: the typed request (a card), the resolution (text), the reply (a card)
const TYPED = { y: 116, h: 64 }, RES = { y: 232 }, REPLY = { y: 272, h: 64 }
// bottom of each row, for the divider between the columns and the rule under the row
const BOT = [192, 256, 344]
const MONO = { fontFamily: 'ui-monospace, Menlo, monospace', fontSize: '14px' }
</script>

<template>
  <svg class="dg" viewBox="0 0 868 350">
    <text x="0" y="30" class="dg-cap">TICKET</text>
    <text :x="COL[0]" y="30" class="dg-serif" style="font-size:20px">{{ t.ticket }}</text>
    <path d="M0 72 H868" class="dg-line g" style="stroke-width:1" />

    <DgStep v-slot="{ now: n }" :at="1" :cap="t.typed.cap" :cx="0" :cy="TYPED.y + 36">
      <path :d="`M510 72 V${BOT[0]}`" class="dg-line g" style="stroke-width:1" />
      <g v-for="(c, k) in t.typed.cells" :key="k">
        <text :x="COL[k]" y="100" class="dg-b" :class="{ 'dg-violet': n }" style="font-size:16px">{{ t.cols[k] }}</text>
        <rect :x="COL[k]" :y="TYPED.y" :width="W" :height="TYPED.h" rx="6" class="ix-card" />
        <text v-for="(l, j) in c" :key="j" :x="COL[k] + 16" :y="TYPED.y + 27 + j * 21" :style="MONO">{{ l }}</text>
      </g>
      <path :d="`M0 ${BOT[0]} H868`" style="stroke:#e4e3ec; stroke-width:1" />
    </DgStep>

    <DgStep v-slot="{ now: n }" :at="2" :cap="t.resolution.cap" :cx="0" :cy="RES.y">
      <path :d="`M510 ${BOT[0]} V${RES.y - 30} M510 ${RES.y + 12} V${BOT[1]}`" class="dg-line g" style="stroke-width:1" />
      <g v-for="(c, k) in t.resolution.cells" :key="k">
        <text :x="COL[k]" :y="RES.y" class="dg-b" :class="{ 'dg-violet': n }" style="font-size:20px">{{ c.main }}</text>
      </g>
      <text x="510" :y="RES.y + 4" text-anchor="middle" class="dg-serif" :style="{ fontSize: '36px', fill: n ? '#543edc' : '#080635' }">≠</text>
      <path :d="`M0 ${BOT[1]} H868`" style="stroke:#e4e3ec; stroke-width:1" />
    </DgStep>

    <DgStep v-slot="{ now: n }" :at="3" :cap="t.reply.cap" :cx="0" :cy="REPLY.y + 22">
      <path :d="`M510 ${BOT[1]} V${BOT[2]}`" class="dg-line g" style="stroke-width:1" />
      <DgTag v-for="(c, k) in t.reply.cells" :key="k" :x="COL[k]" :y="REPLY.y" :w="W" :h="REPLY.h" :lines="c" :size="16" :lh="22" :bold="false" serif :hi="n" :bar="n ? 'violet' : 'navy'" />
    </DgStep>
  </svg>
</template>
