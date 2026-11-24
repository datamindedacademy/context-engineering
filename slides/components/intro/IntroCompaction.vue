<!-- Introduction, Extras, "Context compaction". A long window before and after it is summarized.
  State 01: the long window: instructions, tool list, ticket and three turns (tool call and tool result), filled almost to the top. Clicks: 1 the turns turn violet, a bracket and the arrow "summarize" lead to a new window that drops in with the summary (violet), 2 the old window turns grey and a bracket marks the free space of the new one, 3 the small four moves diagram (DgFourMoves) bottom right, shrink what is there lit.
  diagram: window { cap, base: [instructions, tool list, ticket] }, call, result, before: [2 lines], summarize, summary, facts, after: [2 lines], free: [2 lines], move: the move's name under the small diagram. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, clicks, now } = useDg()
const done = computed(() => clicks.value >= 2)
const WY = 52, WH = 262
const left = computed(() => [
  { label: t.value.window.base[0], tone: done.value ? 'soft' : 'navy', muted: done.value },
  { label: t.value.window.base[1], tone: done.value ? 'soft' : 'navy', muted: done.value },
  { label: t.value.window.base[2], h: 22, muted: done.value },
  ...[1, 2, 3].flatMap(() => [
    { label: t.value.call, h: 22, size: 14, hi: 1, muted: done.value },
    { label: t.value.result, h: 26, hi: 1, muted: done.value },
  ]),
])
const right = computed(() => [
  { label: t.value.window.base[0], tone: 'navy' },
  { label: t.value.window.base[1], tone: 'navy' },
  { label: t.value.window.base[2], h: 22 },
  { label: t.value.summary, sub: t.value.facts, h: 44, at: 1 },
])
</script>

<template>
  <svg class="dg" viewBox="0 0 868 400">
    <DgWindow :x="120" :y="WY" :w="210" :h="WH" :cap="t.window.cap" :muted="done" :slabs="left">
      <template #default="{ s }">
        <DgStep :at="1" after="dim">
          <path :d="`M340 ${s[8].y} h8 V${s[3].y + s[3].h} h-8`" class="dg-line v" />
          <DgArrow :d="`M360 ${Math.round((s[8].y + s[3].y + s[3].h) / 2)} H486`" tone="violet" />
          <text x="423" :y="Math.round((s[8].y + s[3].y + s[3].h) / 2) - 14" text-anchor="middle" class="dg-b dg-violet">{{ t.summarize }}</text>
        </DgStep>
      </template>
    </DgWindow>
    <text v-for="(l, i) in t.before" :key="'b' + i" x="225" :y="360 + i * 20" text-anchor="middle" :class="done ? 'dg-note' : 'dg-b'">{{ l }}</text>

    <DgStep :at="1">
      <DgWindow :x="500" :y="WY" :w="210" :h="WH" :cap="t.window.cap" :slabs="right">
        <template #default="{ s }">
          <DgStep :at="2">
            <path :d="`M726 ${WY + 12} h8 V${s[3].y - 6} h-8`" class="dg-line" :class="now(2) ? 'v' : ''" />
            <text v-for="(l, i) in t.free" :key="i" x="746" :y="Math.round((WY + 12 + s[3].y - 6) / 2) - 4 + i * 20" class="dg-b" :class="{ 'dg-violet': now(2) }">{{ l }}</text>
          </DgStep>
        </template>
      </DgWindow>
      <text v-for="(l, i) in t.after" :key="'a' + i" x="605" :y="360 + i * 20" text-anchor="middle" class="dg-b">{{ l }}</text>
    </DgStep>
    <DgStep :at="3">
      <DgFourMoves small :x="738" :y="232" :s="0.28" lit="shrink" :names="['', '', t.move, '']" />
    </DgStep>
  </svg>
</template>
