<!-- Introduction, "Every order goes in, the reply comes last". The support agent's first ticket in one picture: the orders tool returns the whole order history into the window, and the reply is added last, at the top of the full window, with a fact from an older look-alike order.
  State 01: the ticket's words (the quote alone), the support agent and its window with the floor (instructions, tool list, ticket). Clicks: 1 the tool call and the order history drop in (a tall slab of rows) and its size beside its foot; 2 the reply is added last: a coral line at the top of the window, its note on the left and its words on the right (diagram.hit in coral); the look-alike row it took its fact from turns coral, with its label, and the row of the order the ticket means gets a grey outline and a grey label.
  diagram: ticket: [lines], agent, window { cap, base: [instructions, tool list, ticket], call, history }, size, reply, quote: [2 lines], hit: the words of the quote in coral, wrong (the look-alike's label), right (the needed order's label). -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
const slabs = computed(() => [
  { label: t.value.window.base[0], tone: 'navy' },
  { label: t.value.window.base[1], tone: 'navy' },
  { label: t.value.window.base[2], h: 22 },
  { label: t.value.window.call, h: 22, size: 14, mono: true, at: 1 },
  { h: 176, at: 1 },
])
// the quote's lines split around diagram.hit (the look-alike's date), so those words are coral
const quoteParts = computed(() => (t.value.quote ?? []).map((l: string) => {
  const hit = String(t.value.hit ?? '')
  const k = hit ? l.indexOf(hit) : -1
  return k < 0 ? [l, '', ''] : [l.slice(0, k), hit, l.slice(k + hit.length)]
}))
// rows of the order history: 11 rows, the look-alike on row 2, the order the ticket means on row 7
const ROWS = 11, HIT = 7, WRONG = 2
const rowY = (y: number, r: number) => y + 27 + r * 12
const n = computed(() => (t.value.ticket ?? []).length)
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <text v-for="(l, i) in t.ticket" :key="i" x="160" :y="190 - n * 26 + i * 26" text-anchor="middle" class="dg-serif" style="font-size:21px">{{ l }}</text>
    <IxGlyph kind="agent" :x="160" :y="236" :s="2.6" />
    <text x="160" y="296" text-anchor="middle" class="dg-b">{{ t.agent }}</text>
    <path d="M200 236 H316" class="dg-line g dash" />

    <DgWindow :slabs="slabs">
      <template #slab="{ i, box }">
        <g v-if="i === 4">
          <text :x="box.x + box.w / 2" :y="box.y + 24" text-anchor="middle" :class="{ 'dg-b': clicks === 1 }">{{ t.window.history }}</text>
          <template v-for="r in ROWS" :key="r">
            <DgSlab v-if="clicks >= 2 && (r === WRONG || r === HIT)" :x="box.x + 10" :y="rowY(box.y, r)" :w="box.w - 20" :h="14" :rx="3" :tone="r === WRONG ? 'coral' : 'paper'" />
            <rect v-else :x="box.x + 14" :y="box.y + 31 + r * 12" :width="box.w - 28" height="6" rx="3" style="fill:#d9d8e3; stroke:none" />
          </template>
        </g>
      </template>
      <template #default="{ s }">
        <DgStep :at="1">
          <path :d="`M556 ${s[4].y + s[4].h - 6} H568`" class="dg-line g" style="stroke-width:1.5" />
          <text x="580" :y="s[4].y + s[4].h" :class="clicks === 1 ? 'dg-b' : 'dg-note'" style="font-size:17px">{{ t.size }}</text>
        </DgStep>
        <DgStep :at="2">
          <path d="M342 30 H528" :style="{ stroke: '#fc6b51', strokeWidth: 4, strokeLinecap: 'round', fill: 'none', strokeDasharray: 186, strokeDashoffset: clicks >= 2 ? 0 : 186, transition: 'stroke-dashoffset 0.7s ease-out' }" />
          <text x="312" y="36" text-anchor="end" class="dg-b" style="font-size:17px; fill:#c2412a">{{ t.reply }}</text>
          <path d="M534 30 H568" class="dg-line" style="stroke:#fc6b51; stroke-width:1.5" />
          <text v-for="(q, j) in quoteParts" :key="j" x="580" :y="36 + j * 24" class="dg-serif" style="font-size:18px">{{ q[0] }}<tspan v-if="q[1]" style="fill:#c2412a">{{ q[1] }}</tspan>{{ q[2] }}</text>
          <path :d="`M524 ${rowY(s[4].y, WRONG) + 7} H568`" class="dg-line" style="stroke:#fc6b51; stroke-width:1.5" />
          <text x="580" :y="rowY(s[4].y, WRONG) + 12" class="dg-b" style="font-size:17px; fill:#c2412a">{{ t.wrong }}</text>
          <path :d="`M524 ${rowY(s[4].y, HIT) + 7} H568`" class="dg-line g" style="stroke-width:1.5" />
          <text x="580" :y="rowY(s[4].y, HIT) + 12" class="dg-note" style="font-size:16px">{{ t.right }}</text>
        </DgStep>
      </template>
    </DgWindow>
  </svg>
</template>
