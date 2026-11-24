<!-- RAG, "Retrieve, then generate". Classic RAG with generic labels, left to right: a question and the documents; a retriever finds the passages; the passages go with the question to the model; the model answers from them. Caps RETRIEVE (over the retriever and the passages) and GENERATE (over the model and the answer).
  State 01: the question (a tag) and the documents (doc glyphs, top). Clicks: 1 RETRIEVE: the retriever, the arrows from the question and from the documents into it, and the passages it returns (violet at this click, navy after); 2 GENERATE: the model (agent glyph), the arrow from the passages and the line from the question under the drawing, with its label; 3 the answer (a tag, violet bar) and its note.
  diagram: question, documents, retriever, passages, model, withQuestion, answer, answerNote, retrieve (cap), generate (cap). -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
const ink = (k: number) => (now(k) ? '#543edc' : '#080635')
</script>

<template>
  <svg class="dg" viewBox="0 0 868 300">
    <!-- the question and the documents -->
    <DgTag :x="0" :y="164" :w="150" :h="48" :lines="t.question" :size="18" bar="navy" />
    <IxGlyph v-for="(d, i) in [[272, 52], [290, 62], [308, 72]]" :key="i" kind="doc" :x="d[0]" :y="d[1]" :s="1.6" tone="navy" />
    <text x="290" y="118" text-anchor="middle" class="dg-note">{{ t.documents }}</text>

    <!-- 1 · retrieve -->
    <DgStep :at="1" :cap="t.retrieve" :cx="186" :cy="14">
      <path d="M186 24 H530" class="dg-line g" />
      <DgArrow d="M154 188 H200" :tone="now(1) ? 'violet' : 'navy'" />
      <DgArrow d="M290 126 V156" :tone="now(1) ? 'violet' : 'navy'" />
      <DgSlab :x="208" :y="162" :w="164" :h="52" :rx="8" :label="t.retriever" :tone="now(1) ? 'violet' : 'navy'" :size="17" bold />
      <DgArrow d="M376 188 H414" :tone="now(1) ? 'violet' : 'navy'" />
      <g :class="now(1) ? 'dg-slab-v' : 'dg-slab'">
        <rect v-for="k in 3" :key="k" x="422" :y="164 + (k - 1) * 17" width="96" height="13" rx="3" />
      </g>
      <text x="470" y="238" text-anchor="middle" class="dg-b" :style="{ fontSize: '15px', fill: ink(1) }">{{ t.passages }}</text>
    </DgStep>

    <!-- 2 · generate: the passages and the question go to the model -->
    <DgStep :at="2" :cap="t.generate" :cx="566" :cy="14">
      <path d="M566 24 H868" class="dg-line g" />
      <DgArrow d="M524 188 H580" :tone="now(2) ? 'violet' : 'navy'" />
      <path d="M75 216 V270 H620 V226" class="dg-line" :class="now(2) ? 'v' : 'g'" />
      <DgArrow d="M620 236 V222" :tone="now(2) ? 'violet' : 'grey'" />
      <text x="340" y="262" text-anchor="middle" class="dg-note">{{ t.withQuestion }}</text>
      <IxGlyph kind="agent" :x="620" :y="188" :s="2" :tone="now(2) ? 'violet' : 'navy'" />
      <text x="620" y="146" text-anchor="middle" class="dg-b" :style="{ fontSize: '15px', fill: ink(2) }">{{ t.model }}</text>
    </DgStep>

    <!-- 3 · the answer, from the passages -->
    <DgStep :at="3">
      <DgArrow d="M654 188 H700" :tone="now(3) ? 'violet' : 'navy'" />
      <DgTag :x="708" :y="164" :w="160" :h="48" :lines="t.answer" :size="18" bar="violet" :hi="now(3)" />
      <text x="788" y="238" text-anchor="middle" class="dg-note">{{ t.answerNote }}</text>
    </DgStep>
  </svg>
</template>
