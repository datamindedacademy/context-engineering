<!-- Introduction, "The right context at the right time". The goal of Part 3, in general terms: a window filled with everything available beside one that holds only the information this step needs.
  State 01: the full window, grey: the floor (instructions, tool list, user message) and one tall slab of rows, everything available. Clicks: 1 the window we want drops in on the right: the same floor, one violet slab (what this step needs) and a bracket over the free space; 2 the caption: the method's name and the rule.
  diagram: window { cap, base: [instructions, tool list, user message] }, all, needs, free, name, rule. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t } = useDg()
const left = computed(() => [
  { label: t.value.window.base[0], tone: 'soft', muted: true },
  { label: t.value.window.base[1], tone: 'soft', muted: true },
  { label: t.value.window.base[2], h: 22, muted: true },
  { h: 164, muted: true },
])
const right = computed(() => [
  { label: t.value.window.base[0], tone: 'navy' },
  { label: t.value.window.base[1], tone: 'navy' },
  { label: t.value.window.base[2], h: 22 },
  { label: t.value.needs, h: 40, tone: 'violet' },
])
</script>

<template>
  <svg class="dg" viewBox="0 0 868 400">
    <DgWindow :x="130" :y="34" :w="210" :h="270" :cap="t.window.cap" muted :slabs="left">
      <template #slab="{ i, box }">
        <g v-if="i === 3">
          <text :x="box.x + box.w / 2" :y="box.y + 26" text-anchor="middle" style="fill:#8a88a3; font-size:15px">{{ t.all }}</text>
          <rect v-for="r in 9" :key="r" :x="box.x + 14" :y="box.y + 34 + r * 12" :width="box.w - 28" height="6" rx="3" style="fill:#d9d8e3; stroke:none" />
        </g>
      </template>
    </DgWindow>

    <DgStep :at="1">
      <DgWindow :x="528" :y="34" :w="210" :h="270" :cap="t.window.cap" :slabs="right">
        <template #default="{ s }">
          <path :d="`M754 46 h8 V${s[3].y - 6} h-8`" class="dg-line g" />
          <text x="774" :y="Math.round((46 + s[3].y - 6) / 2) + 5" class="dg-note">{{ t.free }}</text>
        </template>
      </DgWindow>
    </DgStep>

    <DgStep :at="2">
      <text x="130" y="356" class="dg-cap dg-violet">{{ t.name }}</text>
      <text x="340" y="356" style="font-size:19px">{{ t.rule }}</text>
    </DgStep>
  </svg>
</template>
