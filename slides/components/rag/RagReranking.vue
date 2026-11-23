<!-- RAG, "Reranking". The query of "The easy part" again: search wide, rerank, keep the best few; the pipeline small in the corner, reranking lit. State 01: the query (cap and tag, top left). Clicks: 1 the wide list: its cap and note, the first ranks of the search (the archived page first) and a lower one (a gap of dots before it), all in white boxes; 2 the reranker: a navy box with its note, and an arrow from the wide list into it; 3 the best few: its cap and note, the three kept passages (the first violet), each with its rank in the wide list in grey (the lowest one, the big jump, violet and bold at this click), and an arrow from the reranker; 4 the near miss is still there: the kept row marked stale turns coral, with the coral note under the list; the first kept row turns to a navy outline. Each cap is violet at its click.
  diagram: query { cap, text }, wide { cap, note, rows: [{ n, label }] (the last after a gap) }, reranker { label, note: [2 lines] }, kept { cap, note, was, stale, rows: [{ was, label, stale (optional, true on the archived page) }] }. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, now, clicks } = useDg()
const ROW = 32
const wideY = (i: number) => 152 + i * ROW + (i === t.value.wide.rows.length - 1 ? 22 : 0)
const keptY = (i: number) => 152 + i * 40
// the kept row that came from furthest down the wide list
const jump = computed(() => Math.max(...t.value.kept.rows.map((r: any) => Number(r.was))))
const staleOn = computed(() => clicks.value >= 4)
const keptTone = (r: any, i: number) => (r.stale && staleOn.value ? 'coral' : i === 0 && now(3) ? 'violet' : 'ink')
</script>

<template>
  <RagPipeline small lit="reranking" />
  <svg class="dg" viewBox="0 0 868 300">
    <text x="0" y="14" class="dg-cap">{{ t.query.cap }}</text>
    <DgTag :x="0" :y="24" :w="380" :h="40" :lines="t.query.text" :size="17" bar="navy" />

    <!-- 1 · search wide -->
    <DgStep :at="1" :cap="t.wide.cap" :cx="0" :cy="122">
      <text x="0" y="140" class="dg-note">{{ t.wide.note }}</text>
      <g v-for="(r, i) in t.wide.rows" :key="i">
        <text x="22" :y="wideY(i) + 18" text-anchor="end" class="dg-note">{{ r.n }}</text>
        <DgSlab :x="30" :y="wideY(i)" :w="280" :h="26" anchor="start" :size="14" :label="r.label" tone="paper" />
      </g>
      <text x="170" :y="wideY(t.wide.rows.length - 2) + 44" text-anchor="middle" class="dg-b" style="font-size:16px; fill:#b4b2c6">· · ·</text>
    </DgStep>

    <!-- 2 · the reranker -->
    <DgStep :at="2">
      <DgArrow d="M318 214 H368" :tone="now(2) ? 'violet' : 'navy'" />
      <DgSlab :x="376" :y="190" :w="132" :h="48" :rx="8" :label="t.reranker.label" :tone="now(2) ? 'violet' : 'navy'" :size="16" />
      <text v-for="(l, i) in t.reranker.note" :key="i" x="442" :y="262 + i * 19" text-anchor="middle" class="dg-note">{{ l }}</text>
    </DgStep>

    <!-- 3 · keep the best few -->
    <DgStep :at="3" :cap="t.kept.cap" :cx="556" :cy="122">
      <text x="556" y="140" class="dg-note">{{ t.kept.note }}</text>
      <DgArrow d="M512 214 H548" tone="navy" />
      <g v-for="(r, i) in t.kept.rows" :key="i">
        <DgSlab :x="556" :y="keptY(i)" :w="236" :h="32" anchor="start" :size="14" :label="r.label" :tone="keptTone(r, i)" />
        <text x="868" :y="keptY(i) + 21" text-anchor="end" class="dg-note"
          :style="Number(r.was) === jump && now(3) ? { fill: '#543edc', fontWeight: 700 } : undefined">{{ t.kept.was }} {{ r.was }}</text>
      </g>
    </DgStep>

    <!-- 4 · the near miss is still among the few -->
    <g v-click="4">
      <text x="556" :y="keptY(t.kept.rows.length - 1) + 58" class="dg-b" style="font-size:16px; fill:#c2412a">{{ t.kept.stale }}</text>
    </g>
  </svg>
</template>
