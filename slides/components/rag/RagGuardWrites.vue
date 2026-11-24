<!-- RAG, Extras, "Guard who writes". The exercise's fake past case: whoever writes it writes into the window. Bottom row left to right: a person, the fake case (coral), the index; the window on the right; the reply in the top row, level with the reply slab, so no arrows cross.
  State 01: the person and its note, the fake case with its cap, an arrow into the index; the window with the instructions, the tool list, the ticket and the tool call. Clicks: 1 an arrow from the index into the window and the fake case drops in as a tool result (coral); 2 the reply drops into the window and an arrow leads to its words (serif, in a tag with a coral bar) in the top row; 3 the guard: a violet gate between the fake case and the index, with its cap; the arrow from the fake case now ends on the gate, a violet cross on the dashed grey line after it; what the fake case caused turns grey (the arrow into the window, the tool result, the reply slab, the reply and its arrow); the line under the drawing (HTML, sm-say).
  diagram: writer: [2 lines], fake { cap, lines: [2 lines] }, index, window { cap, base: [instructions, tool list, ticket], call, query, result, reply }, reply { cap, lines: [lines] }, guard (cap), say. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, clicks, now } = useDg()
const stopped = computed(() => clicks.value >= 3)
const slabs = computed(() => [
  { label: t.value.window.base[0], tone: 'navy' },
  { label: t.value.window.base[1], tone: 'navy' },
  { label: t.value.window.base[2] },
  { label: t.value.window.call, sub: t.value.window.query, h: 38 },
  { label: t.value.window.result, size: 13, tone: stopped.value ? 'soft' : 'coral', muted: stopped.value, at: 1 },
  { label: t.value.window.reply, muted: stopped.value, at: 2 },
])
const toneAt = (n: number) => (stopped.value ? 'grey' : now(n) ? 'violet' : 'navy')
const replyInk = computed(() => (stopped.value ? '#b4b2c6' : '#c2412a'))
</script>

<template>
  <svg class="dg" viewBox="0 0 868 296">
    <IxGlyph kind="head" :x="50" :y="200" :s="1.6" tone="navy" />
    <text v-for="(l, j) in t.writer" :key="j" x="50" :y="242 + j * 18" text-anchor="middle" class="dg-note">{{ l }}</text>
    <DgArrow d="M94 212 H118" />
    <text x="126" y="164" class="dg-cap">{{ t.fake.cap }}</text>
    <DgSlab :x="126" :y="176" :w="330" :h="72" tone="coral" :label="t.fake.lines" :size="15" :lh="21" anchor="start" />
    <DgArrow v-if="!stopped" d="M464 212 H530" />
    <DgSlab :x="538" :y="188" :w="76" :h="48" :label="t.index" :size="16" />

    <DgWindow :x="660" :y="26" :w="208" :h="262" :cap="t.window.cap" :slabs="slabs">
      <template #default="{ s }">
        <DgStep :at="1">
          <DgArrow :d="`M620 212 C 644 212, 644 ${s[4].y + 13}, 668 ${s[4].y + 13}`" :tone="toneAt(1)" />
        </DgStep>
        <DgStep :at="2">
          <DgArrow :d="`M668 ${s[5].y + 13} H600`" :tone="toneAt(2)" />
        </DgStep>
      </template>
    </DgWindow>

    <DgStep :at="2" :cap="t.reply.cap" :cx="126" :cy="22">
      <rect x="126" y="34" width="466" height="80" rx="5" class="ix-tag" />
      <rect x="126" y="34" width="4" height="80" :style="{ fill: replyInk, transition: 'fill 0.4s' }" />
      <text v-for="(l, j) in t.reply.lines" :key="j" x="144" :y="66 + j * 26" class="dg-serif" :style="{ fontSize: '19px', fill: replyInk, transition: 'fill 0.4s' }">{{ l }}</text>
    </DgStep>

    <DgStep :at="3">
      <DgArrow d="M464 212 H482" tone="violet" />
      <rect x="486" y="172" width="8" height="80" rx="3" style="fill:#543edc" />
      <text x="490" y="164" text-anchor="middle" class="dg-cap dg-violet">{{ t.guard }}</text>
      <DgArrow d="M500 212 H530" tone="grey" dash :head="false" />
      <path d="M509 205 l12 14 M521 205 l-12 14" style="stroke:#543edc; stroke-width:3; stroke-linecap:round" />
    </DgStep>
  </svg>
  <p v-click="3" class="sm-say" style="margin-top: 0.3rem">{{ t.say }}</p>
</template>
