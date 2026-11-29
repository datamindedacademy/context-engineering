<!-- Skills, "MCP server or skill". One service of the store reached two ways, side by side: through an MCP server, or through a skill whose SKILL.md tells the agent which CLI commands or API calls to run. A table: row caps on the left, two columns, the divider grows with the rows (the form "Typed from memory" had until 30 November 2026). In each row the side that wins is bold; the other is plain grey. The takeaway line under the table.
  State 01: the service on top, the arrows and the two column heads. Clicks: 1 the first two rows (where the skill wins: the window, the setup), 2 the next two rows (where the server wins: the clients, the sign-in), 3 the takeaway line (sm-say). The rows of the current click are violet where they win; earlier rows stay navy (the picture builds up).
  diagram: service, heads: [two column heads], rows: [{ cap, cells: [two], win: 0 | 1 }] (four; the first two appear at click 1, the last two at click 2), say. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t } = useDg()
// the two columns: left edge of each cell; the row caps sit at x 0
const COL = [150, 530], W = 300
// the centre line of each row, and the bottom of each click group (for the divider and the rules)
const ROW = [146, 190, 246, 290], BOT = [210, 310]
const at = (i: number) => (i < 2 ? 1 : 2)
</script>

<template>
  <div>
    <svg class="dg" viewBox="0 0 868 312">
      <DgSlab :x="349" :y="0" :w="170" :h="32" tone="soft" :label="t.service" :size="15" />
      <DgArrow d="M414 32 C 414 52, 300 44, 300 64" tone="grey" />
      <DgArrow d="M454 32 C 454 52, 680 44, 680 64" tone="grey" />
      <DgSlab v-for="(h, k) in t.heads" :key="k" :x="COL[k]" :y="68" :w="W" :h="40" tone="navy" :label="h" :size="17" bold />

      <DgStep v-for="g in [1, 2]" :key="g" v-slot="{ now: n }" :at="g">
        <path :d="`M510 ${g === 1 ? 118 : BOT[0]} V${BOT[g - 1]}`" class="dg-line g" style="stroke-width:1" />
        <template v-for="(r, i) in t.rows" :key="i">
          <g v-if="at(i) === g">
            <text x="0" :y="ROW[i] + 5" class="dg-cap" :class="{ 'dg-violet': n }">{{ r.cap }}</text>
            <text v-for="(c, k) in r.cells" :key="k" :x="COL[k]" :y="ROW[i] + 6"
              :class="r.win === k ? ['dg-b', { 'dg-violet': n }] : []"
              :style="r.win === k ? { fontSize: '18px' } : { fontSize: '17px', fill: '#8a88a3' }">{{ c }}</text>
          </g>
        </template>
        <path :d="`M0 ${BOT[g - 1]} H868`" style="stroke:#e4e3ec; stroke-width:1" />
      </DgStep>
    </svg>

    <p v-click="3" class="sm-say" style="margin-top: 18px">{{ t.say }}</p>
  </div>
</template>
