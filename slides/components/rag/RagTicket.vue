<!-- RAG, the ticket column of the problem slides (The generic reply, Paste it all in, One search): the customer's ticket, who wrote it, the support agent and the dashed line to its window. The geometry of the Subagents chapter's first slide (centre x 160, window from x 330; agent at y 216). Use it inside <svg class="dg" viewBox="0 0 868 340">.
  muted: all grey (a callback: the same ticket again).
  diagram: ticket: [3 lines], customer, agent. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
defineProps<{ muted?: boolean }>()
const { t } = useDg()
</script>

<template>
  <g>
    <text v-for="(l, i) in t.ticket" :key="i" x="160" :y="70 + i * 26" text-anchor="middle" class="dg-serif" :style="{ fontSize: '21px', ...(muted ? { fill: '#8a88a3' } : {}) }">{{ l }}</text>
    <text x="160" :y="82 + (t.ticket?.length ?? 2) * 26" text-anchor="middle" class="dg-note">{{ t.customer }}</text>
    <IxGlyph kind="agent" :x="160" :y="216" :s="2.6" :tone="muted ? 'grey' : 'navy'" />
    <text x="160" y="276" text-anchor="middle" :class="muted ? 'dg-note' : 'dg-b'" :style="muted ? { fontSize: '15px' } : undefined">{{ t.agent }}</text>
    <path d="M200 216 H316" class="dg-line g dash" />
  </g>
</template>
