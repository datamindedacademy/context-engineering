<!-- A pale tag with a bar on the left: a request, a rule, a property, a tool. Use it inside <svg class="dg">.
  Inside a group with class ix-done (DgStep after="done"), its text and bar turn grey.
  x, y, w, h, rx (5): the box. lines: one string, or one string per line. size: font size (15). lh: line height (size + 6).
  px: text inset from x (16). bold: true by default. serif: El Messiri. hi: text violet.
  bar: violet (default) | navy | false (no bar). -->
<script setup lang="ts">
import { computed } from 'vue'
const p = withDefaults(defineProps<{
  x: number, y: number, w: number, h: number, rx?: number, lines: string | string[],
  size?: number, lh?: number, px?: number, bold?: boolean, serif?: boolean, hi?: boolean, bar?: 'violet' | 'navy' | false,
}>(), { rx: 5, px: 16, bold: true, bar: 'violet' })
const ls = computed(() => Array.isArray(p.lines) ? p.lines : [p.lines])
const size = computed(() => p.size ?? 15)
const step = computed(() => p.lh ?? size.value + 6)
const ty = (i: number) => Math.round(p.y + (p.h - (ls.value.length - 1) * step.value) / 2 + size.value * 0.35 + i * step.value)
const textStyle = computed(() => ({ ...(p.size ? { fontSize: `${p.size}px` } : {}), ...(p.hi ? { fill: '#543edc' } : {}), transition: 'fill 0.4s' }))
</script>

<template>
  <g>
    <rect :x="x" :y="y" :width="w" :height="h" :rx="rx" class="ix-tag" />
    <rect v-if="bar" :x="x" :y="y" width="4" :height="h" class="ix-bar" :style="bar === 'navy' ? { fill: '#080635' } : undefined" />
    <text v-for="(l, i) in ls" :key="i" :x="x + px" :y="ty(i)" :class="{ 'dg-b': bold, 'dg-serif': serif }" :style="textStyle">{{ l }}</text>
  </g>
</template>
