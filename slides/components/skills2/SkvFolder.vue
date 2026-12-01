<!-- Skills (draft v2): a folder: a skill on disk. Use it inside <svg class="dg">.
  x, y, w, h: the box, tab included. tone: navy (default) | violet (look here now) | grey (context). label: one line inside, monospace. size: its font size (15). -->
<script setup lang="ts">
import { computed } from 'vue'
const p = withDefaults(defineProps<{ x: number, y: number, w: number, h: number, tone?: 'navy' | 'violet' | 'grey', label?: string, size?: number }>(), { tone: 'navy', size: 15 })
const C = { navy: '#080635', violet: '#543edc', grey: '#b4b2c6' }
const F = { navy: '#e8e8f0', violet: '#ece9fc', grey: '#f3f3f7' }
const d = computed(() => {
  const tw = Math.round(p.w * 0.3)
  return `M${p.x} ${p.y + 5} a5 5 0 0 1 5 -5 h${tw} l7 8 h${p.w - tw - 17} a5 5 0 0 1 5 5 v${p.h - 18} a5 5 0 0 1 -5 5 h${-(p.w - 10)} a5 5 0 0 1 -5 -5 z`
})
</script>

<template>
  <g>
    <path :d="d" :style="{ fill: F[tone], stroke: C[tone], strokeWidth: 1.5, strokeLinejoin: 'round', transition: 'fill 0.4s, stroke 0.4s' }" />
    <text v-if="label" :x="x + w / 2" :y="Math.round(y + 8 + (h - 8) / 2 + size * 0.35)" text-anchor="middle" class="dg-b"
      :style="{ fontSize: `${size}px`, fontFamily: 'ui-monospace, Menlo, monospace', fill: tone === 'grey' ? '#8a88a3' : C[tone], transition: 'fill 0.4s' }">{{ label }}</text>
    <slot />
  </g>
</template>
