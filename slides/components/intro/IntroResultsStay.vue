<!-- Introduction, "Results stay in the window". The agent loop on the left (model, harness); each turn drops a tool call and a tool result into the window, and they stay.
  Clicks: 1 to 3 one turn each (a call and a result drop in, a TURN cap beside them, grey once passed; at click 1 the loop arrows are violet), 4 a violet bracket over the whole window: the model rereads all of it, and the "reads" arrow turns violet.
  diagram: model, harness: [2 lines], reads, call, result, window { cap, base: [instructions, tool list, ticket] }, turn: [call, result], turns: [3 caps], reread. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
const slabs = computed(() => [
  { label: t.value.window.base[0], tone: 'navy' },
  { label: t.value.window.base[1], tone: 'navy' },
  { label: t.value.window.base[2], h: 22 },
  ...[1, 2, 3].flatMap(n => [
    { label: t.value.turn[0], h: 22, size: 14, at: n },
    { label: t.value.turn[1], h: 36, at: n },
  ]),
])
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <IxGlyph kind="agent" :x="150" :y="112" :s="2.4" />
    <text x="150" y="166" text-anchor="middle" class="dg-b">{{ t.model }}</text>
    <DgSlab :x="80" :y="244" :w="140" :h="56" :rx="8" tone="navy" :label="t.harness" />
    <DgArrow d="M322 112 H186" :tone="now(4) ? 'violet' : 'navy'" />
    <text x="254" y="100" text-anchor="middle" :class="now(4) ? 'dg-b dg-violet' : ''">{{ t.reads }}</text>
    <DgArrow d="M150 178 V236" :tone="now(1) ? 'violet' : 'navy'" />
    <text x="162" y="212" :class="now(1) ? 'dg-violet' : 'dg-note'">{{ t.call }}</text>
    <DgArrow d="M226 272 H322" :tone="now(1) ? 'violet' : 'navy'" />
    <text x="274" y="296" text-anchor="middle" :class="now(1) ? 'dg-violet' : 'dg-note'">{{ t.result }}</text>

    <DgWindow :slabs="slabs">
      <template #default="{ s }">
        <DgStep v-for="n in 3" :key="n" :at="n" :cap="t.turns[n - 1]" :cx="580" :cy="s[2 + 2 * n].y + (s[1 + 2 * n].y + s[1 + 2 * n].h - s[2 + 2 * n].y) / 2 + 5" after="done">
          <template #default="{ now: cur }">
            <path :d="`M552 ${s[2 + 2 * n].y} h8 V${s[1 + 2 * n].y + s[1 + 2 * n].h} h-8`" class="dg-line" :class="cur ? 'v' : 'g'" />
          </template>
        </DgStep>
        <DgStep :at="4">
          <path :d="`M660 ${s[s.length - 1].y} h8 V${s[0].y + s[0].h} h-8`" class="dg-line v" />
          <text x="684" :y="Math.round((s[s.length - 1].y + s[0].y + s[0].h) / 2) + 6" class="dg-b dg-violet" style="font-size:17px">{{ t.reread }}</text>
        </DgStep>
      </template>
    </DgWindow>
  </svg>
</template>
