<!-- Introduction, Extras, "More tools, worse choices". A published result redrawn as two bars: how often the model picks the right tool, with every tool description in the window and with only the few a search finds.
  State 01: the axis, its cap and the test (a tag). Clicks: 1 the first bar and its value (violet, then navy), 2 the second bar and its value (violet).
  diagram: test: [2 lines], y (cap), bars: [{ value (0 to 100), label, lines: [2 lines] }] (two). -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, clicks, now } = useDg()
const X0 = 150, Y0 = 280, K = 2.2, BW = 130
const BX = [330, 560]
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <text :x="X0 - 16" y="40" text-anchor="end" class="dg-cap">{{ t.y }}</text>
    <template v-for="v in [0, 100]" :key="v">
      <path :d="`M${X0 - 6} ${Y0 - v * K} H760`" class="dg-line g" :style="v ? { strokeWidth: 1, strokeDasharray: '3 5' } : { strokeWidth: 1.5 }" />
      <text :x="X0 - 16" :y="Y0 - v * K + 5" text-anchor="end" class="dg-note">{{ v }}%</text>
    </template>

    <DgTag :x="X0 + 20" :y="74" :w="290" :h="66" :lines="t.test" bar="navy" />

    <template v-for="(b, i) in t.bars" :key="i">
      <DgStep :at="i + 1">
        <rect :x="BX[i]" :y="Y0 - b.value * K" :width="BW" :height="b.value * K" rx="4"
          :style="{ fill: now(i + 1) ? '#ece9fc' : '#e8e8f0', stroke: now(i + 1) ? '#543edc' : '#080635', strokeWidth: 1.5,
            transformOrigin: `0 ${Y0}px`, transform: clicks >= i + 1 ? 'scaleY(1)' : 'scaleY(0)', transition: 'transform 0.6s ease-out, fill 0.4s, stroke 0.4s' }" />
        <text :x="BX[i] + BW / 2" :y="Y0 - b.value * K - 14" text-anchor="middle" class="dg-b" :class="{ 'dg-violet': now(i + 1) }" style="font-size:24px">{{ b.label }}</text>
        <text v-for="(l, j) in b.lines" :key="j" :x="BX[i] + BW / 2" :y="Y0 + 28 + j * 20" text-anchor="middle" :class="j ? 'dg-note' : 'dg-b'">{{ l }}</text>
      </DgStep>
    </template>
  </svg>
</template>
