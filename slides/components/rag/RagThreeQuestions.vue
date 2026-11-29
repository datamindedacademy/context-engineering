<!-- RAG, "Three questions decide". Mario's decision flow (MCP, "Three questions decide if a tool needs a server"): a set of documents, three questions left to right; a yes goes down to the way in, a no goes right to the next question.
  State 01: the start pill, question 1, its yes and its way in (the instructions; since 30 November 2026 the first question asks if the text is general, for every ticket), with its example. Clicks: 1 question 2 and its way in, 2 question 3 and its way in (the index), 3 the no of question 3 and the way in on the right, 4 the line under the drawing (HTML, sm-say). The way in of the current click is violet, navy after.
  diagram: start, yes, no, questions: [{ q: [2 lines], way, eg }] (three), last { way: [2 lines], note: [2 lines] }, say. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
const cx = (i: number) => 95 + i * 210
const diamond = (i: number) => `${cx(i)},59 ${cx(i) + 88},115 ${cx(i)},171 ${cx(i) - 88},115`
</script>

<template>
  <svg class="dg" viewBox="0 0 868 304" style="margin-top: 0.4rem">
    <g class="dg-slab-s"><rect x="15" y="0" width="160" height="30" rx="15" /><text x="95" y="20" text-anchor="middle" style="font-size:14px">{{ t.start }}</text></g>
    <DgArrow d="M95 30 V57" tone="grey" />

    <DgStep v-for="(q, i) in t.questions" :key="i" :at="i" :appear="i > 0">
      <template v-if="i > 0">
        <DgArrow :d="`M${cx(i - 1) + 90} 115 H${cx(i) - 90}`" tone="grey" />
        <text :x="cx(i) - 105" y="106" text-anchor="middle" class="dg-note" style="font-size:13px">{{ t.no }}</text>
      </template>
      <polygon :points="diamond(i)" style="fill:#fff; stroke:#080635; stroke-width:1.5" />
      <text v-for="(l, j) in q.q" :key="j" :x="cx(i)" :y="111 + j * 18" text-anchor="middle" class="dg-b" style="font-size:14px">{{ l }}</text>
      <DgArrow :d="`M${cx(i)} 171 V202`" :tone="now(i) ? 'violet' : 'navy'" />
      <text :x="cx(i) + 10" y="190" class="dg-note" style="font-size:13px">{{ t.yes }}</text>
      <DgSlab :x="cx(i) - 85" :y="206" :w="170" :h="50" :rx="8" :tone="now(i) ? 'violet' : 'navy'" :label="q.way" :size="17" bold />
      <text :x="cx(i)" y="282" text-anchor="middle" class="dg-note" style="font-size:13px">{{ q.eg }}</text>
    </DgStep>

    <DgStep :at="3">
      <DgArrow :d="`M${cx(2) + 90} 115 H${cx(2) + 128}`" tone="grey" />
      <text :x="cx(2) + 109" y="106" text-anchor="middle" class="dg-note" style="font-size:13px">{{ t.no }}</text>
      <DgSlab :x="cx(2) + 132" :y="64" :w="216" :h="102" :rx="8" :tone="now(3) ? 'violet' : 'navy'" />
      <text v-for="(l, j) in t.last.way" :key="'w' + j" :x="cx(2) + 240" :y="92 + j * 20" text-anchor="middle" class="dg-b" :class="{ 'dg-violet': now(3) }" style="font-size:16px">{{ l }}</text>
      <text v-for="(l, j) in t.last.note" :key="j" :x="cx(2) + 240" :y="138 + j * 17" text-anchor="middle" class="dg-note" style="font-size:13px">{{ l }}</text>
    </DgStep>
  </svg>
  <p v-click="4" class="sm-say" style="margin-top: 0.3rem">{{ t.say }}</p>
</template>
