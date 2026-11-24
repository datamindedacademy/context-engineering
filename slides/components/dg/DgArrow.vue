<!-- A line, with an arrowhead by default. Use it inside <svg class="dg">; never hand-write <marker> defs.
  d: the SVG path. tone: navy (default, the system) | violet (look here now) | grey (context or done).
  dash: dashed. width: stroke width (default 2; the head scales with it). head: false for a plain line. -->
<script setup lang="ts">
import { useId } from 'vue'
import { INK, type Tone } from '../../composables/useDg'
withDefaults(defineProps<{ d: string, tone?: Tone, dash?: boolean, width?: number, head?: boolean }>(), { tone: 'navy', width: 2, head: true })
const id = `dga-${useId()}`
</script>

<template>
  <g>
    <defs v-if="head">
      <marker :id="id" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" :style="{ fill: INK[tone] }" /></marker>
    </defs>
    <path :d="d" class="dg-line" :class="{ v: tone === 'violet', g: tone === 'grey', dash }" :style="width !== 2 ? { strokeWidth: width } : undefined" :marker-end="head ? `url(#${id})` : undefined" />
  </g>
</template>
