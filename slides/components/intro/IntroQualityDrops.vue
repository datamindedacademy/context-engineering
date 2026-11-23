<!-- Introduction, "Quality drops as the window fills". A published test redrawn as one falling line: the same model and the same task, only the input grows. State 01: the axes, their caps and the test (a tag). Clicks: 1 the first point and its score (violet), 2 the line draws to the last point (each point fades in as the line reaches it), its score violet, the first score turns navy.
  diagram: test: [3 lines], y (cap), x (cap), ticks: [8 labels], scores: [8 values, 0 to 100], first, last. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, clicks, now } = useDg()
const X0 = 150, DX = 90, Y0 = 290, K = 2.5
const pts = computed(() => (t.value.scores ?? []).map((v: number, i: number) => ({ x: X0 + i * DX, y: Y0 - v * K })))
const line = computed(() => pts.value.map((p: { x: number, y: number }) => `${p.x},${p.y}`).join(' '))
const last = computed(() => pts.value[pts.value.length - 1] ?? { x: 0, y: 0 })
</script>

<template>
  <svg class="dg" viewBox="0 0 868 360">
    <text :x="X0 - 16" y="18" text-anchor="end" class="dg-cap">{{ t.y }}</text>
    <template v-for="v in [0, 50, 100]" :key="v">
      <path :d="`M${X0 - 6} ${Y0 - v * K} H${X0 + 7 * DX + 20}`" class="dg-line g" :style="v ? { strokeWidth: 1, strokeDasharray: '3 5' } : { strokeWidth: 1.5 }" />
      <text :x="X0 - 16" :y="Y0 - v * K + 5" text-anchor="end" class="dg-note">{{ v }}%</text>
    </template>
    <text v-for="(l, i) in t.ticks" :key="l" :x="X0 + i * DX" :y="Y0 + 24" text-anchor="middle" class="dg-note">{{ l }}</text>
    <text :x="X0 + 3.5 * DX" :y="Y0 + 54" text-anchor="middle" class="dg-cap">{{ t.x }}</text>

    <DgTag :x="X0 + 30" :y="180" :w="300" :h="88" :lines="t.test" bar="navy" />

    <DgStep :at="1">
      <circle :cx="pts[0]?.x" :cy="pts[0]?.y" r="6" :style="{ fill: now(1) ? '#543edc' : '#080635', transition: 'fill 0.4s' }" />
      <text :x="(pts[0]?.x ?? 0) + 6" :y="(pts[0]?.y ?? 0) + 34" class="dg-b" :class="{ 'dg-violet': now(1) }" style="font-size:20px">{{ t.first }}</text>
    </DgStep>
    <DgStep :at="2">
      <polyline :points="line" pathLength="1" class="dg-line v" :style="{ strokeWidth: 3, strokeDasharray: 1, strokeDashoffset: clicks >= 2 ? 0 : 1, transition: 'stroke-dashoffset 1.2s ease-in-out' }" />
      <circle v-for="(p, i) in pts.slice(1, -1)" :key="i" :cx="p.x" :cy="p.y" r="3.5" :style="{ fill: '#543edc', opacity: clicks >= 2 ? 1 : 0, transition: `opacity 0.2s ${(1.2 * (i + 1) / 7).toFixed(2)}s` }" />
      <g :style="{ opacity: clicks >= 2 ? 1 : 0, transition: 'opacity 0.3s 1.1s' }">
        <circle :cx="last.x" :cy="last.y" r="6" style="fill:#543edc" />
        <text :x="last.x - 12" :y="last.y + 34" class="dg-b dg-violet" style="font-size:20px">{{ t.last }}</text>
      </g>
    </DgStep>
  </svg>
</template>
