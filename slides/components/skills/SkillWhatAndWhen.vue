<!-- Skills, "What and when". Two tickets on top (serif quotes, centred): one the skill must catch (the silent earbud) and one it must not (the sweater that is too small). Under them two descriptions side by side, as in Mario's "Design tools around tasks": on the left the exercise's first description (keywords only; its box as tall as the right one's, so the room sees how little it says), on the right one that says what the skill does, when to use it and when not, with a bracket per part and its label, horizontal, left of it. Under each description one verdict row per ticket: a drawn cross (wrong) or tick (right) and what the skill did.
  State 01: the two tickets. Clicks: 1 the left description and its verdicts (crosses; grey once the next click passes), 2 the right description with its brackets, 3 the shared words (hits) violet in the tickets and the right description, and the verdicts under it (ticks, violet).
  diagram: tickets: [line, line] (the one to catch, the one to leave), hits: [words the tickets and the right description share], left: { cap, lines, verdicts: [two] }, right: { cap, parts: [{ mark, lines }] (what, when, not for), verdicts: [two] }. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
const MONO = { fontFamily: 'ui-monospace, Menlo, monospace', fontSize: '14px', whiteSpace: 'pre' }
const LH = 20, CAP = 100, CARD = 112, TOP = CARD + 28, GX = 420, GW = 448, VW = 300
const lit = computed(() => clicks.value >= 3)
// a line split around the first hit it holds, so that the hit can turn violet
const parts = (l: string) => {
  for (const h of t.value.hits ?? []) {
    const i = l.indexOf(h)
    if (i >= 0) return [l.slice(0, i), h, l.slice(i + h.length)]
  }
  return [l, '', '']
}
const rightLines = computed<string[]>(() => (t.value.right?.parts ?? []).flatMap((p: any) => p.lines))
const cardH = computed(() => rightLines.value.length * LH + 22)
// the brackets left of the right description: one per part
const marks = computed(() => {
  let a = 0
  return (t.value.right?.parts ?? []).map((p: any) => {
    const b = a + p.lines.length
    const m = { y1: TOP + a * LH - 14, y2: TOP + (b - 1) * LH + 5, cap: p.mark }
    a = b
    return m
  })
})
// the verdict rows under the cards
const VY = computed(() => CARD + cardH.value + 28)
const tick = (x: number, y: number) => `M${x} ${y - 4} l5 5 l9 -11`
const cross = (x: number, y: number) => `M${x} ${y - 10} l11 11 M${x + 11} ${y - 10} l-11 11`
</script>

<template>
  <svg class="dg" viewBox="0 0 868 354">
    <text v-for="(l, i) in t.tickets" :key="i" x="434" :y="22 + i * 30" text-anchor="middle" class="dg-serif" style="font-size:19px">
      <tspan>{{ parts(l)[0] }}</tspan><tspan :class="{ 'dg-violet': lit }">{{ parts(l)[1] }}</tspan><tspan>{{ parts(l)[2] }}</tspan>
    </text>

    <DgStep v-slot="{ now }" :at="1" after="done">
      <text x="0" :y="CAP" class="dg-cap" :class="{ 'dg-violet': now }">{{ t.left.cap }}</text>
      <rect x="0" :y="CARD" :width="VW" :height="cardH" rx="10" class="ix-card" />
      <text v-for="(l, i) in t.left.lines" :key="i" x="22" :y="TOP + i * LH" :style="MONO">{{ l }}</text>
      <g v-for="(v, k) in t.left.verdicts" :key="k">
        <path :d="cross(4, VY + k * 26)" class="dg-line" style="stroke: #c2412a; stroke-width: 2.5" />
        <text x="28" :y="VY + k * 26" style="font-size:16px">{{ v }}</text>
      </g>
    </DgStep>

    <DgStep v-slot="{ now }" :at="2">
      <path :d="`M335 ${CAP - 16} V354`" class="dg-line g dash" />
      <text :x="GX" :y="CAP" class="dg-cap" :class="{ 'dg-violet': now }">{{ t.right.cap }}</text>
      <rect :x="GX" :y="CARD" :width="GW" :height="cardH" rx="10" class="ix-card" />
      <text v-for="(l, i) in rightLines" :key="i" :x="GX + 22" :y="TOP + i * LH" :style="MONO">
        <tspan>{{ parts(l)[0] }}</tspan><tspan :class="{ 'dg-violet': lit, 'dg-b': lit }">{{ parts(l)[1] }}</tspan><tspan>{{ parts(l)[2] }}</tspan>
      </text>
      <g v-for="(m, k) in marks" :key="k">
        <path :d="`M${GX - 10} ${m.y1} h-7 V${m.y2} h7`" class="dg-line" :class="now ? 'v' : 'g'" />
        <text :x="GX - 22" :y="Math.round((m.y1 + m.y2) / 2) + 4" text-anchor="end" class="dg-cap" :class="{ 'dg-violet': now }" style="font-size:12px">{{ m.cap }}</text>
      </g>
    </DgStep>

    <DgStep :at="3">
      <g v-for="(v, k) in t.right.verdicts" :key="k">
        <path :d="tick(GX + 2, VY + k * 26)" class="dg-line v" style="stroke-width: 2.5" />
        <text :x="GX + 26" :y="VY + k * 26" class="dg-b dg-violet" style="font-size:16px">{{ v }}</text>
      </g>
    </DgStep>
  </svg>
</template>
