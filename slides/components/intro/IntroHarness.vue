<!-- Introduction, "The harness adds a context window and tools" (30 November 2026; a recap of the agents course). The harness as one dashed frame around the model; inside it, the two things the harness adds: the context window on the left and the tools on the right.
  State 01: the frame with its cap and the model in the middle. Clicks: 1 the context window (DgWindow) with the instructions and the user message, the arrow the model reads along, and one grey line under the window; 2 the tools: three boxes under their cap, an arrow from the model to them, and one grey line under them; 3 one bold line at the bottom of the frame: a model in a harness is an agent. The part of the current click is violet, then navy.
  diagram: harness (cap), model, window { cap, base: [instructions, user message], note }, reads, tools { cap, items: [3 names], note }, calls, agent (the line of click 3). -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <rect x="10" y="26" width="848" height="344" rx="18" style="fill:none; stroke:#8a88a3; stroke-width:1.5; stroke-dasharray:7 6" />
    <rect x="34" y="16" width="104" height="22" style="fill:#fff" />
    <text x="46" y="32" class="dg-cap">{{ t.harness }}</text>

    <IxGlyph kind="agent" :x="434" :y="184" :s="2.6" />
    <text x="434" y="244" text-anchor="middle" class="dg-b">{{ t.model }}</text>

    <!-- 1 · the context window: what the model reads -->
    <DgStep :at="1">
      <DgWindow :x="70" :y="78" :w="200" :h="214" :cap="t.window.cap" :slabs="[
        { label: t.window.base[0], tone: 'navy' },
        { label: t.window.base[1] },
      ]" />
      <DgArrow d="M278 184 H392" :tone="now(1) ? 'violet' : 'navy'" />
      <text x="335" y="172" text-anchor="middle">{{ t.reads }}</text>
      <text x="170" y="316" text-anchor="middle" class="dg-note">{{ t.window.note }}</text>
    </DgStep>

    <!-- 2 · the tools: what the harness runs -->
    <DgStep :at="2">
      <text x="700" y="70" text-anchor="middle" class="dg-cap" :class="{ 'dg-violet': now(2) }">{{ t.tools.cap }}</text>
      <DgSlab v-for="(n, i) in t.tools.items" :key="i" :x="610" :y="90 + i * 68" :w="180" :h="52" :rx="8" :tone="now(2) ? 'violet' : 'navy'" :label="n" :size="16" />
      <DgArrow d="M476 184 H600" :tone="now(2) ? 'violet' : 'navy'" />
      <text x="538" y="172" text-anchor="middle">{{ t.calls }}</text>
      <text x="700" y="316" text-anchor="middle" class="dg-note">{{ t.tools.note }}</text>
    </DgStep>

    <!-- 3 · a model in a harness is an agent -->
    <DgStep :at="3">
      <text x="434" y="352" text-anchor="middle" class="dg-serif" :style="{ fontSize: '21px', fill: now(3) ? '#543edc' : '#080635' }">{{ t.agent }}</text>
    </DgStep>
  </svg>
</template>
