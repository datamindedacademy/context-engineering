<!-- Introduction, "The whole window is reread every turn". The agent loop on the left (model, harness); the window holds the user's message, and each turn adds the model's tool call and the tool result; the model's reply comes last; the model rereads all of it every turn.
  State 01: the loop, and the window with the instructions, the tool list and the ticket, marked as the user's message. Clicks: 1 turn one (a tool call and a tool result drop in, each marked with who wrote it; the loop arrows violet), 2 turn two, 3 the reply drops in, marked as written by the model, 4 the whole window: a violet frame, the "reads" arrow violet with "the whole window, every turn", and under the loop "the model keeps nothing between calls".
  diagram: model, harness: [2 lines], reads, call, result, window { cap, base: [instructions, tool list, ticket] }, turn: [call, result], reply, who { ticket, call, result, reply }, reread: [2 lines], keeps: [2 lines]. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
const slabs = computed(() => [
  { label: t.value.window.base[0], tone: 'navy' },
  { label: t.value.window.base[1], tone: 'navy' },
  { label: t.value.window.base[2], h: 22 },
  ...[1, 2].flatMap(n => [
    { label: t.value.turn[0], h: 22, size: 14, at: n },
    { label: t.value.turn[1], h: 36, at: n },
  ]),
  { label: t.value.reply, h: 30, at: 3 },
])
// who wrote a slab: a short tick from the window's edge and a note, at the slab's middle
const WHO = [{ i: 2, key: 'ticket', at: 0 }, { i: 3, key: 'call', at: 1 }, { i: 4, key: 'result', at: 1 }, { i: 7, key: 'reply', at: 3 }]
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
        <template v-for="w in WHO" :key="w.key">
          <DgStep :at="w.at" :appear="w.at > 0">
            <path :d="`M546 ${s[w.i].y + s[w.i].h / 2} H560`" class="dg-line g" style="stroke-width:1.5" />
            <text x="568" :y="s[w.i].y + s[w.i].h / 2 + 5" :class="now(w.at) && w.at > 0 ? 'dg-b dg-violet' : 'dg-note'">{{ t.who[w.key] }}</text>
          </DgStep>
        </template>
        <DgStep :at="4">
          <rect x="330" y="30" width="210" height="310" rx="12" style="fill:none; stroke:#543edc; stroke-width:3" />
        </DgStep>
      </template>
    </DgWindow>

    <DgStep :at="4">
      <text v-for="(l, i) in t.reread" :key="i" x="254" :y="134 + i * 20" text-anchor="middle" class="dg-b dg-violet">{{ l }}</text>
      <text v-for="(l, i) in t.keeps" :key="'k' + i" x="150" :y="334 + i * 20" text-anchor="middle" class="dg-b dg-violet">{{ l }}</text>
    </DgStep>
  </svg>
</template>
