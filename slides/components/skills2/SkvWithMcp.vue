<!-- Skills (draft v2), "A skill says how to use the agent's tools and MCP servers". The agent on the left; on the right what it can call: a tool of its own, and an MCP server with the system behind it. Above the agent, a skill: how to use both (presenter, 1 December 2026: the skill influences the use of tools and of MCP).
  State 01: the agent, the tool, the MCP server and its system, with their cap. Clicks: 1 the skill folder above the agent, its arrow and the know-how beside it (cap and three lines).
  diagram: agent, calls (cap), tool, server, system, skill, know { cap, lines: [3] }. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
</script>

<template>
  <svg class="dg" viewBox="0 0 868 340">
    <IxGlyph kind="agent" :x="90" :y="236" :s="2.3" />
    <text x="90" y="288" text-anchor="middle" class="dg-b" style="font-size:16px">{{ t.agent }}</text>
    <text x="360" y="168" class="dg-cap">{{ t.calls }}</text>
    <DgArrow d="M126 226 C 230 226, 250 204, 352 204" />
    <DgSlab :x="360" :y="180" :w="180" :h="48" :rx="8" tone="navy" :label="t.tool" bold :size="17" />
    <DgArrow d="M126 246 C 230 246, 250 280, 352 280" />
    <DgSlab :x="360" :y="256" :w="180" :h="48" :rx="8" tone="navy" :label="t.server" bold :size="17" />
    <DgArrow d="M546 280 H644" />
    <DgSlab :x="652" :y="256" :w="196" :h="48" :rx="8" tone="soft" :label="t.system" :size="17" />

    <g v-click="1">
      <SkvFolder :x="26" :y="16" :w="128" :h="92" :tone="now(1) ? 'violet' : 'navy'" :label="t.skill" :size="17" />
      <DgArrow d="M90 114 V198" :tone="now(1) ? 'violet' : 'navy'" />
      <text x="190" y="40" class="dg-cap" :class="{ 'dg-violet': now(1) }">{{ t.know.cap }}</text>
      <text v-for="(l, j) in t.know.lines" :key="j" x="190" :y="68 + j * 25" class="dg-b" style="font-size:17px">{{ l }}</text>
    </g>
  </svg>
</template>
