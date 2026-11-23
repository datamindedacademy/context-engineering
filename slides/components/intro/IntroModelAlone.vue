<!-- Introduction, "The model sees only its window". The model and the only two things it knows; it can only write text.
  Clicks: 1 its training (a grey slab above it, with a note), 2 the context window, empty (DgWindow), and the arrow it reads along, 3 the text it writes (the only output).
  diagram: model, training, trainingNote, window { cap, empty }, reads, text, textNote: [2 lines]. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <IxGlyph kind="agent" :x="474" :y="214" :s="2.6" />
    <text x="474" y="274" text-anchor="middle" class="dg-b">{{ t.model }}</text>

    <DgStep :at="1">
      <DgSlab :x="404" :y="54" :w="140" :h="44" :rx="8" :tone="now(1) ? 'violet' : 'soft'" :label="t.training" />
      <DgArrow d="M474 104 V170" :tone="now(1) ? 'violet' : 'navy'" />
      <text x="560" y="82" class="dg-note">{{ t.trainingNote }}</text>
    </DgStep>

    <DgStep :at="2">
      <DgWindow :x="60" :y="50" :w="210" :h="300" :cap="t.window.cap" />
      <text x="165" y="205" text-anchor="middle" class="dg-note">{{ t.window.empty }}</text>
      <DgArrow d="M278 214 H426" :tone="now(2) ? 'violet' : 'navy'" />
      <text x="352" y="202" text-anchor="middle" :class="{ 'dg-violet': now(2) }">{{ t.reads }}</text>
    </DgStep>

    <DgStep :at="3">
      <DgArrow d="M522 214 H624" tone="violet" />
      <DgSlab :x="634" :y="192" :w="150" :h="44" :rx="8" tone="violet" :label="t.text" />
      <text v-for="(l, i) in t.textNote" :key="i" x="709" :y="266 + i * 20" text-anchor="middle" class="dg-note">{{ l }}</text>
    </DgStep>
  </svg>
</template>
