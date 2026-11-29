<!-- RAG, "The generic reply". The sweater ticket; the window holds the instructions, the tool list and the ticket, nothing of this store; the reply follows stores in general.
  State 01: the ticket column (RagTicket) and the window. Clicks: 1 the reply: a slab drops into the window on the ticket (violet, then soft) and an arrow from it leads to the reply's words in a tag on the right; under the tag, the training slab of the Introduction's "On its own, a model has three limits" (IntroModelAlone), with a short arrow up into the reply: the reply comes from training, 2 this store's rule, a tag with a doc glyph, under the cap of this store's documents, 3 how the team handled such a case before, a tag with a doc glyph (the reply turns grey from click 2). The sources are in the notes, not on the slide (simplification, 29 November 2026).
  diagram: ticket: [3 lines], customer, agent, window { cap, base: [instructions, tool list, ticket], reply }, reply { cap, lines: [3 lines] }, training { slab }, store { cap, rule, case }. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
</script>

<template>
  <svg class="dg" viewBox="0 0 868 340">
    <RagTicket />
    <DgWindow :y="26" :h="262" :cap="t.window.cap" :slabs="[
      { label: t.window.base[0], tone: 'navy' },
      { label: t.window.base[1], tone: 'navy' },
      { label: t.window.base[2], h: 22 },
      { label: t.window.reply, h: 22, at: 1 },
    ]">
      <template #default="{ s }">
        <DgStep :at="1" after="done">
          <text x="580" y="34" class="dg-cap" :class="{ 'dg-violet': now(1) }">{{ t.reply.cap }}</text>
          <DgTag :x="580" :y="46" :w="284" :h="92" :lines="t.reply.lines" serif :size="18" :lh="25" :bold="false" :bar="now(1) ? 'violet' : 'navy'" />
          <DgArrow :d="`M532 ${s[3].y + 11} H556 V92 H572`" :tone="now(1) ? 'violet' : 'grey'" />
          <DgSlab :x="580" :y="160" :w="96" :h="28" :rx="8" :label="t.training.slab" :tone="now(1) ? 'violet' : 'soft'" :size="14" />
          <DgArrow d="M628 158 V144" :tone="now(1) ? 'violet' : 'grey'" />
        </DgStep>
      </template>
    </DgWindow>

    <text v-click="2" x="580" y="226" class="dg-cap">{{ t.store.cap }}</text>
    <DgStep :at="2">
      <DgTag :x="580" :y="238" :w="284" :h="36" :lines="t.store.rule" :px="44" :hi="now(2)" :bar="now(2) ? 'violet' : 'navy'" />
      <IxGlyph kind="doc" :x="602" :y="256" :s="0.7" :tone="now(2) ? 'violet' : 'navy'" />
    </DgStep>
    <DgStep :at="3">
      <DgTag :x="580" :y="284" :w="284" :h="36" :lines="t.store.case" :px="44" :hi="now(3)" :bar="now(3) ? 'violet' : 'navy'" />
      <IxGlyph kind="doc" :x="602" :y="302" :s="0.7" :tone="now(3) ? 'violet' : 'navy'" />
    </DgStep>
  </svg>
</template>
