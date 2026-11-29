<!-- Introduction, "The support agent answers the store's tickets". The running example: the store with its support agent, a customer's ticket, what the agent does for it, and its one tool. Since the polish of 29 November 2026 the drawing is centred between the title and the footer and the ticket's words are 16px.
  State 01: the store (a dashed frame with its cap and note) and the support agent in it. Clicks: 1 the customer and the ticket, with an arrow into the store to the agent, 2 what the agent does for a ticket: three steps in a row, 3 the orders tool, its call and what it does, with an arrow from the agent.
  diagram: store, storeNote, agent, customer, ticket: [cap, then the ticket's words, one string per line], steps: [3], tool, call, returns. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
const MONO = 'font-family:ui-monospace, Menlo, monospace; font-size:14px'
</script>

<template>
  <svg class="dg" viewBox="0 0 868 326" style="margin-top: 40px">
    <text x="330" y="30" class="dg-cap">{{ t.store }}</text>
    <text x="436" y="30" class="dg-note">{{ t.storeNote }}</text>
    <rect x="330" y="42" width="520" height="276" rx="16" class="dg-frame" />
    <IxGlyph kind="agent" :x="430" :y="132" :s="2.4" />
    <text x="430" y="188" text-anchor="middle" class="dg-b">{{ t.agent }}</text>

    <!-- 1 the customer and the ticket -->
    <DgStep :at="1">
      <IxGlyph kind="head" :x="64" :y="130" :s="1.8" :tone="now(1) ? 'violet' : 'navy'" />
      <text x="64" y="176" text-anchor="middle" class="dg-note">{{ t.customer }}</text>
      <rect x="114" y="88" width="200" :height="46 + 22 * (t.ticket.length - 1)" rx="10" class="ix-card" :style="now(1) ? { stroke: '#543edc' } : undefined" />
      <text x="132" y="114" class="dg-cap" :class="{ 'dg-violet': now(1) }">{{ t.ticket[0] }}</text>
      <text v-for="(l, i) in t.ticket.slice(1)" :key="i" x="132" :y="141 + i * 22" style="font-size:16px">{{ l }}</text>
      <DgArrow d="M320 132 H390" :tone="now(1) ? 'violet' : 'navy'" />
    </DgStep>

    <!-- 2 what the agent does for a ticket -->
    <DgStep :at="2">
      <template v-for="(st, i) in t.steps" :key="i">
        <DgSlab :x="356 + i * 164" :y="252" :w="136" :h="44" :rx="8" :tone="now(2) ? 'violet' : 'ink'" :label="st" :size="15" />
        <DgArrow v-if="i < t.steps.length - 1" :d="`M${496 + i * 164} 274 H${516 + i * 164}`" :tone="now(2) ? 'violet' : 'navy'" />
      </template>
      <DgArrow d="M430 206 V244" :tone="now(2) ? 'violet' : 'navy'" />
    </DgStep>

    <!-- 3 its one tool -->
    <DgStep :at="3">
      <DgArrow d="M470 132 H612" :tone="now(3) ? 'violet' : 'navy'" />
      <DgSlab :x="620" :y="108" :w="200" :h="48" :rx="8" :tone="now(3) ? 'violet' : 'navy'" :label="t.tool" bold />
      <text x="720" y="182" text-anchor="middle" :style="MONO" :class="{ 'dg-violet': now(3) }">{{ t.call }}</text>
      <text x="720" y="204" text-anchor="middle" class="dg-note">{{ t.returns }}</text>
    </DgStep>
  </svg>
</template>
