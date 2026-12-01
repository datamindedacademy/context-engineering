<!-- Skills (draft v2), "Agent Skills: package the task once, load it when needed". Left: the agent's own steps, another way each run (three grey blocks with different lines), become one folder: the procedure, written once. Right: the context window.
  State 01: the typed blocks, their arrows and the folder (violet). Clicks: 1 the window gets the procedure: an arrow from the folder and the slab that drops in, with its label. The note under the folder says that it is kept outside the context window (presenter, 1 December 2026: say this early; no tags under the drawing).
  diagram: before (cap), once (cap), folder, loaded: [2 lines], window { cap, base: [instructions, tool list, request], proc }, outside (the note under the folder). -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
const GREY = '#b4b2c6'
const slabs = computed(() => {
  const [instr, tools, req] = t.value.window.base
  return [{ label: instr, tone: 'navy' }, { label: tools, tone: 'navy' }, { label: req }, { label: t.value.window.proc, h: 80, at: 1 }]
})
</script>

<template>
  <svg class="dg" viewBox="0 0 868 340">
    <text x="10" y="36" class="dg-cap">{{ t.before }}</text>
    <g v-for="(y, k) in [52, 132, 212]" :key="k">
      <rect x="10" :y="y" width="124" height="64" rx="6" style="fill:#f3f3f7" />
      <rect v-for="(w, j) in [[92, 70, 98, 60], [60, 96, 52, 84], [98, 48, 76, 90]][k]" :key="j" x="22" :y="y + 12 + j * 12" :width="w" height="5" rx="2.5" :style="{ fill: GREY }" />
    </g>
    <DgArrow d="M138 84 C 180 84, 180 162, 214 166" tone="grey" />
    <DgArrow d="M138 164 C 170 164, 180 172, 214 172" tone="grey" />
    <DgArrow d="M138 244 C 180 244, 180 182, 214 178" tone="grey" />
    <text x="285" y="112" text-anchor="middle" class="dg-cap" :class="{ 'dg-violet': now(0) }">{{ t.once }}</text>
    <SkvFolder :x="220" :y="124" :w="130" :h="96" :tone="now(0) ? 'violet' : 'navy'" :label="t.folder" :size="17" />

    <DgWindow :x="610" :y="40" :w="210" :h="280" :cap="t.window.cap" :slabs="slabs" />
    <g v-click="1">
      <DgArrow d="M354 172 C 450 172, 510 182, 604 182" :tone="now(1) ? 'violet' : 'navy'" />
      <text v-for="(l, j) in t.loaded" :key="j" x="480" :y="134 + j * 21" text-anchor="middle" class="dg-b" :style="{ fontSize: '16px', fill: now(1) ? '#543edc' : '#080635', transition: 'fill 0.4s' }">{{ l }}</text>
    </g>
    <text x="285" y="244" text-anchor="middle" class="dg-note">{{ t.outside }}</text>
  </svg>
</template>
