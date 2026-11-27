<!-- RAG, "Back to the ticket". The sweater ticket (RagTicket, grey) and the window with the search tools of the exercise's solution (EX 5 and advanced A): two tool calls, each with its query, and their results, then the reply. The window is wider than on "One search" (x 322, w 232) and taller (y 20, h 300) so that each query reads at 14px; the queries and results are the ones the solution's tools return (measured on the exercise index). State 01: the ticket column and the window with the instructions, the tool list and the ticket (grey). Clicks: 1 the first tool call (the query as its label, the tool's name under it) and its result drop in (violet), with the click's note lines on the right; 2 the second tool call and its result drop in, with their note lines (the first note goes away); 3 the reply drops in (violet) and an arrow leads to its words (serif, in a tag) on the right; the notes go away; the agent glyph turns navy (it wrote the reply); 4 what no document holds: a cap and two dashed violet boxes under the reply (the facts of the order, the action).
  diagram: ticket: [3 lines], customer, agent, window { cap, base: [instructions, tool list, ticket], calls: [{ q, tool }] (two), results: [{ label, sub }] (two), reply }, notes: [[lines], [lines]] (one list per tool call), reply { cap, lines }, missing { cap, items: [2 lines] }. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, clicks, now } = useDg()
const W = computed(() => t.value.window)
const slabs = computed(() => [
  { label: W.value.base[0], h: 22, tone: 'soft', muted: true },
  { label: W.value.base[1], h: 22, tone: 'soft', muted: true },
  { label: W.value.base[2], h: 22, muted: true },
  ...[0, 1].flatMap((k) => [
    { label: W.value.calls[k].q, sub: W.value.calls[k].tool, h: 36, size: 14, at: k + 1, muted: clicks.value > k + 1 },
    { label: W.value.results[k].label, sub: W.value.results[k].sub, h: 36, size: 14, at: k + 1, tone: clicks.value >= 3 ? 'navy' : 'soft' },
  ]),
  { label: W.value.reply, h: 26, at: 3 },
])
// the note lines of click k sit beside its two slabs
const noteY = (k: number, s: any[]) => s[4 + k * 2].y + 4
</script>

<template>
  <svg class="dg" viewBox="0 0 868 330">
    <RagTicket muted />
    <DgWindow :x="322" :y="20" :w="232" :h="300" :cap="t.window.cap" muted :slabs="slabs">
      <template #default="{ s }">
        <template v-for="k in [0, 1]" :key="k">
          <g v-if="clicks === k + 1">
            <path :d="`M562 ${s[4 + k * 2].y + 2} h8 V${s[3 + k * 2].y + s[3 + k * 2].h - 2} h-8`" class="dg-line v" />
            <text v-for="(l, j) in t.notes[k]" :key="j" x="582" :y="noteY(k, s) + 8 + j * 22" class="dg-b" :style="{ fontSize: '15px', fill: j === 0 ? '#543edc' : '#080635' }">{{ l }}</text>
          </g>
        </template>
        <DgStep :at="3">
          <DgArrow :d="`M546 ${s[7].y + 13} H568`" :tone="now(3) ? 'violet' : 'navy'" />
        </DgStep>
      </template>
    </DgWindow>

    <DgStep :at="3">
      <IxGlyph kind="agent" :x="160" :y="216" :s="2.6" tone="navy" />
    </DgStep>

    <DgStep :at="3" :cap="t.reply.cap" :cx="576" :cy="24">
      <DgTag :x="576" :y="34" :w="290" :h="138" :lines="t.reply.lines" serif :size="18" :lh="24" :bold="false" :hi="now(3)" :bar="now(3) ? 'violet' : 'navy'" />
    </DgStep>

    <DgStep :at="4" :cap="t.missing.cap" :cx="576" :cy="204">
      <g v-for="(l, j) in t.missing.items" :key="j">
        <rect x="576" :y="214 + j * 36" width="290" height="28" rx="5" style="fill:#fff; stroke:#543edc; stroke-width:1.5; stroke-dasharray:6 4" />
        <text x="590" :y="233 + j * 36" class="dg-b dg-violet" style="font-size:15px">{{ l }}</text>
      </g>
    </DgStep>
  </svg>
</template>
