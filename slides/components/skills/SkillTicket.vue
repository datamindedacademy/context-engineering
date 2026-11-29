<!-- Skills, the ticket and the support agent on the left of a drawing, as in the first slide of the Subagents chapter: the ticket quoted (serif), the customer under it when given (the slides give none), the agent glyph, and a dashed line to the window. Used by "The instructions grow", "One procedure per ticket" and "A skill may not load".
  Use it inside <svg class="dg">. Props: lines (the ticket, one string per line), customer, agent (the label under the glyph), x (centre, 160), y (top of the first line, 96), to (end of the dashed line, 316; 0 for none), muted (all grey: a callback).
  diagram: none of its own; the slide component passes the words. -->
<script setup lang="ts">
withDefaults(defineProps<{ lines: string[], customer?: string, agent?: string, x?: number, y?: number, to?: number, muted?: boolean }>(), { x: 160, y: 96, to: 316 })
</script>

<template>
  <g>
    <text v-for="(l, i) in lines" :key="i" :x="x" :y="y + i * 26" text-anchor="middle" class="dg-serif" :style="{ fontSize: '21px', ...(muted ? { fill: '#8a88a3' } : {}) }">{{ l }}</text>
    <text v-if="customer" :x="x" :y="y + lines.length * 26 + 6" text-anchor="middle" class="dg-note">{{ customer }}</text>
    <IxGlyph kind="agent" :x="x" :y="y + lines.length * 26 + 72" :s="2.6" :tone="muted ? 'grey' : 'navy'" />
    <text :x="x" :y="y + lines.length * 26 + 132" text-anchor="middle" :class="muted ? 'dg-note' : 'dg-b'" :style="muted ? { fontSize: '15px' } : undefined">{{ agent }}</text>
    <path v-if="to" :d="`M${x + 40} ${y + lines.length * 26 + 72} H${to}`" class="dg-line g dash" />
  </g>
</template>
