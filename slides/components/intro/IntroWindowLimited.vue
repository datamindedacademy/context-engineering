<!-- Introduction, "The context window is limited: treat it like gold" (30 November 2026). The window on the left, nearly full after a few steps, with a bracket for its fixed size; on the right, three facts about it, one per click, and a last line with the comparison.
  State 01: the window (the floor slabs, two tool calls with their results, the free space at the top marked) with the bracket and its label, and the first fact. Clicks: 1 and 2 one more fact each; 3 the comparison, a violet tag. The bar of the current fact is violet, then navy.
  diagram: window { cap, base: [instructions, tool list, user message], call, result, free }, size (the bracket's label), facts: [3 bold lines], gold (the line of click 3). -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <DgWindow :x="70" :y="50" :w="210" :h="310" :cap="t.window.cap" :slabs="[
      { label: t.window.base[0], tone: 'navy' },
      { label: t.window.base[1], tone: 'navy' },
      { label: t.window.base[2], h: 22 },
      { label: t.window.call, h: 20, size: 14 },
      { label: t.window.result, h: 52 },
      { label: t.window.call, h: 20, size: 14 },
      { label: t.window.result, h: 52 },
    ]" />
    <text x="175" y="82" text-anchor="middle" class="dg-note">{{ t.window.free }}</text>
    <!-- the fixed size -->
    <path d="M52 54 H42 V356 H52" class="dg-line" style="fill:none; stroke-width:2" />
    <text x="30" y="205" text-anchor="middle" class="dg-cap" transform="rotate(-90 30 205)">{{ t.size }}</text>

    <DgStep v-for="(f, i) in t.facts" :key="i" :at="i" :appear="i > 0">
      <DgTag :x="340" :y="54 + i * 76" :w="528" :h="62" :lines="f" :size="19" :hi="now(i)" :bar="now(i) ? 'violet' : 'navy'" />
    </DgStep>
    <DgStep :at="3">
      <text x="340" y="322" class="dg-serif" style="font-size:24px; fill:#543edc">{{ t.gold }}</text>
    </DgStep>
  </svg>
</template>
