<!-- Skills, "What and when". The silent-earbud ticket on top (serif quote, the customer under it); under it two descriptions side by side, as in Mario's "Design tools around tasks": a vague one on the left (its box as tall as the real one's, so the room sees how little it says), the real one of the broken-item skill on the right, with brackets that mark what it does and when to use it. The words the ticket and the description share turn violet at the last click.
  State 01: the ticket. Clicks: 1 the vague description and its verdict (grey once the next click passes), 2 the real description with the brackets WHAT and WHEN, 3 the shared words (hit) violet in the ticket and the description, and the verdict under the real one.
  diagram: ticket: [lines], customer, hit (the words the ticket and the good description share), vague: { cap, lines, main, note }, good: { cap, what: [lines], when: [lines], marks: [WHAT, WHEN], main, note }. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
const MONO = { fontFamily: 'ui-monospace, Menlo, monospace', fontSize: '14px', whiteSpace: 'pre' }
const LH = 21, CAP = 128, CARD = 140, TOP = CARD + 30, GX = 400, GW = 468, VW = 300, BOT = 344
// a line split around the shared words, so that they can turn violet
const parts = (l: string) => {
  const h = t.value.hit ?? ''
  const i = h ? l.indexOf(h) : -1
  return i < 0 ? [l, '', ''] : [l.slice(0, i), h, l.slice(i + h.length)]
}
const goodLines = computed<string[]>(() => [...(t.value.good?.what ?? []), ...(t.value.good?.when ?? [])])
const nWhat = computed(() => (t.value.good?.what ?? []).length)
const goodH = computed(() => goodLines.value.length * LH + 26)
// the brackets left of the real description: one per part, what then when
const marks = computed(() => {
  const n = nWhat.value, m = goodLines.value.length
  return [[0, n], [n, m]].map(([a, b], k) => ({ y1: TOP + a * LH - 15, y2: TOP + (b - 1) * LH + 6, cap: (t.value.good?.marks ?? [])[k] }))
})
const lit = computed(() => clicks.value >= 3)
</script>

<template>
  <svg class="dg" viewBox="0 0 868 372">
    <text v-for="(l, i) in t.ticket" :key="i" x="434" :y="26 + i * 26" text-anchor="middle" class="dg-serif" style="font-size:21px">
      <tspan>{{ parts(l)[0] }}</tspan><tspan :class="{ 'dg-violet': lit }">{{ parts(l)[1] }}</tspan><tspan>{{ parts(l)[2] }}</tspan>
    </text>
    <text x="434" :y="26 + t.ticket.length * 26 + 2" text-anchor="middle" class="dg-note">{{ t.customer }}</text>

    <DgStep v-slot="{ now }" :at="1" after="done">
      <text x="0" :y="CAP" class="dg-cap" :class="{ 'dg-violet': now }">{{ t.vague.cap }}</text>
      <rect x="0" :y="CARD" :width="VW" :height="goodH" rx="10" class="ix-card" />
      <text v-for="(l, i) in t.vague.lines" :key="i" x="22" :y="TOP + i * LH" :style="MONO">{{ l }}</text>
      <text x="0" :y="BOT" class="dg-b" style="font-size:17px">{{ t.vague.main }}</text>
      <text x="0" :y="BOT + 22" class="dg-note">{{ t.vague.note }}</text>
    </DgStep>

    <DgStep v-slot="{ now }" :at="2">
      <path d="M332 112 V372" class="dg-line g dash" />
      <text :x="GX" :y="CAP" class="dg-cap" :class="{ 'dg-violet': now }">{{ t.good.cap }}</text>
      <rect :x="GX" :y="CARD" :width="GW" :height="goodH" rx="10" class="ix-card" />
      <text v-for="(l, i) in goodLines" :key="i" :x="GX + 22" :y="TOP + i * LH" :style="MONO">
        <tspan>{{ parts(l)[0] }}</tspan><tspan :class="{ 'dg-violet': lit, 'dg-b': lit }">{{ parts(l)[1] }}</tspan><tspan>{{ parts(l)[2] }}</tspan>
      </text>
      <g v-for="(m, k) in marks" :key="k">
        <path :d="`M${GX - 12} ${m.y1} h-8 V${m.y2} h8`" class="dg-line" :class="now ? 'v' : 'g'" />
        <text :x="GX - 30" :y="Math.round((m.y1 + m.y2) / 2)" text-anchor="middle" class="dg-cap" :class="{ 'dg-violet': now }"
          :transform="`rotate(-90 ${GX - 30} ${Math.round((m.y1 + m.y2) / 2)})`">{{ m.cap }}</text>
      </g>
    </DgStep>

    <DgStep :at="3">
      <text :x="GX" :y="BOT" class="dg-b dg-violet" style="font-size:17px">{{ t.good.main }}</text>
      <text :x="GX" :y="BOT + 22" class="dg-note">{{ t.good.note }}</text>
    </DgStep>
  </svg>
</template>
