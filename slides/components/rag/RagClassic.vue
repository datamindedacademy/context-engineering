<!-- RAG, "Retrieve, then generate". Classic RAG with generic labels, left to right: a question and the documents; a retriever finds the passages; the passages go with the question to the model; the model answers from them. Caps RETRIEVE (over the retriever and the passages) and GENERATE (over the model and the answer). Since the polish of 29 November 2026 the drawing is larger (documents, boxes, tags) and centred between the title and the footer.
  State 01: the question (a tag) and the documents (doc glyphs, top). Clicks: 1 RETRIEVE: the retriever, the arrows from the question and from the documents into it, and the passages it returns (violet at this click, navy after); 2 GENERATE: the model (agent glyph), the arrow from the passages and the line from the question under the drawing (no label: the notes say it); 3 the answer (a tag, violet bar).
  diagram: question, documents, retriever, passages, model, answer, retrieve (cap), generate (cap). -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
const ink = (k: number) => (now(k) ? '#543edc' : '#080635')
</script>

<template>
  <svg class="dg" viewBox="0 0 868 316" style="margin-top: 50px">
    <!-- the question and the documents -->
    <DgTag :x="0" :y="204" :w="150" :h="56" :lines="t.question" :size="18" bar="navy" />
    <IxGlyph v-for="(d, i) in [[272, 74], [290, 86], [308, 98]]" :key="i" kind="doc" :x="d[0]" :y="d[1]" :s="1.9" tone="navy" />
    <text x="290" y="150" text-anchor="middle" class="dg-note">{{ t.documents }}</text>

    <!-- 1 · retrieve -->
    <DgStep :at="1" :cap="t.retrieve" :cx="186" :cy="14">
      <path d="M186 24 H530" class="dg-line g" />
      <DgArrow d="M154 232 H200" :tone="now(1) ? 'violet' : 'navy'" />
      <DgArrow d="M290 160 V194" :tone="now(1) ? 'violet' : 'navy'" />
      <DgSlab :x="208" :y="202" :w="164" :h="60" :rx="8" :label="t.retriever" :tone="now(1) ? 'violet' : 'navy'" :size="18" bold />
      <DgArrow d="M376 232 H414" :tone="now(1) ? 'violet' : 'navy'" />
      <g :class="now(1) ? 'dg-slab-v' : 'dg-slab'">
        <rect v-for="k in 3" :key="k" x="422" :y="205 + (k - 1) * 20" width="96" height="15" rx="3" />
      </g>
      <text x="470" y="290" text-anchor="middle" class="dg-b" :style="{ fontSize: '16px', fill: ink(1) }">{{ t.passages }}</text>
    </DgStep>

    <!-- 2 · generate: the passages and the question go to the model -->
    <DgStep :at="2" :cap="t.generate" :cx="566" :cy="14">
      <path d="M566 24 H868" class="dg-line g" />
      <DgArrow d="M524 232 H582" :tone="now(2) ? 'violet' : 'navy'" />
      <path d="M75 260 V304 H620 V274" class="dg-line" :class="now(2) ? 'v' : 'g'" />
      <DgArrow d="M620 284 V268" :tone="now(2) ? 'violet' : 'grey'" />
      <IxGlyph kind="agent" :x="620" :y="232" :s="2.2" :tone="now(2) ? 'violet' : 'navy'" />
      <text x="620" y="190" text-anchor="middle" class="dg-b" :style="{ fontSize: '16px', fill: ink(2) }">{{ t.model }}</text>
    </DgStep>

    <!-- 3 · the answer, from the passages -->
    <DgStep :at="3">
      <DgArrow d="M656 232 H700" :tone="now(3) ? 'violet' : 'navy'" />
      <DgTag :x="708" :y="204" :w="160" :h="56" :lines="t.answer" :size="18" bar="violet" :hi="now(3)" />
    </DgStep>
  </svg>
</template>
