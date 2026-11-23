<!-- RAG, "Back to the ticket". Callback of "One search, two passages" (RagOneSearch, same ticket column and window geometry), all grey: the sweater ticket, the window with the tool call and the three passages. The documents frame is gone; the reply takes its place on the right.
  State 01: the grey picture. Clicks: 1 the three passages turn violet (this store's rule and past case, found), 2 the reply drops into the window (violet) and an arrow leads to its words (serif, in a tag) on the right; the passages turn navy and the agent glyph turns navy (it wrote the reply), 3 what no document holds: a cap and two dashed violet boxes under the reply (the facts of the order, the action).
  diagram: ticket: [3 lines], customer, agent, window { cap, base: [instructions, tool list, ticket], call, query, reply }, passages: [3 lines], reply { cap, lines }, missing { cap, items: [2 lines] }. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, clicks, now } = useDg()
const slabs = computed(() => [
  { label: t.value.window.base[0], tone: 'soft', muted: true },
  { label: t.value.window.base[1], tone: 'soft', muted: true },
  { label: t.value.window.base[2], h: 22, muted: true },
  { label: t.value.window.call, sub: t.value.window.query, h: 38, muted: true },
  ...(t.value.passages ?? []).map((p: string) => ({ label: p, h: 24, size: 13, hi: 1, tone: clicks.value >= 2 ? 'navy' : 'soft', muted: clicks.value < 1 })),
  { label: t.value.window.reply, h: 30, at: 2 },
])
</script>

<template>
  <svg class="dg" viewBox="0 0 868 296">
    <RagTicket muted />
    <DgWindow :y="26" :h="262" :cap="t.window.cap" muted :slabs="slabs">
      <template #default="{ s }">
        <DgStep :at="2">
          <DgArrow :d="`M532 ${s[7].y + 15} H558`" :tone="now(2) ? 'violet' : 'navy'" />
        </DgStep>
      </template>
    </DgWindow>

    <DgStep :at="2">
      <IxGlyph kind="agent" :x="160" :y="216" :s="2.6" tone="navy" />
    </DgStep>

    <DgStep :at="2" :cap="t.reply.cap" :cx="566" :cy="30">
      <DgTag :x="566" :y="40" :w="296" :h="138" :lines="t.reply.lines" serif :size="18" :lh="24" :bold="false" :hi="now(2)" :bar="now(2) ? 'violet' : 'navy'" />
    </DgStep>

    <DgStep :at="3" :cap="t.missing.cap" :cx="566" :cy="206">
      <g v-for="(l, j) in t.missing.items" :key="j">
        <rect x="566" :y="216 + j * 36" width="296" height="28" rx="5" style="fill:#fff; stroke:#543edc; stroke-width:1.5; stroke-dasharray:6 4" />
        <text x="580" :y="235 + j * 36" class="dg-b dg-violet" style="font-size:15px">{{ l }}</text>
      </g>
    </DgStep>
  </svg>
</template>
