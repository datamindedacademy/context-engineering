<!-- RAG, "Chunking". Why chunk, where to cut, and the context each chunk needs, in three bands; the pipeline small in the corner, chunking lit.
  State 01: band 1, left: a whole page (a page with lines) and its one point, with its note. Clicks: 1 band 1, right: the same page as chunks, one point per chunk (violet at its click, navy after), with its note; 2 band 2, first row: the clothing rule cut every 200 characters (two chunks side by side, a coral cut between them, a coral note); band 1 dims; 3 band 2, second row: the rule cut at the heading, one chunk that holds it whole (violet at its click, navy after), with its note, and, under its note, one line at body contrast that chunking methods differ; 4 band 2 dims, band 3: a chunk alone (its open question in grey italics where the context would be) and the same chunk with its document's context in front (violet).
  diagram: page { cap, note: [2 lines] }, methods (one line under the heading note, optional), chunks { cap, note: [2 lines] }, bySize { cap, chunks: [2 lines], note }, byHeading { cap, chunk, note }, alone { cap, note, lines: [2 lines] }, context { cap, lines: [2 lines] }. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, now, clicks } = useDg()
const bandOneDone = computed(() => clicks.value >= 2)
const bandTwoDone = computed(() => clicks.value >= 4)
// the two boxes of the bottom band share their size; the chunk's lines sit at the same height in both
const BOX = { y: 292, h: 88 }
const LINE = (i: number) => BOX.y + 23 + i * 19
const PAGE_LINES = [0, 1, 2, 3, 4]
</script>

<template>
  <RagPipeline small lit="chunking" />
  <svg class="dg" viewBox="0 0 868 382">
    <!-- band 1 · why chunk: a whole page is one point; one idea per chunk is one point each -->
    <g :class="{ 'dg-dim': bandOneDone }">
      <text x="0" y="14" class="dg-cap">{{ t.page.cap }}</text>
      <rect x="0" y="26" width="56" height="72" rx="5" style="fill:#fff; stroke:#080635; stroke-width:1.5" />
      <rect v-for="k in PAGE_LINES" :key="k" x="9" :y="38 + k * 11" :width="k % 2 ? 30 : 38" height="5" rx="2.5" style="fill:#b4b2c6" />
      <DgArrow d="M62 62 H94" tone="navy" />
      <circle cx="108" cy="62" r="13" style="fill:#b4b2c6; opacity:0.5" />
      <circle cx="108" cy="62" r="7" style="fill:#080635" />
      <text x="128" y="58" class="dg-b" style="font-size:16px; fill:#080635">{{ t.page.note[0] }}</text>
      <text x="128" y="80" class="dg-note">{{ t.page.note[1] }}</text>

      <g v-click="1">
        <text x="304" y="14" class="dg-cap" :class="{ 'dg-violet': now(1) }">{{ t.chunks.cap }}</text>
        <g :class="now(1) ? 'dg-slab-v' : 'dg-slab'">
          <rect v-for="k in 4" :key="k" x="304" :y="28 + (k - 1) * 18" width="56" height="13" rx="3" />
        </g>
        <template v-for="k in 4" :key="`a${k}`">
          <DgArrow :d="`M366 ${34.5 + (k - 1) * 18} H386`" :tone="now(1) ? 'violet' : 'navy'" :width="1.5" />
          <circle cx="394" :cy="34.5 + (k - 1) * 18" r="5" :style="{ fill: now(1) ? '#543edc' : '#080635' }" />
        </template>
        <text x="408" y="58" class="dg-b" :style="{ fontSize: '16px', fill: now(1) ? '#543edc' : '#080635' }">{{ t.chunks.note[0] }}</text>
        <text x="408" y="80" class="dg-note">{{ t.chunks.note[1] }}</text>
      </g>
    </g>

    <!-- band 2 · where to cut -->
    <g v-click="2" :class="{ 'dg-dim': bandTwoDone }">
      <text x="0" y="126" class="dg-cap" :class="{ 'dg-violet': now(2) }">{{ t.bySize.cap }}</text>
      <DgSlab :x="0" :y="136" :w="300" :h="32" tone="paper" anchor="start" :label="t.bySize.chunks[0]" />
      <DgSlab :x="316" :y="136" :w="238" :h="32" tone="paper" anchor="start" :label="t.bySize.chunks[1]" />
      <path d="M308 130 V174" style="stroke:#c2412a; stroke-width:2; stroke-dasharray:5 4" />
      <text x="572" y="158" class="dg-b" style="font-size:16px; fill:#c2412a">{{ t.bySize.note }}</text>
    </g>
    <g v-click="3" :class="{ 'dg-dim': bandTwoDone }">
      <text x="0" y="198" class="dg-cap" :class="{ 'dg-violet': now(3) }">{{ t.byHeading.cap }}</text>
      <DgSlab :x="0" :y="208" :w="554" :h="32" :tone="now(3) ? 'violet' : 'ink'" anchor="start" :label="t.byHeading.chunk" />
      <text x="572" y="230" class="dg-b" :style="{ fontSize: '16px', fill: now(3) ? '#543edc' : '#080635' }">{{ t.byHeading.note }}</text>
      <text v-if="t.methods" x="572" y="254" style="font-size:15px; fill:#080635">{{ t.methods }}</text>
    </g>

    <!-- band 3 · a chunk alone, and with its document's context -->
    <g v-click="4">
      <text x="0" :y="BOX.y - 12" class="dg-cap">{{ t.alone.cap }}</text>
      <DgSlab :x="0" :y="BOX.y" :w="400" :h="BOX.h" :rx="8" tone="paper" />
      <text x="18" :y="LINE(0)" class="dg-note" style="font-style:italic">{{ t.alone.note }}</text>
      <text v-for="(l, i) in t.alone.lines" :key="i" x="18" :y="LINE(i + 2)" style="font-size:15px; fill:#080635">{{ l }}</text>

      <text x="440" :y="BOX.y - 12" class="dg-cap dg-violet">{{ t.context.cap }}</text>
      <DgSlab :x="440" :y="BOX.y" :w="428" :h="BOX.h" :rx="8" tone="violet" />
      <text v-for="(l, i) in t.context.lines" :key="`c${i}`" x="458" :y="LINE(i)" class="dg-b" style="font-size:15px; fill:#543edc">{{ l }}</text>
      <text v-for="(l, i) in t.alone.lines" :key="`a${i}`" x="458" :y="LINE(i + 2)" style="font-size:15px; fill:#080635">{{ l }}</text>
    </g>
  </svg>
</template>
