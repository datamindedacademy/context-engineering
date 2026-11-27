<!-- RAG, "The generic reply". The sweater ticket; the window holds the instructions, the tool list and the ticket, nothing of this store; the reply follows stores in general. State 01: the ticket column (RagTicket) and the window. Clicks: 1 the reply: a slab drops into the window on the ticket (violet, then soft) and an arrow from it leads to the reply's words in a tag on the right; under the tag, the training slab of the Introduction's "A model only writes text" (IntroModelAlone) with its note: the reply comes from training, 2 this store's rule from the policies, with its source, 3 how the team handled such a case before, from a past case, with its source (the reply turns grey from click 2).
  diagram: ticket: [3 lines], customer, agent, window { cap, base: [instructions, tool list, ticket], reply }, reply { cap, lines: [3 lines] }, training { slab, note }, store { cap, rule, ruleSrc, case, caseSrc }. -->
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
          <DgSlab :x="580" :y="148" :w="96" :h="28" :rx="8" :label="t.training.slab" :tone="now(1) ? 'violet' : 'soft'" :size="14" />
          <text x="688" y="167" class="dg-note">{{ t.training.note }}</text>
        </DgStep>
      </template>
    </DgWindow>

    <text v-click="2" x="580" y="206" class="dg-cap">{{ t.store.cap }}</text>
    <DgStep :at="2">
      <DgTag :x="580" :y="216" :w="284" :h="32" :lines="t.store.rule" :hi="now(2)" :bar="now(2) ? 'violet' : 'navy'" />
      <text x="596" y="266" class="dg-note">{{ t.store.ruleSrc }}</text>
    </DgStep>
    <DgStep :at="3">
      <DgTag :x="580" :y="278" :w="284" :h="32" :lines="t.store.case" :hi="now(3)" :bar="now(3) ? 'violet' : 'navy'" />
      <text x="596" y="328" class="dg-note">{{ t.store.caseSrc }}</text>
    </DgStep>
  </svg>
</template>
