<!-- A box with a label: a part of the system, a passage, a step. Use it inside <svg class="dg">.
  tone: navy (default, the system) | violet (new, or look here now) | soft (context) | coral (danger only) | paper (white, grey outline) | ink (white, navy outline) | plain (no box, text only).
  x, y, w, h, rx (5): the box. label: one string, or one string per line. lh: line height (size + 5).
  size: font size (15). bold. muted: grey text. anchor: middle (default, centred) | start (inset by px, 12). -->
<script setup lang="ts">
import { computed } from 'vue'
const p = withDefaults(defineProps<{
  x: number, y: number, w: number, h: number, rx?: number, label?: string | string[],
  tone?: 'navy' | 'violet' | 'soft' | 'coral' | 'paper' | 'ink' | 'plain', size?: number, lh?: number, bold?: boolean, muted?: boolean,
  anchor?: 'start' | 'middle', px?: number,
}>(), { rx: 5, tone: 'navy', anchor: 'middle', px: 12 })
const CLS = { navy: 'dg-slab', violet: 'dg-slab-v', soft: 'dg-slab-s', coral: 'dg-slab-c', paper: '', ink: '', plain: '' }
const BOX = { paper: { fill: '#fff', stroke: '#b4b2c6', strokeWidth: 1.5 }, ink: { fill: '#fff', stroke: '#080635', strokeWidth: 1.5 } } as Record<string, object>
const lines = computed(() => p.label == null ? [] : Array.isArray(p.label) ? p.label : [p.label])
const size = computed(() => p.size ?? 15)
const step = computed(() => p.lh ?? size.value + 5)
const ty = (i: number) => Math.round(p.y + (p.h - (lines.value.length - 1) * step.value) / 2 + size.value * 0.35 + i * step.value)
const tx = computed(() => p.anchor === 'middle' ? p.x + p.w / 2 : p.x + p.px)
const textStyle = computed(() => ({ ...(p.size ? { fontSize: `${p.size}px` } : {}), ...(p.muted ? { fill: '#8a88a3' } : {}), transition: 'fill 0.4s' }))
</script>

<template>
  <g :class="CLS[tone]">
    <rect v-if="tone !== 'plain'" :x="x" :y="y" :width="w" :height="h" :rx="rx" :style="{ ...BOX[tone], transition: 'fill 0.4s, stroke 0.4s' }" />
    <text v-for="(l, i) in lines" :key="i" :x="tx" :y="ty(i)" :text-anchor="anchor" :class="{ 'dg-b': bold }" :style="textStyle">{{ l }}</text>
    <slot />
  </g>
</template>
