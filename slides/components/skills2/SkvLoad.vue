<!-- Skills (draft v2), "The agent loads a skill with a tool call". An exchange between the context window (left) and the skill folders outside it (right), in the grammar of the script slide: an arrow out is a tool call, an arrow in is what enters the window. The skill descriptions are a slab of their own, stacked on the instructions, so the room does not take them for the system prompt (presenter, 1 December 2026).
  State 01: the window with the instructions, the skill descriptions (one line per skill) and the tool list; the three folders; an arrow from a bracket beside the folders to the descriptions, with its label (violet at the start, then grey). Clicks: 1 the request drops in and the line of the skill that fits turns violet; 2 the tool call drops in, with a violet arrow to that skill's folder and its label; 3 the tool result drops in: the body of SKILL.md, with a violet arrow back from the folder and its label.
  diagram: skills: [{ name, line }] (three; the first one is loaded), window { cap, instr, descs, tools, request, call, result, body }, outside (cap), labels { descs, call, result }. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, now, clicks } = useDg()
const VIOLET = '#543edc', NAVY = '#080635'
const FX = 640, FY = [62, 152, 242]
const slabs = computed(() => [
  { label: t.value.window.instr, tone: 'navy' },
  { tone: 'soft', h: 86 },
  { label: t.value.window.tools, tone: 'navy' },
  { label: t.value.window.request, at: 1 },
  { label: t.value.window.call, mono: true, size: 13, at: 2 },
  { label: t.value.window.result, sub: t.value.window.body, h: 50, at: 3 },
])
const mid = (b: { y: number, h: number }) => b.y + b.h / 2
const lit = computed(() => clicks.value >= 2)
</script>

<template>
  <svg class="dg" viewBox="0 0 868 340">
    <text :x="FX" y="46" class="dg-cap">{{ t.outside }}</text>
    <SkvFolder v-for="(s, k) in t.skills" :key="k" :x="FX" :y="FY[k]" :w="160" :h="66" :label="`${s.name}/`" :size="14"
      :tone="k === 0 && lit ? (now(2) || now(3) ? 'violet' : 'navy') : 'navy'" />

    <DgWindow :x="40" :y="30" :w="270" :h="304" :cap="t.window.cap" :slabs="slabs">
      <template #slab="{ i, box }">
        <template v-if="i === 1">
          <text :x="box.x + box.w / 2" :y="box.y + 17" text-anchor="middle" class="dg-b" style="font-size:14px; fill:#080635">{{ t.window.descs }}</text>
          <g v-for="(s, k) in t.skills" :key="k">
            <rect :x="box.x + 8" :y="box.y + 24 + k * 20" :width="box.w - 16" height="17" rx="3"
              :style="{ fill: k === 0 && now(1) ? '#ece9fc' : '#fff', stroke: k === 0 && now(1) ? VIOLET : '#b4b2c6', strokeWidth: 1.2 }" />
            <text :x="box.x + 15" :y="box.y + 36.5 + k * 20" :style="{ fontSize: '12.5px', fill: k === 0 && now(1) ? VIOLET : NAVY, fontWeight: 400 }"><tspan style="font-weight:700">{{ s.name }}:</tspan> {{ s.line }}</text>
          </g>
        </template>
      </template>
      <template #default="{ s }">
        <!-- at the start: the descriptions of every skill -->
        <path :d="`M${FX - 12} ${FY[0] + 6} h-8 V${FY[2] + 60} h8`" class="dg-line" :class="now(0) ? 'v' : 'g'" />
        <DgArrow :d="`M${FX - 22} ${FY[2] + 20} C 540 ${FY[2] + 20}, 440 ${mid(s[1])}, 318 ${mid(s[1])}`" :tone="now(0) ? 'violet' : 'grey'" />
        <text x="470" :y="mid(s[1]) + 44" text-anchor="middle" class="dg-b" :style="{ fontSize: '16px', fill: now(0) ? VIOLET : '#8a88a3', transition: 'fill 0.4s' }">{{ t.labels.descs }}</text>
        <!-- the tool call goes out -->
        <g v-click="2">
          <DgArrow :d="`M318 ${mid(s[4])} C 440 ${mid(s[4])}, 520 ${FY[0] + 46}, ${FX - 8} ${FY[0] + 46}`" :tone="now(2) ? 'violet' : 'navy'" />
          <text x="470" :y="mid(s[4]) + 24" text-anchor="middle" class="dg-b" :style="{ fontSize: '16px', fill: now(2) ? VIOLET : NAVY, transition: 'fill 0.4s' }">{{ t.labels.call }}</text>
        </g>
        <!-- the body comes back -->
        <g v-click="3">
          <DgArrow :d="`M${FX - 8} ${FY[0] + 22} C 520 ${FY[0] + 22}, 440 ${mid(s[5])}, 318 ${mid(s[5])}`" tone="violet" />
          <text x="470" :y="mid(s[5]) - 22" text-anchor="middle" class="dg-b dg-violet" style="font-size:16px">{{ t.labels.result }}</text>
        </g>
      </template>
    </DgWindow>
  </svg>
</template>
