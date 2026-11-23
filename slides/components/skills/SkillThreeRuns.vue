<!-- Skills, "Left out or typed in". The broken-headphones ticket and the support agent on the left; the same ticket run three times, three ways of handling it, on the right; then the procedure typed into the request by hand.
  State 01: the ticket and the agent. Clicks: 1 to 3 one run each (a card with what the run did and why it is wrong, a dashed line from the agent; grey once the next click passes), 4 the typed-in card (each colleague types the procedure from memory).
  diagram: ticket: [3 lines], customer, agent, runs: [{ cap, main, note }] (three), typed: { cap, main, note }. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t } = useDg()
const X = 380, W = 462, H = 66, Y = [10, 92, 174], TY = 272
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <SkillTicket :lines="t.ticket" :customer="t.customer" :agent="t.agent" :to="0" />

    <DgStep v-for="(r, i) in t.runs" :key="i" v-slot="{ now }" :at="i + 1" after="done">
      <path :d="`M204 246 H292 C 340 246, 324 ${Y[i] + H / 2}, ${X - 8} ${Y[i] + H / 2}`" class="dg-line g dash" />
      <rect :x="X" :y="Y[i]" :width="W" :height="H" rx="6" class="ix-tag" />
      <rect :x="X" :y="Y[i]" width="4" :height="H" class="ix-bar" />
      <text :x="X + 20" :y="Y[i] + 29" class="dg-cap" :class="{ 'dg-violet': now }">{{ r.cap }}</text>
      <text :x="X + 92" :y="Y[i] + 29" class="dg-b" style="font-size:17px">{{ r.main }}</text>
      <text :x="X + 92" :y="Y[i] + 51" class="dg-note">{{ r.note }}</text>
    </DgStep>

    <DgStep :at="4">
      <rect :x="X" :y="TY" :width="W" :height="H" rx="6" class="ix-tag" />
      <rect :x="X" :y="TY" width="4" :height="H" class="ix-bar" />
      <text :x="X + 20" :y="TY + 29" class="dg-cap dg-violet">{{ t.typed.cap }}</text>
      <text :x="X + 112" :y="TY + 29" class="dg-b" style="font-size:17px">{{ t.typed.main }}</text>
      <text :x="X + 112" :y="TY + 51" class="dg-note">{{ t.typed.note }}</text>
    </DgStep>
  </svg>
</template>
