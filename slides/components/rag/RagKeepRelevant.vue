<!-- RAG, knob 3 ("Keep only the relevant passages"). Draws the slide; the words come from the page's frontmatter `diagram:`.
  Clicks: 1 reranking, 2 compression, 3 corrective retrieval (each dims once the next one is said), 4 the takeaway.
  diagram: retriever, passages, generator, rerank { cap, keep: [2], drop, note: [2] }, compress { cap, file, line }, correct { cap, drop, note }, takeaway. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <DgSlab :x="0" :y="36" :w="120" :h="44" :rx="8" :label="t.retriever" bold />
    <DgArrow d="M120 58 H386" />
    <g style="fill:#fff;stroke:#080635;stroke-width:1.5"><rect x="170" y="44" width="28" height="20" rx="3" /><rect x="175" y="49" width="28" height="20" rx="3" /><rect x="180" y="54" width="28" height="20" rx="3" /></g>
    <text x="194" y="96" text-anchor="middle" style="font-size:14px">{{ t.passages }}</text>
    <IxGlyph kind="agent" :x="420" :y="58" :s="2.2" />
    <text x="420" y="18" text-anchor="middle" class="dg-b">{{ t.generator }}</text>

    <DgStep :at="1" :cap="t.rerank.cap" :cx="0" :cy="134" after="dim" v-slot="{ now: on }">
      <g style="fill:#efeef4;stroke:#b4b2c6;stroke-width:1"><rect v-for="i in 8" :key="i" x="0" :y="138 + i * 12" width="80" height="8" rx="2" /></g>
      <path d="M88 152 L118 172 M88 240 L118 222" class="dg-line g" />
      <DgSlab :x="124" :y="160" :w="170" :h="24" :label="t.rerank.keep[0]" :size="14" anchor="start" :px="8" :tone="on ? 'violet' : 'navy'" />
      <DgSlab :x="124" :y="190" :w="170" :h="24" :label="t.rerank.keep[1]" :size="13" anchor="start" :px="8" :tone="on ? 'violet' : 'navy'" />
      <DgSlab :x="124" :y="232" :w="170" :h="24" :label="t.rerank.drop" :size="14" anchor="start" :px="8" tone="paper" muted />
      <DgArrow d="M120 223 H294" tone="grey" dash :width="1.5" :head="false" />
      <text v-for="(l, i) in t.rerank.note" :key="i" x="0" :y="278 + i * 18" class="dg-note">{{ l }}</text>
    </DgStep>

    <DgStep :at="2" :cap="t.compress.cap" :cx="300" :cy="134" after="dim" v-slot="{ now: on }">
      <rect x="300" y="146" width="276" height="120" rx="6" style="fill:#fff;stroke:#b4b2c6;stroke-width:1.5" />
      <text x="314" y="167" class="dg-b" style="font-size:14px">{{ t.compress.file }}</text>
      <g style="fill:#e4e3ec"><rect x="314" y="178" width="240" height="6" rx="3" /><rect x="314" y="190" width="200" height="6" rx="3" /><rect x="314" y="228" width="230" height="6" rx="3" /><rect x="314" y="240" width="180" height="6" rx="3" /><rect x="314" y="252" width="214" height="6" rx="3" /></g>
      <rect x="306" y="200" width="264" height="22" rx="3" :style="{ fill: on ? '#ece9fc' : '#efeef4', transition: 'fill 0.4s' }" />
      <text x="314" y="216" class="dg-b" :style="{ fontSize: '14px', fill: on ? '#543edc' : '#080635', transition: 'fill 0.4s' }">{{ t.compress.line }}</text>
    </DgStep>

    <DgStep :at="3" :cap="t.correct.cap" :cx="614" :cy="134" v-slot="{ now: on }">
      <DgSlab :x="614" :y="150" :w="210" :h="28" :label="t.correct.drop" :size="14" anchor="start" :px="16" tone="paper" muted />
      <circle cx="614" cy="150" r="11" :style="{ fill: on ? '#543edc' : '#b4b2c6', stroke: '#fff', strokeWidth: 2, transition: 'fill 0.4s' }" />
      <path d="M609 145 L619 155 M619 145 L609 155" style="stroke:#fff;stroke-width:2.2;stroke-linecap:round" />
      <DgArrow d="M824 164 H850 V114 H60 V86" dash :tone="on ? 'violet' : 'grey'" />
      <text x="300" y="106" class="dg-note">{{ t.correct.note }}</text>
    </DgStep>

    <DgStep :at="4">
      <text x="868" y="316" text-anchor="end" class="dg-serif dg-violet" style="font-size:28px">{{ t.takeaway }}</text>
    </DgStep>
  </svg>
</template>
