<!-- RAG, Extras, "Compress a passage". One passage as the search returns it (the current returns policy, a white card, one block per rule) on the left; the window on the right.
  State 01: the ticket (cap and one serif line, top left), the passage under it (cap with its source, the card, its rules in navy, each rule one block of one or two lines) and the window (instructions, tool list, ticket, the tool call). Clicks: 1 the rules that answer the ticket get a pale violet mark and turn violet and bold; the other rules turn grey; 2 an arrow from the card into the window and the cut passage drops in (violet at its click, then soft), with its rule count note under the arrow; the marked rules turn navy.
  diagram: ticket { cap, text }, passage { cap, lines: [{ text (one string or a list of lines), keep (true for the rules that answer) }] }, window { cap, base: [instructions, tool list, ticket], call, query, cut: [lines] }, note. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, clicks, now } = useDg()
const LH = 20
const GAP = 8
const slabs = computed(() => [
  { label: t.value.window.base[0], tone: 'navy' },
  { label: t.value.window.base[1], tone: 'navy' },
  { label: t.value.window.base[2] },
  { label: t.value.window.call, sub: t.value.window.query, h: 38 },
  { label: t.value.window.cut, h: 62, size: 14, at: 2 },
])
// each rule is one block: its lines, its top y and its height
const blocks = computed(() => {
  let y = 100
  return t.value.passage.lines.map((l: any) => {
    const lines = [].concat(l.text)
    const b = { lines, keep: !!l.keep, y, h: lines.length * LH + 8 }
    y += b.h + GAP
    return b
  })
})
const cardH = computed(() => {
  const b = blocks.value
  return b.length ? b[b.length - 1].y + b[b.length - 1].h + 10 - 88 : 24
})
const fill = (keep: boolean) => (clicks.value < 1 ? '#080635' : keep ? (now(1) ? '#543edc' : '#080635') : '#b4b2c6')
</script>

<template>
  <svg class="dg" viewBox="0 0 868 296">
    <text x="0" y="14" class="dg-cap">{{ t.ticket.cap }}</text>
    <text x="0" y="40" class="dg-serif" style="font-size:18px; fill:#080635">{{ t.ticket.text }}</text>
    <text x="0" y="78" class="dg-cap">{{ t.passage.cap }}</text>
    <rect x="0" y="88" width="500" :height="cardH" rx="8" style="fill:#fff; stroke:#b4b2c6; stroke-width:1.5" />
    <g v-for="(b, i) in blocks" :key="i">
      <rect v-if="b.keep" v-click="1" x="10" :y="b.y" width="480" :height="b.h" rx="3" style="fill:#e9e5fb" />
      <text v-for="(l, j) in b.lines" :key="j" x="22" :y="b.y + 19 + j * LH" :style="{ fontSize: '16px', fill: fill(b.keep), fontWeight: b.keep && clicks >= 1 ? 700 : 400, transition: 'fill 0.4s' }">{{ l }}</text>
    </g>

    <DgWindow :x="640" :y="26" :w="228" :h="262" :cap="t.window.cap" :slabs="slabs" />

    <DgStep :at="2">
      <DgArrow d="M508 117 H648" :tone="now(2) ? 'violet' : 'navy'" />
      <text x="576" y="142" text-anchor="middle" class="dg-note">{{ t.note }}</text>
    </DgStep>
  </svg>
</template>
