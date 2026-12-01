<!-- Skills (draft v2), "Anthropic introduced skills, and now many agents read the same folder". One skill folder in the middle: who introduced it on the left, the agents that read it on the right. No timeline, no source line (presenter, 1 December 2026).
  State 01: the origin tag, its arrow and the folder. Clicks: 1 the open standard: its cap, the agents (one slab each) with an arrow each from the folder.
  diagram: from (cap), origin: [2 lines], folder, open (cap), agents: [names; the last one is drawn muted]. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
const AY = (k: number) => 62 + k * 52
</script>

<template>
  <svg class="dg" viewBox="0 0 868 340">
    <text x="20" y="128" class="dg-cap">{{ t.from }}</text>
    <DgTag :x="20" :y="140" :w="200" :h="64" :lines="t.origin" :size="17" bar="navy" />
    <DgArrow d="M226 172 H322" />
    <SkvFolder :x="330" :y="116" :w="160" :h="112" :tone="now(0) ? 'violet' : 'navy'" :label="t.folder" :size="18" />
    <g v-click="1">
      <text x="610" y="42" class="dg-cap dg-violet">{{ t.open }}</text>
      <g v-for="(a, k) in t.agents" :key="k">
        <DgArrow :d="`M494 172 C 550 172, 550 ${AY(k) + 19}, 604 ${AY(k) + 19}`" :tone="k === t.agents.length - 1 ? 'grey' : 'violet'" />
        <DgSlab :x="610" :y="AY(k)" :w="230" :h="38" :tone="k === t.agents.length - 1 ? 'paper' : 'ink'" :label="a" :bold="k !== t.agents.length - 1" :muted="k === t.agents.length - 1" :size="16" />
      </g>
    </g>
  </svg>
</template>
