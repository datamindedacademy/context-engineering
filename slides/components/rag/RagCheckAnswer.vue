<!-- RAG, knob 5 ("Check the answer"). Draws the slide; the words come from the page's frontmatter `diagram:`.
  Clicks: 1 self-reflection (the wrong answer and its only source), 2 the rule (turns grey once said), 3 the agentic loop back to the retriever.
  diagram: retriever, generator, answer, reflect { cap, answer, source, note }, rule: [2], agentic { cap, loop }. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t } = useDg()
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <DgSlab :x="0" :y="162" :w="140" :h="48" :rx="8" :label="t.retriever" bold />
    <DgArrow d="M140 186 H262" />
    <IxGlyph kind="agent" :x="300" :y="186" :s="2.6" />
    <text x="300" y="242" text-anchor="middle" class="dg-b">{{ t.generator }}</text>
    <DgArrow d="M334 186 H418" />
    <rect x="424" y="148" width="396" height="76" rx="8" style="fill:#fff;stroke:#b4b2c6;stroke-width:1.5" />
    <text x="440" y="172" class="dg-note">{{ t.answer }}</text>

    <DgStep :at="1" :cap="t.reflect.cap" :cx="424" :cy="78">
      <text x="440" y="204" class="dg-b" style="font-size:17px">{{ t.reflect.answer }}</text>
      <circle cx="726" cy="198" r="12" style="fill:#b4b2c6;stroke:#fff;stroke-width:2" /><path d="M720.5 192.5 L731.5 203.5 M731.5 192.5 L720.5 203.5" style="stroke:#fff;stroke-width:2.4;stroke-linecap:round" />
      <DgSlab :x="424" :y="92" :w="208" :h="28" :label="t.reflect.source" :size="14" anchor="start" tone="ink" />
      <path d="M528 120 V146" class="dg-line g" />
      <text x="410" y="111" text-anchor="end" class="dg-note">{{ t.reflect.note }}</text>
    </DgStep>

    <DgStep :at="2" after="done">
      <DgTag :x="480" :y="240" :w="380" :h="58" :rx="6" :lines="t.rule" :lh="23" :px="18" :bold="false" />
    </DgStep>

    <DgStep :at="3" :cap="t.agentic.cap" :cx="258" :cy="282" anchor="middle">
      <DgArrow d="M446 226 C 446 360, 70 360, 70 214" tone="violet" :width="2.5" />
      <text x="258" y="316" text-anchor="middle" class="dg-serif dg-violet">{{ t.agentic.loop }}</text>
    </DgStep>
  </svg>
</template>
