<!-- Introduction, Extras, "The middle is read worst". A published position test redrawn as one line: right answers against where the answer sits in the window.
  State 01: the axes, their caps and the test (a tag). Clicks: 1 the two end points and their scores (violet), 2 the line through the middle points, the lowest score violet (the ends turn navy; the line and its points turn navy after this click), 3 the dashed line of no documents at all, with its label.
  diagram: test: [2 lines], y (cap), x (cap), ticks: [labels], at: [positions], scores: [values, 40 to 80], labels: [one per point, '' for none], none (value), noneLabel: [2 lines]. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, clicks, now } = useDg()
const X0 = 150, DX = 28, Y0 = 290, V0 = 40, K = 6, TAGX = 250
const X = (p: number) => X0 + (p - 1) * DX
const Y = (v: number) => Y0 - (v - V0) * K
const pts = computed(() => (t.value.scores ?? []).map((v: number, i: number) => ({ x: X(t.value.at[i]), y: Y(v), label: t.value.labels?.[i] ?? '' })))
const line = computed(() => pts.value.map((p: { x: number, y: number }) => `${p.x},${p.y}`).join(' '))
const n = computed(() => pts.value.length)
const low = computed(() => pts.value.reduce((m: number, p: { y: number }, i: number, a: { y: number }[]) => (p.y > a[m].y ? i : m), 0))
</script>

<template>
  <svg class="dg" viewBox="0 0 868 360">
    <text :x="X0 - 16" y="26" text-anchor="end" class="dg-cap">{{ t.y }}</text>
    <template v-for="v in [40, 60, 80]" :key="v">
      <path :d="`M${X0 - 6} ${Y(v)} H${v === 80 ? TAGX - 10 : X(20) + 20}`" class="dg-line g" :style="v > 40 ? { strokeWidth: 1, strokeDasharray: '3 5' } : { strokeWidth: 1.5 }" />
      <text :x="X0 - 16" :y="Y(v) + 5" text-anchor="end" class="dg-note">{{ v }}%</text>
    </template>
    <text v-for="(l, i) in t.ticks" :key="l" :x="X(t.at[i])" :y="Y0 + 24" text-anchor="middle" class="dg-note">{{ l }}</text>
    <text :x="(X0 + X(20)) / 2" :y="Y0 + 48" text-anchor="middle" class="dg-cap">{{ t.x }}</text>

    <DgTag :x="TAGX" :y="40" :w="330" :h="66" :lines="t.test" bar="navy" />

    <DgStep :at="1">
      <template v-for="i in [0, n - 1]" :key="i">
        <circle :cx="pts[i]?.x" :cy="pts[i]?.y" r="6" :style="{ fill: now(1) ? '#543edc' : '#080635', transition: 'fill 0.4s' }" />
        <text :x="(pts[i]?.x ?? 0) + (i ? 14 : -14)" :y="(pts[i]?.y ?? 0) + 7" :text-anchor="i ? 'start' : 'end'" class="dg-b" :class="{ 'dg-violet': now(1) }" style="font-size:20px">{{ pts[i]?.label }}</text>
      </template>
    </DgStep>
    <DgStep :at="2">
      <polyline :points="line" pathLength="1" class="dg-line" :style="{ stroke: now(2) ? '#543edc' : '#080635', strokeWidth: 3, strokeDasharray: 1, strokeDashoffset: clicks >= 2 ? 0 : 1, transition: 'stroke-dashoffset 1s ease-in-out, stroke 0.4s' }" />
      <circle v-for="(p, i) in pts.slice(1, -1)" :key="i" :cx="p.x" :cy="p.y" :r="i + 1 === low ? 6 : 3.5" :style="{ fill: now(2) ? '#543edc' : '#080635', opacity: clicks >= 2 ? 1 : 0, transition: `opacity 0.2s ${(0.25 * (i + 1)).toFixed(2)}s, fill 0.4s` }" />
      <text :x="pts[low]?.x" :y="(pts[low]?.y ?? 0) + 34" text-anchor="middle" class="dg-b" :class="{ 'dg-violet': now(2) }" style="font-size:20px">{{ pts[low]?.label }}</text>
    </DgStep>
    <DgStep :at="3">
      <path :d="`M${X0} ${Y(t.none)} H${X(20) + 20}`" class="dg-line" style="stroke-width:2; stroke-dasharray: 6 6" :style="{ stroke: now(3) ? '#543edc' : '#080635' }" />
      <text v-for="(l, i) in t.noneLabel" :key="i" :x="X(20) + 30" :y="Y(t.none) - 4 + i * 20" class="dg-b" :class="{ 'dg-violet': now(3) }">{{ l }}</text>
    </DgStep>
  </svg>
</template>
