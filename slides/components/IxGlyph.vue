<!-- One character or object in an Introduction drawing. Use it inside any <svg class="dg">; never redraw these shapes.
  kind: agent (the model or an agent: rounded square with a four-point spark, a component, not a face), head (a person), doc (a file: folded corner, three lines).
  x, y: centre. s: scale (1 = about 24 wide). tone: navy (default, the system) | violet (look here now) | grey (context or done). -->
<script setup lang="ts">
const p = withDefaults(defineProps<{ kind: 'agent' | 'head' | 'doc', x?: number, y?: number, s?: number, tone?: 'navy' | 'violet' | 'grey' }>(), { x: 0, y: 0, s: 1, tone: 'navy' })
const C = { navy: '#080635', violet: '#543edc', grey: '#b4b2c6' }
const L = { navy: '#cfd0e3', violet: '#cacdf9', grey: '#e4e3ec' }
</script>

<template>
  <g :transform="`translate(${x} ${y}) scale(${s})`" style="transition: all 0.3s">
    <g v-if="kind === 'agent'"><rect x="-12" y="-12" width="24" height="24" rx="6" :style="{ fill: C[p.tone] }" /><path d="M0 -7.5 C0.9 -2.4 2.4 -0.9 7.5 0 C2.4 0.9 0.9 2.4 0 7.5 C-0.9 2.4 -2.4 0.9 -7.5 0 C-2.4 -0.9 -0.9 -2.4 0 -7.5 Z" style="fill:#fff" /></g>
    <g v-else-if="kind === 'head'" :style="{ fill: C[p.tone] }"><circle cx="0" cy="-8" r="6" /><path d="M-12 12 C-12 3 -6 -1 0 -1 C6 -1 12 3 12 12 Z" /></g>
    <g v-else>
      <path d="M-10 -13 H4 L10 -7 V13 H-10 Z" :style="{ fill: '#fff', stroke: C[p.tone], strokeWidth: 2 / s, strokeLinejoin: 'round' }" />
      <path d="M4 -13 V-7 H10" :style="{ fill: 'none', stroke: C[p.tone], strokeWidth: 2 / s, strokeLinejoin: 'round' }" />
      <rect v-for="(w, i) in [12, 9, 11]" :key="i" x="-6" :y="-2 + i * 4.5" :width="w" height="2.2" rx="1.1" :style="{ fill: L[p.tone] }" />
    </g>
  </g>
</template>
