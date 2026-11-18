<!-- RAG, knob 2 ("Search in the right direction"). Draws the slide; the words come from the page's frontmatter `diagram:`.
  Clicks: 0 the question goes straight to the retriever; 1 query rewriting (the straight arrow fades); 2 routing; 3 hybrid search.
  diagram: when, whenSub, question: [2], retriever, rewrite { cap, queries: [2] }, route { cap, sources: [3], note }, hybrid { cap, modes: [2], note: [2] }.
  route.sources: the middle one (past trips) is drawn grey, the search does not go there. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <text x="0" y="104" class="dg-serif" style="font-size:22px" :style="{ fill: clicks > 0 ? '#8a88a3' : '#543edc', transition: 'fill 0.4s' }">{{ t.when }}</text>
    <text x="0" y="128" class="dg-note">{{ t.whenSub }}</text>
    <DgSlab :x="0" :y="150" :w="230" :h="56" :rx="8" :label="t.question" :lh="21" anchor="start" :px="16" bold tone="paper" />
    <DgArrow d="M230 178 H554" :style="{ opacity: clicks > 0 ? 0 : 1, transition: 'opacity 0.4s' }" />
    <g class="dg-slab"><rect x="560" y="76" width="300" height="166" rx="10" /></g>
    <text x="576" y="102" class="dg-b">{{ t.retriever }}</text>

    <DgStep :at="1" :cap="t.rewrite.cap" :cx="270" :cy="102" v-slot="{ now: on }">
      <DgArrow d="M230 178 C 252 178, 248 130, 268 130 M230 178 C 252 178, 248 226, 268 226" :tone="on ? 'violet' : 'navy'" :head="false" />
      <DgSlab :x="270" :y="116" :w="252" :h="28" :rx="6" :label="t.rewrite.queries[0]" :size="14" anchor="start" :px="14" :tone="on ? 'violet' : 'navy'" />
      <DgSlab :x="270" :y="212" :w="180" :h="28" :rx="6" :label="t.rewrite.queries[1]" :size="14" anchor="start" :px="14" :tone="on ? 'violet' : 'navy'" />
    </DgStep>

    <DgStep :at="2" :cap="t.route.cap" :cx="500" :cy="182" anchor="middle" v-slot="{ now: on }">
      <IxGlyph kind="doc" :x="604" :y="134" :s="1.4" />
      <IxGlyph kind="doc" tone="grey" :x="604" :y="174" :s="1.4" />
      <IxGlyph kind="doc" :x="604" :y="214" :s="1.4" />
      <text x="628" y="139" class="dg-b">{{ t.route.sources[0] }}</text>
      <text x="628" y="179" style="fill:#8a88a3">{{ t.route.sources[1] }}</text>
      <text x="628" y="219" class="dg-b">{{ t.route.sources[2] }}</text>
      <text x="560" y="264" class="dg-note">{{ t.route.note }}</text>
      <DgArrow d="M522 130 C 552 130, 560 134, 584 134" :tone="on ? 'violet' : 'navy'" />
      <DgArrow d="M450 226 C 520 226, 540 214, 584 214" :tone="on ? 'violet' : 'navy'" />
    </DgStep>

    <DgStep :at="3" :cap="t.hybrid.cap" :cx="270" :cy="276">
      <DgSlab v-for="(m, i) in t.hybrid.modes" :key="i" :x="270" :y="286 + i * 30" :w="150" :h="24" :label="m" :size="14" tone="violet" />
      <DgArrow d="M420 298 C 450 298, 450 313, 480 313 M420 328 C 450 328, 450 313, 480 313" tone="violet" :head="false" />
      <g style="fill:#ece9fc;stroke:#543edc;stroke-width:1.2"><rect x="484" y="292" width="70" height="9" rx="2" /><rect x="484" y="304" width="70" height="9" rx="2" /><rect x="484" y="316" width="70" height="9" rx="2" /><rect x="484" y="328" width="70" height="9" rx="2" /></g>
      <text v-for="(l, i) in t.hybrid.note" :key="i" x="576" :y="318 + i * 20" class="dg-note">{{ l }}</text>
    </DgStep>
  </svg>
</template>
