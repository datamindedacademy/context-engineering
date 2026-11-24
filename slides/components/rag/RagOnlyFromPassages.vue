<!-- RAG, Extras, "Answer only from the passages". The window after one search (instructions, tool list, ticket, the tool call, two passages) on the left; the lines the instructions add on the right, one per click.
  State 01: the window. Clicks: 1 to 3 one rule each (a tag, with a grey note under it when the rule has one), violet at its click, navy after; the instructions slab turns violet at click 1 and a violet line leads from it to the rules.
  diagram: window { cap, base: [instructions, tool list, ticket], call, query, passages: [2 lines] }, cap, rules: [{ text, note (optional) }] (three). -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, clicks, now } = useDg()
const ROW = [44, 124, 204]
const slabs = computed(() => [
  { label: t.value.window.base[0], tone: 'navy', hi: [1, 2, 3] },
  { label: t.value.window.base[1], tone: 'navy' },
  { label: t.value.window.base[2] },
  { label: t.value.window.call, sub: t.value.window.query, h: 38 },
  ...(t.value.window.passages ?? []).map((p: string) => ({ label: p, h: 24, size: 13 })),
])
</script>

<template>
  <svg class="dg" viewBox="0 0 868 296">
    <DgWindow :x="40" :y="26" :w="230" :h="262" :cap="t.window.cap" :slabs="slabs">
      <template #default="{ s }">
        <DgStep :at="1">
          <path :d="`M258 ${s[0].y + 13} H300 V${ROW[0] + 22} H330`" class="dg-line" :class="clicks >= 1 ? 'v' : 'g'" style="stroke-width:2; fill:none" />
        </DgStep>
      </template>
    </DgWindow>

    <DgStep :at="1">
      <text x="330" y="28" class="dg-cap" :class="{ 'dg-violet': now(1) }">{{ t.cap }}</text>
    </DgStep>
    <DgStep v-for="(r, i) in t.rules" :key="i" :at="i + 1">
      <DgTag :x="330" :y="ROW[i]" :w="538" :h="44" :lines="r.text" :size="19" :hi="now(i + 1)" :bar="now(i + 1) ? 'violet' : 'navy'" />
      <text v-if="r.note" x="346" :y="ROW[i] + 64" class="dg-note">{{ r.note }}</text>
    </DgStep>
  </svg>
</template>
