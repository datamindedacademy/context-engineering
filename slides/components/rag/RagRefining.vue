<!-- RAG, "Refining". Refining works on the results after the search: a filter on a field drops what code can rule out, a reranker orders the rest, the best few are kept. The query of "Embedding" again (the near miss), measured on the exercise index with the archived page in it; the pipeline small in the corner, refining lit. State 01: the query (cap and tag, top left). Clicks: 1 the wide list: its cap and note, the first ranks of the search and a lower one, the passage that answers (a gap of dots before it), in white boxes; the row marked old (the archived page, first) coral; 2 the filter: the old row turns grey and is struck through, with the filter's note beside it (violet at this click, grey after); 3 the reranker: a navy box with its note, and an arrow from the wide list into it; 4 the best few: its cap and note, the three kept passages, each with its rank in the wide list in grey; the one that came from furthest down (the answer) violet, its old rank violet and bold, at this click, navy after; an arrow from the reranker. Each cap is violet at its click.
  diagram: query { cap, text }, wide { cap, note, rows: [{ n, label, old? }] (the last after a gap) }, filter (the note beside the old row), reranker { label, note: [2 lines] }, kept { cap, note, was, rows: [{ was, label }] }. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, now, clicks } = useDg()
const ROW = 30
const wideY = (i: number) => 148 + i * ROW + (i === t.value.wide.rows.length - 1 ? 22 : 0)
const keptY = (i: number) => 160 + i * 40
const out = computed(() => clicks.value >= 2)
// the kept row that came from furthest down the wide list
const jump = computed(() => Math.max(...t.value.kept.rows.map((r: any) => Number(r.was))))
// the passage that came from furthest down is the one that answers: violet at its click
const keptTone = (r: any) => (Number(r.was) === jump.value && now(4) ? 'violet' : 'ink')
const rowTone = (r: any) => (r.old ? (out.value ? 'paper' : 'coral') : 'paper')
</script>

<template>
  <RagPipeline small lit="refining" />
  <svg class="dg" viewBox="0 0 868 330">
    <text x="0" y="14" class="dg-cap">{{ t.query.cap }}</text>
    <DgTag :x="0" :y="24" :w="420" :h="40" :lines="t.query.text" :size="17" bar="navy" />

    <!-- 1 · search wide -->
    <DgStep :at="1" :cap="t.wide.cap" :cx="0" :cy="118">
      <text x="0" y="136" class="dg-note">{{ t.wide.note }}</text>
      <g v-for="(r, i) in t.wide.rows" :key="i">
        <text x="22" :y="wideY(i) + 18" text-anchor="end" class="dg-note">{{ r.n }}</text>
        <DgSlab :x="30" :y="wideY(i)" :w="280" :h="26" anchor="start" :size="14" :label="r.label" :tone="rowTone(r)" :muted="r.old && out" />
        <!-- 2 · the filter strikes the old row -->
        <path v-if="r.old && out" :d="`M38 ${wideY(i) + 13} H302`" class="dg-line g" style="stroke-width:1.5" />
      </g>
      <text x="170" :y="wideY(t.wide.rows.length - 2) + 44" text-anchor="middle" class="dg-b" style="font-size:16px; fill:#b4b2c6">· · ·</text>
    </DgStep>

    <!-- 2 · the filter: its note beside the old row -->
    <DgStep :at="2">
      <text x="322" :y="wideY(0) + 18" class="dg-b" :style="{ fontSize: '14px', fill: now(2) ? '#543edc' : '#8a88a3' }">{{ t.filter }}</text>
    </DgStep>

    <!-- 3 · the reranker -->
    <DgStep :at="3">
      <DgArrow d="M318 224 H368" :tone="now(3) ? 'violet' : 'navy'" />
      <DgSlab :x="376" :y="200" :w="132" :h="48" :rx="8" :label="t.reranker.label" :tone="now(3) ? 'violet' : 'navy'" :size="16" />
      <text v-for="(l, i) in t.reranker.note" :key="i" x="442" :y="272 + i * 19" text-anchor="middle" class="dg-note">{{ l }}</text>
    </DgStep>

    <!-- 4 · keep the best few -->
    <DgStep :at="4" :cap="t.kept.cap" :cx="556" :cy="118">
      <text x="556" y="136" class="dg-note">{{ t.kept.note }}</text>
      <DgArrow d="M512 224 H548" tone="navy" />
      <g v-for="(r, i) in t.kept.rows" :key="i">
        <DgSlab :x="556" :y="keptY(i)" :w="236" :h="32" anchor="start" :size="14" :label="r.label" :tone="keptTone(r)" />
        <text x="868" :y="keptY(i) + 21" text-anchor="end" class="dg-note"
          :style="Number(r.was) === jump && now(4) ? { fill: '#543edc', fontWeight: 700 } : undefined">{{ t.kept.was }} {{ r.was }}</text>
      </g>
    </DgStep>

  </svg>
</template>
