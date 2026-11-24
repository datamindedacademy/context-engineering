<!-- Introduction, Extras, "Attention is shared". The same attention spread over a short and a long window; the piece the step needs gets less.
  State 01: the short window (instructions, tool list, ticket, the order in violet) and under it the attention bar, split into one segment per piece, the order's segment violet. Clicks: 1 the long window (the same pieces and six tool results around the order) and its bar, the same width, split into more segments; 2 the rule under the drawing.
  diagram: window { cap, base: [instructions, tool list, ticket] }, order, result, attention (cap), short, long, rule. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t } = useDg()
const base = computed(() => [
  { label: t.value.window.base[0], tone: 'navy' },
  { label: t.value.window.base[1], tone: 'navy' },
  { label: t.value.window.base[2], h: 22 },
])
const short = computed(() => [...base.value, { label: t.value.order, h: 26, tone: 'violet' }])
const HIT = 5
const long = computed(() => [...base.value, ...Array.from({ length: 7 }, (_, i) =>
  i === HIT - 3 ? { label: t.value.order, h: 22, size: 14, tone: 'violet' } : { label: t.value.result, h: 22, size: 14 })])
const W = 200, BY = 312, BH = 18
const segs = (x: number, n: number, hit: number, g: number) => {
  const w = (W - (n - 1) * g) / n
  return Array.from({ length: n }, (_, i) => ({ x: x + i * (w + g), w, hit: i === hit }))
}
</script>

<template>
  <svg class="dg" viewBox="0 0 868 400">
    <text x="134" :y="BY + 14" text-anchor="end" class="dg-cap">{{ t.attention }}</text>

    <DgWindow :x="150" :y="26" :w="W" :h="274" :cap="t.window.cap" :slabs="short" />
    <rect v-for="(s, i) in segs(150, 4, 3, 4)" :key="'s' + i" :x="s.x" :y="BY" :width="s.w" :height="BH" rx="3"
      :style="s.hit ? { fill: '#ece9fc', stroke: '#543edc', strokeWidth: 1.5 } : { fill: '#e8e8f0', stroke: '#080635', strokeWidth: 1.5 }" />
    <text :x="150 + W / 2" y="358" text-anchor="middle" class="dg-note">{{ t.short }}</text>

    <DgStep :at="1">
      <DgWindow :x="520" :y="26" :w="W" :h="274" :cap="t.window.cap" :slabs="long" />
      <rect v-for="(s, i) in segs(520, 10, HIT, 3)" :key="'l' + i" :x="s.x" :y="BY" :width="s.w" :height="BH" rx="3"
        :style="s.hit ? { fill: '#ece9fc', stroke: '#543edc', strokeWidth: 1.5 } : { fill: '#e8e8f0', stroke: '#080635', strokeWidth: 1.5 }" />
      <text :x="520 + W / 2" y="358" text-anchor="middle" class="dg-note">{{ t.long }}</text>
    </DgStep>

    <DgStep :at="2">
      <text x="434" y="392" text-anchor="middle" style="font-size:19px">{{ t.rule }}</text>
    </DgStep>
  </svg>
</template>
