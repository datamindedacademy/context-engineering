<!-- Introduction, "The right context at the right time". The goal of Part 3: the full window beside one that holds only what the step needs.
  State 01: the full window, grey (a callback of Parts 1 and 2): instructions, tool list, ticket and three turns (tool call and tool result). Clicks: 1 the window we want drops in on the right (base slabs, one tool call and its result in violet, the rest free), 2 the caption: the method's name and the rule.
  diagram: window { cap, base: [instructions, tool list, ticket] }, call, result, full, needs, free, name, rule. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t } = useDg()
const left = computed(() => [
  { label: t.value.window.base[0], tone: 'soft', muted: true },
  { label: t.value.window.base[1], tone: 'soft', muted: true },
  { label: t.value.window.base[2], h: 22, muted: true },
  ...[1, 2, 3].flatMap(() => [{ label: t.value.call, h: 22, size: 14, muted: true }, { label: t.value.result, h: 26, muted: true }]),
])
const right = computed(() => [
  { label: t.value.window.base[0], tone: 'navy' },
  { label: t.value.window.base[1], tone: 'navy' },
  { label: t.value.window.base[2], h: 22 },
  { label: t.value.call, h: 22, size: 14 },
  { label: t.value.result, h: 30, tone: 'violet' },
])
</script>

<template>
  <svg class="dg" viewBox="0 0 868 400">
    <DgWindow :x="130" :y="34" :w="210" :h="270" :cap="t.window.cap" muted :slabs="left" />
    <text x="235" y="332" text-anchor="middle" class="dg-note">{{ t.full }}</text>

    <DgStep :at="1">
      <DgWindow :x="528" :y="34" :w="210" :h="270" :cap="t.window.cap" :slabs="right">
        <template #default="{ s }">
          <path :d="`M754 46 h8 V${s[4].y - 6} h-8`" class="dg-line g" />
          <text x="774" :y="Math.round((46 + s[4].y - 6) / 2) + 5" class="dg-note">{{ t.free }}</text>
        </template>
      </DgWindow>
      <text x="633" y="332" text-anchor="middle" class="dg-b dg-violet">{{ t.needs }}</text>
    </DgStep>

    <DgStep :at="2">
      <text x="130" y="378" class="dg-cap dg-violet">{{ t.name }}</text>
      <text x="340" y="378" style="font-size:19px">{{ t.rule }}</text>
    </DgStep>
  </svg>
</template>
