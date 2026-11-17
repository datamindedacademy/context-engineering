<!-- The Introduction's anchor map: the context window in the middle, "more of what the task needs" coming in on the left, "less of what it doesn't" going out on the right, the sliding scale under it. One geometry everywhere; props switch what shows and what is lit. Usage in introduction/patterns.md.
  show: parts drawn, 0-3 (1 in, 2 out, 3 scale; default 3). grey: every part grey (a callback). lit: parts in violet, from 'in', 'out', 'scale', 'window'.
  corner: no text and no scale, cropped, for the goal slide. Anything between the tags is drawn inside the SVG (viewBox 868 x 380; window x 344-524, y 36-256). -->
<script setup lang="ts">
import { useId } from 'vue'
const p = withDefaults(defineProps<{ show?: number, grey?: boolean, lit?: string[], corner?: boolean }>(), { show: 3, lit: () => [] })
const V = '#543edc', N = '#080635', G = '#b4b2c6', GT = '#8a88a3'
const NATURAL: Record<string, string> = { in: N, out: N, scale: N, window: N }
// colour of a part: lit violet, else grey in a callback, else its own colour
const c = (k: string) => p.lit.includes(k) ? V : p.grey ? G : NATURAL[k]
// text stays navy unless the part is grey
const ink = (k: string) => c(k) === G ? GT : N
const fade = (on: boolean) => ({ opacity: on ? 1 : 0, transition: 'opacity 0.4s' })
const id = `ixm-${useId()}`
const SOFT = [{ y: 154, h: 22 }, { y: 112, h: 36 }, { y: 84, h: 22 }]
</script>

<template>
  <svg class="dg" :viewBox="corner ? '20 30 828 236' : '0 0 868 380'">
    <defs>
      <marker v-for="k in ['in', 'out']" :id="id + k" :key="k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" :style="{ fill: k === 'out' && c(k) === N ? G : c(k) }" /></marker>
    </defs>
    <!-- the window -->
    <text v-if="!corner" x="434" y="22" text-anchor="middle" class="dg-cap" :style="{ fill: c('window') === V ? V : ink('window') }">WHAT THE AGENT SEES</text>
    <rect x="344" y="36" width="180" height="220" rx="12" :style="{ fill: '#fff', stroke: c('window'), strokeWidth: 2 }" />
    <rect v-for="y in [216, 182]" :key="y" x="358" :y="y" width="152" height="28" rx="5" :style="{ fill: c('window') === G ? '#efeef4' : '#e8e8f0', stroke: c('window') === G ? 'none' : c('window'), strokeWidth: 1.5 }" />
    <rect v-for="s in SOFT" :key="s.y" x="358" :y="s.y" width="152" :height="s.h" rx="5" style="fill:#efeef4" />
    <!-- more of what the task needs -->
    <g :style="fade(show >= 1)">
      <g v-if="!corner"><text x="40" y="104" class="dg-serif" :style="{ fill: ink('in') }">More of what</text><text x="40" y="134" class="dg-serif" :style="{ fill: ink('in') }">the task needs</text></g>
      <IxGlyph kind="doc" :x="86" :y="192" :s="1.7" :tone="c('in') === V ? 'violet' : c('in') === G ? 'grey' : 'navy'" />
      <path d="M128 192 H330" :style="{ fill: 'none', stroke: c('in'), strokeWidth: 2 }" :marker-end="`url(#${id}in)`" />
    </g>
    <!-- less of what it doesn't -->
    <g :style="fade(show >= 2)">
      <g v-if="!corner"><text x="828" y="104" text-anchor="end" class="dg-serif" :style="{ fill: ink('out') }">Less of what</text><text x="828" y="134" text-anchor="end" class="dg-serif" :style="{ fill: ink('out') }">it doesn't</text></g>
      <path d="M538 192 H722" :style="{ fill: 'none', stroke: c('out') === N ? G : c('out'), strokeWidth: 2 }" :marker-end="`url(#${id}out)`" />
      <g :style="{ fill: '#f5f5f8', stroke: c('out') === N ? G : c('out'), strokeWidth: 1.5 }">
        <rect x="748" y="168" width="70" height="22" rx="4" transform="rotate(-8 783 179)" />
        <rect x="756" y="196" width="70" height="22" rx="4" transform="rotate(6 791 207)" />
      </g>
    </g>
    <!-- the sliding scale -->
    <g v-if="!corner" :style="fade(show >= 3)">
      <rect x="120" y="314" width="628" height="8" rx="4" :style="{ fill: c('scale') === V ? '#cacdf9' : '#e4e3ec' }" />
      <circle cx="434" cy="318" r="10" :style="{ fill: c('scale') === G ? G : V }" />
      <text x="434" y="296" text-anchor="middle" class="dg-b" :style="{ fill: c('scale') === G ? GT : V }">just enough</text>
      <text x="120" y="350" class="dg-b" :style="{ fill: ink('scale') }">too little</text>
      <text x="120" y="370" class="dg-note">it guesses</text>
      <text x="748" y="350" text-anchor="end" class="dg-b" :style="{ fill: ink('scale') }">too much</text>
      <text x="748" y="370" text-anchor="end" class="dg-note">it gets lost</text>
    </g>
    <slot />
  </svg>
</template>
