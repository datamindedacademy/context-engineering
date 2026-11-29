<!-- RAG, "Instructions hold the job, a search the domain" (slide 19, page file 19-the-prompt-instead.md). The message (redesign of 30 November 2026): general instructions go in the instructions; domain knowledge sits behind a search. No "stable against changing" idea, no "why" lines. Redesigned 30 November 2026 from the approved draft.
  Left: three chips of general instructions (role, steps of the job, tone) and an arrow into a strip inside the instructions slab. Right: the domain documents (policies, past cases), the index, and one passage that drops into the window through the tool call.
  State 01: the window (instructions, tool list, ticket). Clicks: 1 the general instructions into the instructions slab, 2 the domain knowledge behind the search; the left side turns grey (said).
  diagram: window { cap, base: [instructions, tool list, ticket], call, result }, prompt { cap, chips: [3 short labels], slab }, index { cap, box, docs: [2 labels] }. -->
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
      <DgSlab v-for="(c, k) in t.prompt.chips" :key="k" :x="30" :y="104 + k * 46" :w="170" :h="34" :rx="17" :label="c" :size="15" bold :tone="now(1) ? 'violet' : past(1) ? 'paper' : 'ink'" :muted="past(1)" />
      <DgArrow d="M208 188 C 270 196, 290 269, 336 269" :tone="now(1) ? 'violet' : 'grey'" />
    </DgStep>

    <DgStep :at="2" :cap="t.index.cap" :cx="590" :cy="84">
      <g :class="now(2) ? 'dg-slab-v' : 'dg-slab'"><rect x="590" y="104" width="100" height="64" rx="8" style="stroke-width:1.5" /></g>
      <circle v-for="(d, k) in DOTS" :key="k" :cx="d[0]" :cy="d[1]" r="3.5" :style="{ fill: now(2) ? '#543edc' : '#080635' }" />
      <text x="640" y="190" text-anchor="middle" class="dg-b">{{ t.index.box }}</text>
      <IxGlyph v-for="(d, k) in [[762, 118], [780, 128], [798, 138]]" :key="k" kind="doc" :x="d[0]" :y="d[1]" :s="1.6" tone="navy" />
      <text v-for="(l, j) in t.index.docs" :key="j" x="780" :y="182 + j * 20" text-anchor="middle" class="dg-note">{{ l }}</text>
      <DgArrow d="M746 136 H700" tone="navy" />
      <DgArrow d="M584 136 H536" :tone="now(2) ? 'violet' : 'navy'" />
    </DgStep>
  </svg>
</template>
