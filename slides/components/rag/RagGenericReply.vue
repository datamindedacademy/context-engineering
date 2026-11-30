<!-- RAG, "An LLM only knows about its training data". The sweater ticket; the window holds the instructions, the tool list and the ticket, nothing of this store; the reply promises what the store does not offer (the airline's case of the slide before, on our own agent).
  State 01: the ticket column (RagTicket: the customer's words, one grey line with the date of the order and today's date, the support agent) and the window. Clicks: 1 the reply: a slab drops into the window on the ticket and an arrow from it leads to the reply's words in a tag on the right (violet at this click); 2 the store's policy, under its cap: the first rule, a tag with a doc glyph; the reply's tag turns coral (it is wrong); 3 the second rule. A rule is violet at its click, then navy.
  diagram: ticket: [3 lines], customer (the grey line under the ticket), agent, window { cap, base: [instructions, tool list, ticket], reply }, reply { cap, lines: [3 lines] }, store { cap, rules: [2 short lines] }. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, now, clicks } = useDg()
const wrong = computed(() => clicks.value >= 2)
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
        <DgStep :at="1">
          <text x="580" y="34" class="dg-cap" :class="{ 'dg-violet': now(1) }" :style="wrong ? { fill: '#c2412a' } : undefined">{{ t.reply.cap }}</text>
          <rect x="580" y="46" width="288" height="96" rx="5" :style="{ fill: wrong ? '#fff0ec' : '#f3f3f7', transition: 'fill 0.4s' }" />
          <rect x="580" y="46" width="4" height="96" :style="{ fill: wrong ? '#fc6b51' : now(1) ? '#543edc' : '#080635', transition: 'fill 0.4s' }" />
          <text v-for="(l, i) in t.reply.lines" :key="i" x="598" :y="77 + i * 26" class="dg-serif" style="font-size:18px">{{ l }}</text>
          <DgArrow :d="`M532 ${s[3].y + 11} H556 V94 H572`" :tone="now(1) ? 'violet' : 'navy'" />
        </DgStep>
      </template>
    </DgWindow>

    <text v-click="2" x="580" y="196" class="dg-cap">{{ t.store.cap }}</text>
    <DgStep v-for="(r, i) in t.store.rules" :key="i" :at="i + 2">
      <DgTag :x="580" :y="208 + i * 50" :w="288" :h="40" :lines="r" :size="16" :px="44" :hi="now(i + 2)" :bar="now(i + 2) ? 'violet' : 'navy'" />
      <IxGlyph kind="doc" :x="602" :y="228 + i * 50" :s="0.7" :tone="now(i + 2) ? 'violet' : 'navy'" />
    </DgStep>
  </svg>
</template>
