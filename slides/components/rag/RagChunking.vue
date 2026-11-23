<!-- RAG, "Chunking". The two halves of the chunking rule on the returns pages, with the pipeline small in the corner, chunking lit. State 01: the current returns page cut every 200 characters: two chunks, the clothing rule cut in half (a coral cut and its note). Clicks: 1 the same rule cut at the heading: one chunk that holds it whole (violet at its click, navy after), with its note; 2 the first part dims, and a chunk of the archived returns page alone, with its cap; the question it leaves open sits in grey where the context would be; 3 the same chunk with its document's context in front (violet). The context lines are violet and bold, the chunk's lines the same as in the chunk alone.
  diagram: bySize { cap, chunks: [2 lines], note }, byHeading { cap, chunk, note }, alone { cap, note, lines: [2 lines] }, context { cap, lines: [2 lines] }. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, now, clicks } = useDg()
const partOneDone = computed(() => clicks.value >= 2)
// the two boxes of the bottom row share their size; the chunk's lines sit at the same height in both
const BOX = { y: 222, h: 92 }
const LINE = (i: number) => BOX.y + 24 + i * 19
</script>

<template>
  <RagPipeline small lit="chunking" />
  <svg class="dg" viewBox="0 0 868 318">
    <!-- 1 · cut every 200 characters: the rule cut in half -->
    <g :class="{ 'dg-dim': partOneDone }">
      <text x="0" y="14" class="dg-cap">{{ t.bySize.cap }}</text>
      <DgSlab v-for="(c, i) in t.bySize.chunks" :key="i" :x="0" :y="26 + i * 42" :w="340" :h="32" tone="paper" anchor="start" :label="c" />
      <path d="M0 63 H346" style="stroke:#c2412a; stroke-width:2; stroke-dasharray:6 4" />
      <text x="360" y="68" class="dg-b" style="font-size:16px; fill:#c2412a">{{ t.bySize.note }}</text>
    </g>

    <!-- 2 · cut at the heading: the rule whole -->
    <g v-click="1" :class="{ 'dg-dim': partOneDone }">
      <text x="0" y="134" class="dg-cap" :class="{ 'dg-violet': now(1) }">{{ t.byHeading.cap }}</text>
      <DgSlab :x="0" :y="146" :w="480" :h="32" :tone="now(1) ? 'violet' : 'ink'" anchor="start" :label="t.byHeading.chunk" />
      <text x="496" y="168" class="dg-b" :style="{ fontSize: '16px', fill: now(1) ? '#543edc' : '#080635' }">{{ t.byHeading.note }}</text>
    </g>

    <!-- 3 · a chunk alone -->
    <g v-click="2">
      <text x="0" y="210" class="dg-cap" :class="{ 'dg-violet': now(2) }">{{ t.alone.cap }}</text>
      <DgSlab :x="0" :y="BOX.y" :w="400" :h="BOX.h" :rx="8" tone="paper" />
      <text x="18" :y="LINE(0)" class="dg-note" style="font-style:italic">{{ t.alone.note }}</text>
      <text v-for="(l, i) in t.alone.lines" :key="i" x="18" :y="LINE(i + 2)" style="font-size:15px; fill:#080635">{{ l }}</text>
    </g>

    <!-- 4 · the same chunk with its document's context -->
    <g v-click="3">
      <text x="440" y="210" class="dg-cap dg-violet">{{ t.context.cap }}</text>
      <DgSlab :x="440" :y="BOX.y" :w="428" :h="BOX.h" :rx="8" tone="violet" />
      <text v-for="(l, i) in t.context.lines" :key="`c${i}`" x="458" :y="LINE(i)" class="dg-b" style="font-size:15px; fill:#543edc">{{ l }}</text>
      <text v-for="(l, i) in t.alone.lines" :key="`a${i}`" x="458" :y="LINE(i + 2)" style="font-size:15px; fill:#080635">{{ l }}</text>
    </g>
  </svg>
</template>
