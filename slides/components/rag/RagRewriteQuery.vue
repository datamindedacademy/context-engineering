<!-- RAG, Extras, "Rewrite the query". Two queries for the sweater ticket, one above the other, each with the first result of the search.
  State 01: the ticket as the query (cap and a serif tag). Clicks: 1 an arrow to its first result: an old past case, refused under the old rule (coral), with its cap; 2 the model rewrites the ticket: a short arrow down with its note, the rewritten query (a tag, violet bar) and its first result (violet), with a grey note; the first row dims; 3 the line under the drawing (HTML, sm-say).
  diagram: ticket { cap, lines: [2 lines] }, rewrite, query { cap, text }, first, results: [{ label: [2 lines] }, { label: [1 or 2 lines], note }], say. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
</script>

<template>
  <svg class="dg" viewBox="0 0 868 262">
    <DgStep :at="1" :appear="false" after="dim">
      <text x="0" y="20" class="dg-cap">{{ t.ticket.cap }}</text>
      <DgTag :x="0" :y="32" :w="384" :h="70" :lines="t.ticket.lines" serif :size="19" :lh="25" :bold="false" bar="navy" />
    </DgStep>
    <DgStep :at="1" after="dim">
      <text x="480" y="20" class="dg-cap" :class="{ 'dg-violet': now(1) }">{{ t.first }}</text>
      <DgArrow d="M392 67 H470" :tone="now(1) ? 'violet' : 'navy'" />
      <DgSlab :x="480" :y="32" :w="388" :h="70" tone="coral" :label="t.results[0].label" :size="16" :lh="22" anchor="start" />
    </DgStep>

    <DgStep :at="2">
      <DgArrow d="M40 108 V146" :tone="now(2) ? 'violet' : 'navy'" />
      <text x="56" y="132" class="dg-note">{{ t.rewrite }}</text>
      <text x="0" y="168" class="dg-cap" :class="{ 'dg-violet': now(2) }">{{ t.query.cap }}</text>
      <DgTag :x="0" :y="180" :w="384" :h="50" :lines="t.query.text" :size="19" :hi="now(2)" :bar="now(2) ? 'violet' : 'navy'" />
      <text x="480" y="168" class="dg-cap">{{ t.first }}</text>
      <DgArrow d="M392 205 H470" :tone="now(2) ? 'violet' : 'navy'" />
      <DgSlab :x="480" :y="180" :w="388" :h="50" :tone="now(2) ? 'violet' : 'navy'" :label="t.results[1].label" :size="16" :lh="20" anchor="start" bold />
      <text x="492" y="254" class="dg-note">{{ t.results[1].note }}</text>
    </DgStep>
  </svg>
  <p v-click="3" class="sm-say" style="margin-top: 0.6rem">{{ t.say }}</p>
</template>
