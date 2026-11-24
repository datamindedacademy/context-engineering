<!-- RAG, "Just a tool". Callback of the Introduction's "A tool is a function" (IntroToolFunction, same horizontal geometry, shorter): the window on the left, the tool on the right. State 01: the whole picture grey (the tool, its name and description, the input, the result). Clicks: 1 the tool becomes the search: its name and description (the tag) and the tool list slab turn violet, 2 the query: the tool call slab and the arrow to the tool, 3 the passages: the arrow back and the tool result, drawn as three passages, each with a source tag (the query arrow turns grey: done).
  diagram: window { cap, base: [instructions, tool list, ticket, tool call, tool result] }, tool, fn: [before, after], fnNote: [before, after], tag: [before, after], desc, call: [before, after], result: [before, after], passage, source. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, clicks, now, past } = useDg()
const on = (n: number) => now(n) || past(n)
const slabs = computed(() => [
  { label: t.value.window.base[0], tone: 'soft', muted: true },
  { label: t.value.window.base[1], tone: 'soft', muted: !on(1), hi: 1 },
  { label: t.value.window.base[2], h: 22, muted: true },
  { label: t.value.window.base[3], h: 22, size: 14, muted: !on(2), hi: 2 },
  { label: clicks.value >= 3 ? undefined : t.value.window.base[4], h: 92, muted: true },
])
const pick = (pair: string[] | undefined, n: number) => (pair ? (on(n) ? pair[1] : pair[0]) : '')
</script>

<template>
  <svg class="dg" viewBox="0 0 868 330">
    <DgWindow :x="60" :y="30" :w="210" :h="290" :cap="t.window.cap" :slabs="slabs" muted>
      <template #slab="{ i, box }">
        <g v-if="i === 4 && clicks >= 3">
          <g v-for="r in 3" :key="r">
            <DgSlab :x="box.x + 8" :y="box.y + 6 + (r - 1) * 28" :w="box.w - 16" :h="24" :rx="4" :tone="now(3) ? 'violet' : 'soft'" :label="t.passage" :size="13" anchor="start" :px="10" />
            <rect :x="box.x + box.w - 78" :y="box.y + 9 + (r - 1) * 28" width="64" height="18" rx="9" style="stroke:none" :style="{ fill: now(3) ? '#543edc' : '#b4b2c6' }" />
            <text :x="box.x + box.w - 46" :y="box.y + 22 + (r - 1) * 28" text-anchor="middle" style="font-size:13px; font-weight:700; fill:#fff">{{ t.source }}</text>
          </g>
        </g>
      </template>
    </DgWindow>

    <text x="520" y="58" class="dg-cap">{{ t.tool }}</text>
    <rect x="520" y="70" width="300" height="236" rx="16" class="dg-frame" />
    <DgSlab :x="560" :y="92" :w="226" :h="124" :rx="8" :tone="on(1) ? 'navy' : 'paper'" />
    <text x="673" y="150" text-anchor="middle" class="dg-b" :class="{ 'dg-violet': now(1) }" :style="on(1) ? { fontSize: '19px' } : { fontSize: '17px', fill: '#8a88a3' }">{{ pick(t.fn, 1) }}</text>
    <text x="673" y="176" text-anchor="middle" class="dg-note">{{ pick(t.fnNote, 1) }}</text>

    <DgTag :x="560" :y="253" :w="226" :h="32" :lines="pick(t.tag, 1)" :size="14" :hi="now(1)" :bar="now(1) ? 'violet' : on(1) ? 'navy' : false" />
    <DgArrow d="M552 269 H278" :tone="now(1) ? 'violet' : 'grey'" dash />
    <text x="414" y="296" text-anchor="middle" :class="now(1) ? 'dg-violet' : 'dg-note'">{{ t.desc }}</text>

    <DgArrow d="M262 206 H552" :tone="now(2) ? 'violet' : 'grey'" />
    <text x="414" y="194" text-anchor="middle" :class="now(2) ? 'dg-violet dg-b' : 'dg-note'">{{ pick(t.call, 2) }}</text>

    <DgArrow d="M552 150 H278" :tone="now(3) ? 'violet' : on(3) ? 'navy' : 'grey'" />
    <text x="414" y="138" text-anchor="middle" :class="now(3) ? 'dg-violet dg-b' : on(3) ? '' : 'dg-note'">{{ pick(t.result, 3) }}</text>
  </svg>
</template>
