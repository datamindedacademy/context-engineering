<!-- Skills (draft v2): a file as a small page: a frame and a few lines (a heading bar, then grey lines). Use it inside <svg class="dg">.
  x, y, w, h: the frame. tone: navy (default) | violet (look here now) | grey (context). lines: how many lines to draw (0 for an empty page; put your own content in the slot).
  code: draw the lines as code (indented bars). -->
<script setup lang="ts">
const p = withDefaults(defineProps<{ x: number, y: number, w: number, h: number, tone?: 'navy' | 'violet' | 'grey', lines?: number, code?: boolean }>(), { tone: 'navy', lines: 0 })
const C = { navy: '#080635', violet: '#543edc', grey: '#b4b2c6' }
const F = { navy: '#fff', violet: '#ece9fc', grey: '#fff' }
const IND = [0, 10, 10, 0, 10, 20, 10, 0]
const head = (k: number) => !p.code && k % 3 === 0
const lw = (k: number) => p.code ? [0.5, 0.62, 0.4, 0.55, 0.5, 0.36, 0.48, 0.3][k % 8] * p.w : head(k) ? p.w * 0.42 : (k % 3 === 1 ? p.w - 20 : p.w - 30)
</script>

<template>
  <g>
    <rect :x="x" :y="y" :width="w" :height="h" rx="5" :style="{ fill: F[tone], stroke: C[tone], strokeWidth: 1.5, transition: 'fill 0.4s, stroke 0.4s' }" />
    <rect v-for="k in lines" :key="k" :x="x + 9 + (code ? IND[(k - 1) % 8] : 0)" :y="y + 10 + (k - 1) * 9" :width="lw(k - 1)" :height="head(k - 1) ? 5 : 4" rx="2"
      :style="{ fill: head(k - 1) ? (tone === 'grey' ? '#b4b2c6' : C[tone]) : '#b4b2c6', transition: 'fill 0.4s' }" />
    <slot />
  </g>
</template>
