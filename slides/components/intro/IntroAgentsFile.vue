<!-- Introduction, Extras, "AGENTS.md". A project file of standing instructions for a coding agent, and where it sits in the window on every turn.
  State 01: the file (a card with its name and three section headings) and where it lives. Clicks: 1 the arrow "read at the start" (violet, then grey) and the window drops in: instructions, the file (violet, monospace), tool list; 2 the request and two turns (tool call, tool result) drop in on top (the file is navy); 3 the file turns violet and a violet note beside it: read again at every turn; 4 the rule under the drawing.
  diagram: file { name, where, lines: [3 lines] }, loads, window { cap, base: [instructions, AGENTS.md, tool list, request] }, call, result, every: [2 lines], rule. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
const slabs = computed(() => [
  { label: t.value.window.base[0], tone: 'navy' },
  { label: t.value.window.base[1], tone: 'navy', mono: true, h: 30, hi: [1, 3] },
  { label: t.value.window.base[2], tone: 'navy' },
  { label: t.value.window.base[3], h: 22, at: 2 },
  { label: t.value.call, h: 22, size: 14, at: 2 },
  { label: t.value.result, at: 2 },
  { label: t.value.call, h: 22, size: 14, at: 2 },
  { label: t.value.result, at: 2 },
])
</script>

<template>
  <svg class="dg" viewBox="0 0 868 400">
    <rect x="70" y="84" width="290" height="176" rx="8" class="ix-card" />
    <text x="94" y="120" class="dg-b" style="font-size:20px; font-family: ui-monospace, Menlo, monospace">{{ t.file.name }}</text>
    <path d="M94 136 H336" class="dg-line g" style="stroke-width:1.5" />
    <text v-for="(l, i) in t.file.lines" :key="i" x="94" :y="170 + i * 30" style="font-size:15px; font-family: ui-monospace, Menlo, monospace">{{ l }}</text>
    <text x="215" y="290" text-anchor="middle" class="dg-note">{{ t.file.where }}</text>

    <DgStep :at="1">
      <DgWindow :x="480" :y="40" :w="230" :h="290" :cap="t.window.cap" :slabs="slabs">
        <template #default="{ s }">
          <DgArrow :d="`M372 172 C420 172, 430 ${s[1].y + s[1].h / 2}, 486 ${s[1].y + s[1].h / 2}`" :tone="now(1) ? 'violet' : 'grey'" />
          <text x="420" y="160" text-anchor="middle" class="dg-note">{{ t.loads }}</text>
          <DgStep :at="3">
            <path :d="`M716 ${s[1].y + s[1].h / 2} H732`" class="dg-line" :class="{ v: now(3) }" />
            <text v-for="(l, i) in t.every" :key="i" x="740" :y="s[1].y + s[1].h / 2 - 4 + i * 20" class="dg-b" :class="{ 'dg-violet': now(3) }">{{ l }}</text>
          </DgStep>
        </template>
      </DgWindow>
    </DgStep>

    <DgStep :at="4">
      <text x="434" y="382" text-anchor="middle" style="font-size:19px">{{ t.rule }}</text>
    </DgStep>
  </svg>
</template>
