<!-- RAG, "The prompt instead". Two sets of documents, two ways into the same window: a short, stable page pasted into the instructions (left), the large, changing policies and past cases behind the search (right).
  State 01: the window (instructions, tool list, ticket). Clicks: 1 IN THE PROMPT: the page (a doc glyph, its name and note) and an arrow into a strip inside the instructions slab, with why (two grey lines), 2 BEHIND A SEARCH: the documents, the index (the dots of the pipeline's index), the tool call and one passage drop into the window, with an arrow from the index, and why. The left side turns grey at click 2 (said).
  diagram: window { cap, base: [instructions, tool list, ticket], call, result }, prompt { cap, doc, docNote, slab, why: [2 lines] }, index { cap, box, docs: [2 lines], why: [2 lines] }. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, now, past } = useDg()
const slabs = computed(() => [
  { h: 50, tone: 'navy' },
  { label: t.value.window.base[1], tone: 'navy' },
  { label: t.value.window.base[2], h: 22 },
  { label: t.value.window.call, h: 22, size: 14, at: 2 },
  { label: t.value.window.result, h: 24, size: 13, at: 2 },
])
const DOTS = [[614, 122], [636, 130], [660, 120], [620, 148], [648, 152], [670, 140], [604, 138], [680, 156]]
</script>

<template>
  <svg class="dg" viewBox="0 0 868 300">
    <DgWindow :y="30" :h="262" :cap="t.window.cap" :slabs="slabs">
      <template #slab="{ i, box }">
        <g v-if="i === 0">
          <text :x="box.x + box.w / 2" :y="box.y + 19" text-anchor="middle">{{ t.window.base[0] }}</text>
          <DgStep :at="1">
            <DgSlab :x="box.x + 10" :y="box.y + box.h - 24" :w="box.w - 20" :h="18" :rx="3" :tone="now(1) ? 'violet' : 'ink'" :label="t.prompt.slab" :size="13" />
          </DgStep>
        </g>
      </template>
    </DgWindow>

    <DgStep :at="1" :cap="t.prompt.cap" :cx="30" :cy="84" after="done">
      <IxGlyph kind="doc" :x="56" :y="138" :s="2" :tone="now(1) ? 'violet' : past(1) ? 'grey' : 'navy'" />
      <text x="92" y="134" class="dg-b">{{ t.prompt.doc }}</text>
      <text x="92" y="156" class="dg-note">{{ t.prompt.docNote }}</text>
      <DgArrow d="M200 168 C 260 176, 290 269, 336 269" :tone="now(1) ? 'violet' : 'grey'" />
      <text v-for="(l, j) in t.prompt.why" :key="j" x="30" :y="240 + j * 22" class="dg-note">{{ l }}</text>
    </DgStep>

    <DgStep :at="2" :cap="t.index.cap" :cx="590" :cy="84">
      <g :class="now(2) ? 'dg-slab-v' : 'dg-slab'"><rect x="590" y="104" width="100" height="64" rx="8" style="stroke-width:1.5" /></g>
      <circle v-for="(d, k) in DOTS" :key="k" :cx="d[0]" :cy="d[1]" r="3.5" :style="{ fill: now(2) ? '#543edc' : '#080635' }" />
      <text x="640" y="190" text-anchor="middle" class="dg-b">{{ t.index.box }}</text>
      <IxGlyph v-for="(d, k) in [[762, 118], [780, 128], [798, 138]]" :key="k" kind="doc" :x="d[0]" :y="d[1]" :s="1.6" tone="navy" />
      <text v-for="(l, j) in t.index.docs" :key="j" x="780" :y="182 + j * 20" text-anchor="middle" class="dg-note">{{ l }}</text>
      <DgArrow d="M746 136 H700" tone="navy" />
      <DgArrow d="M584 136 H536" :tone="now(2) ? 'violet' : 'navy'" />
      <text v-for="(l, j) in t.index.why" :key="j" x="590" :y="240 + j * 22" class="dg-note">{{ l }}</text>
    </DgStep>
  </svg>
</template>
