<!-- RAG, "How you retrieve depends on your use case" (30 November 2026; it replaces "A plain search instead" and RagPlainSearch). Two agents, two lanes with the same three columns: what the agent looks for, how it retrieves, what comes back. Only the middle column differs: the support agent searches by meaning over an index of vectors; a coding agent searches the files for an exact name with grep, and has no index. Both retrieve, then generate.
  State 01: the three column caps and the support agent's lane (the customer's words, the search by meaning, the passage). Clicks: 1 the coding agent's lane (a name in monospace, grep, a file and line in monospace), violet at this click; the first lane turns grey (said); 2 the line under the drawing (HTML, sm-say).
  diagram: cols: [3 caps], support { cap, query, method: [name, one line], result }, coding { cap, query, method: [name, one line], result }, say. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, now, past } = useDg()
const MONO = "'DM Mono', ui-monospace, Menlo, monospace"
const N = '#080635', V = '#543edc', G = '#8a88a3'
const X = [0, 308, 586], W = [250, 220, 282]
</script>

<template>
  <svg class="dg" viewBox="0 0 868 296">
    <text v-for="(c, i) in t.cols" :key="i" :x="X[i]" y="14" class="dg-cap">{{ c }}</text>

    <!-- the support agent: a question in the customer's words, found by meaning -->
    <g :class="{ 'ix-done': past(0) }">
      <text x="0" y="56" class="dg-b" :style="{ fontSize: '15px', letterSpacing: '0.08em', fill: past(0) ? G : N }">{{ t.support.cap }}</text>
      <DgTag :x="X[0]" :y="68" :w="W[0]" :h="60" :lines="t.support.query" serif :size="19" :bold="false" bar="navy" />
      <DgArrow d="M258 98 H298" :tone="past(0) ? 'grey' : 'navy'" />
      <DgSlab :x="X[1]" :y="68" :w="W[1]" :h="60" :rx="8" :tone="past(0) ? 'soft' : 'navy'" :label="t.support.method[0]" :size="18" bold />
      <text :x="X[1] + W[1] / 2" y="148" text-anchor="middle" :style="{ fontSize: '15px', fill: G }">{{ t.support.method[1] }}</text>
      <DgArrow d="M536 98 H576" :tone="past(0) ? 'grey' : 'navy'" />
      <DgSlab :x="X[2]" :y="68" :w="W[2]" :h="60" :rx="5" :tone="past(0) ? 'paper' : 'soft'" :label="t.support.result" :size="16" :muted="past(0)" />
    </g>

    <!-- 1 · a coding agent: an exact name, found with grep -->
    <DgStep :at="1">
      <text x="0" y="192" class="dg-b" :style="{ fontSize: '15px', letterSpacing: '0.08em', fill: now(1) ? V : N }">{{ t.coding.cap }}</text>
      <rect :x="X[0]" y="204" :width="W[0]" height="60" rx="5" class="ix-tag" />
      <rect :x="X[0]" y="204" width="4" height="60" :style="{ fill: N }" />
      <text :x="X[0] + 18" y="240" :style="{ fontFamily: MONO, fontSize: '18px', fill: N }">{{ t.coding.query }}</text>
      <DgArrow d="M258 234 H298" :tone="now(1) ? 'violet' : 'navy'" />
      <DgSlab :x="X[1]" :y="204" :w="W[1]" :h="60" :rx="8" :tone="now(1) ? 'violet' : 'navy'" :label="t.coding.method[0]" :size="18" bold />
      <text :x="X[1] + W[1] / 2" y="284" text-anchor="middle" :style="{ fontSize: '15px', fill: G }">{{ t.coding.method[1] }}</text>
      <DgArrow d="M536 234 H576" :tone="now(1) ? 'violet' : 'navy'" />
      <rect :x="X[2]" y="204" :width="W[2]" height="60" rx="5" style="fill:#e8e8f0; stroke:#080635; stroke-width:1.5" />
      <text :x="X[2] + W[2] / 2" y="240" text-anchor="middle" :style="{ fontFamily: MONO, fontSize: '16px', fill: N }">{{ t.coding.result }}</text>
    </DgStep>
  </svg>
  <p v-click="2" class="sm-say" style="margin-top: 0.9rem">{{ t.say }}</p>
</template>
