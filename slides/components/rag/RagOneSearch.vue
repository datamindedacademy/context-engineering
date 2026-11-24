<!-- RAG, "One search, two passages". The same ticket (RagTicket, grey) and window; one search over the policies and past cases brings in only the passages this ticket needs, each with its source. The method's shape, with its name in a caption, as in the Subagents chapter (CONTEXT ISOLATION). State 01: the ticket column, the window (instructions, tool list, ticket) and the documents on the right (a frame of grey doc glyphs). Clicks: 1 the tool call drops in and an arrow takes the query to the documents, 2 three documents turn violet and their passages drop into the window, one line each, the source first (an arrow back), 3 the caption under the drawing (the method's name and what it does) and the small four moves diagram (DgFourMoves) between the window and the documents, load it just in time lit, its name under it. The page carries the Source line of the 2020 paper.
  diagram: ticket: [3 lines], customer, agent, window { cap, base: [instructions, tool list, ticket], call, query }, docs, search, back: [2 lines], passages: [3 lines, each 'source: what it says'], name, line, move. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, now, past } = useDg()
const slabs = computed(() => [
  { label: t.value.window.base[0], tone: 'navy' },
  { label: t.value.window.base[1], tone: 'navy' },
  { label: t.value.window.base[2], h: 22 },
  { label: t.value.window.call, sub: t.value.window.query, h: 38, at: 1 },
  ...(t.value.passages ?? []).map((p: string) => ({ label: p, h: 24, at: 2, size: 13 })),
])
// the doc glyphs: 4 columns, 5 rows; the three that hold the passages
const COLS = [714, 754, 794, 834], ROWS = [70, 110, 150, 190, 230]
const FOUND = ['0-1', '2-3', '3-0']
</script>

<template>
  <svg class="dg" viewBox="0 0 868 296">
    <RagTicket muted />
    <DgWindow :y="26" :h="262" :cap="t.window.cap" :slabs="slabs">
      <template #default="{ s }">
        <DgStep :at="1">
          <DgArrow :d="`M532 ${s[3].y + 19} H672`" :tone="now(1) ? 'violet' : 'grey'" />
          <text x="602" :y="s[3].y + 8" text-anchor="middle" :class="now(1) ? 'dg-violet dg-b' : 'dg-note'">{{ t.search }}</text>
        </DgStep>
        <DgStep :at="2">
          <DgArrow :d="`M672 ${s[5].y + 12} H536`" :tone="now(2) ? 'violet' : 'navy'" />
          <text v-for="(l, j) in t.back" :key="j" x="602" :y="s[5].y - 22 + j * 18" text-anchor="middle" :class="j === 0 ? (now(2) ? 'dg-violet dg-b' : 'dg-b') : 'dg-note'">{{ l }}</text>
        </DgStep>
      </template>
    </DgWindow>

    <text x="774" y="30" text-anchor="middle" class="dg-cap">{{ t.docs }}</text>
    <rect x="686" y="42" width="176" height="214" rx="12" class="dg-frame" />
    <template v-for="(cy, r) in ROWS" :key="r">
      <IxGlyph v-for="(cx, c) in COLS" :key="c" kind="doc" :x="cx" :y="cy" :s="1.15"
        :tone="FOUND.includes(`${r}-${c}`) && (now(2) || past(2)) ? 'violet' : 'grey'" />
    </template>

    <DgStep :at="3">
      <DgFourMoves small :x="560" :y="204" :s="0.24" lit="load" :names="[t.move, '', '', '']" />
    </DgStep>
  </svg>
  <div v-click="3" style="margin-top: 6px">
    <div style="display: flex; align-items: baseline; gap: 14px">
      <span class="ix-cap">{{ t.name }}</span>
      <span class="ix-line" style="margin: 0; font-size: 19px">{{ t.line }}</span>
    </div>
  </div>
</template>
