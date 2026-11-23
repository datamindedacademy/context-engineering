<!-- Introduction, "The reply comes last". Callback of "The whole order history" (IntroOrderHistory, same geometry), all grey: the ticket, the agent, the full window with the order history and the order the ticket needs. Clicks: 1 the reply mark at the top of the window (a coral line, as in the Subagents chapter), its note on the left and the reply's words on the right, joined to the mark by a coral connector, 2 three look-alike rows appear (the same box as the needed order) and one turns coral: the order the reply took its facts from, with its label; the order number in the reply's words turns coral.
  diagram: ticket: [2 lines], customer, agent, window { cap, base: [instructions, tool list, ticket], call, history }, right: [2 lines], reply: [2 lines], quote: [2 lines], wrong: [2 lines]. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
const slabs = computed(() => [
  { label: t.value.window.base[0], tone: 'soft', muted: true },
  { label: t.value.window.base[1], tone: 'soft', muted: true },
  { label: t.value.window.base[2], h: 22, muted: true },
  { label: t.value.window.call, h: 22, size: 14, mono: true, muted: true },
  { h: 176 },
])
// the quote's lines split around the wrong order's number (from diagram.wrong[0], "order 1794, ..."), so the number can turn coral at click 2
const wrongNo = computed(() => (String(t.value.wrong?.[0] ?? '').match(/order\s+(\S+?),?(\s|$)/) ?? [])[1] ?? '')
const quoteParts = computed(() => (t.value.quote ?? []).map((l: string) => {
  const k = wrongNo.value ? l.indexOf(wrongNo.value) : -1
  return k < 0 ? [l, '', ''] : [l.slice(0, k), wrongNo.value, l.slice(k + wrongNo.value.length)]
}))
// rows of the order history, as in IntroOrderHistory: 11 rows, the needed order on row 7
const ROWS = 11, HIT = 7, WRONG = 2, ALIKE = [4, 10]
const rowY = (y: number, r: number) => y + 27 + r * 12
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <text v-for="(l, i) in t.ticket" :key="i" x="160" :y="106 + i * 26" text-anchor="middle" class="dg-serif" style="font-size:21px; fill:#8a88a3">{{ l }}</text>
    <text x="160" y="160" text-anchor="middle" class="dg-note">{{ t.customer }}</text>
    <IxGlyph kind="agent" :x="160" :y="226" :s="2.6" tone="grey" />
    <text x="160" y="286" text-anchor="middle" class="dg-note" style="font-size:15px">{{ t.agent }}</text>
    <path d="M200 226 H316" class="dg-line g dash" />

    <DgWindow :slabs="slabs" muted>
      <template #slab="{ i, box }">
        <g v-if="i === 4">
          <text :x="box.x + box.w / 2" :y="box.y + 24" text-anchor="middle" style="fill:#8a88a3">{{ t.window.history }}</text>
          <template v-for="r in ROWS" :key="r">
            <DgSlab v-if="r === HIT" :x="box.x + 10" :y="rowY(box.y, r)" :w="box.w - 20" :h="14" :rx="3" tone="paper" />
            <template v-else-if="r === WRONG || ALIKE.includes(r)">
              <rect v-if="clicks < 2" :x="box.x + 14" :y="box.y + 31 + r * 12" :width="box.w - 28" height="6" rx="3" style="fill:#d9d8e3; stroke:none" />
              <DgSlab v-else :x="box.x + 10" :y="rowY(box.y, r)" :w="box.w - 20" :h="14" :rx="3" :tone="r === WRONG ? 'coral' : 'paper'" />
            </template>
            <rect v-else :x="box.x + 14" :y="box.y + 31 + r * 12" :width="box.w - 28" height="6" rx="3" style="fill:#d9d8e3; stroke:none" />
          </template>
        </g>
      </template>
      <template #default="{ s }">
        <path :d="`M524 ${rowY(s[4].y, HIT) + 7} H568`" class="dg-line g" style="stroke-width:1.5" />
        <text x="580" :y="rowY(s[4].y, HIT) + 12" class="dg-b" style="font-size:17px; fill:#8a88a3">{{ t.right[0] }}</text>
        <text x="580" :y="rowY(s[4].y, HIT) + 34" class="dg-note">{{ t.right[1] }}</text>
        <DgStep :at="1">
          <path d="M342 30 H528" :style="{ stroke: '#fc6b51', strokeWidth: 4, strokeLinecap: 'round', fill: 'none', strokeDasharray: 186, strokeDashoffset: clicks >= 1 ? 0 : 186, transition: 'stroke-dashoffset 0.7s ease-out' }" />
          <text x="312" y="44" text-anchor="end" class="dg-b" style="font-size:17px; fill:#c2412a">{{ t.reply[0] }}</text>
          <text x="312" y="66" text-anchor="end" class="dg-note">{{ t.reply[1] }}</text>
          <path d="M534 30 H568" class="dg-line" style="stroke:#fc6b51; stroke-width:1.5" />
          <text v-for="(q, j) in quoteParts" :key="j" x="580" :y="40 + j * 24" class="dg-serif" style="font-size:18px">{{ q[0] }}<tspan v-if="q[1]" :style="{ fill: clicks >= 2 ? '#c2412a' : undefined, transition: 'fill 0.4s' }">{{ q[1] }}</tspan>{{ q[2] }}</text>
        </DgStep>
        <DgStep :at="2">
          <path :d="`M524 ${rowY(s[4].y, WRONG) + 7} H568`" class="dg-line" style="stroke:#fc6b51; stroke-width:1.5" />
          <text x="580" :y="rowY(s[4].y, WRONG) + 12" class="dg-b" style="font-size:17px; fill:#c2412a">{{ t.wrong[0] }}</text>
          <text x="580" :y="rowY(s[4].y, WRONG) + 34" class="dg-note">{{ t.wrong[1] }}</text>
        </DgStep>
      </template>
    </DgWindow>
  </svg>
</template>
