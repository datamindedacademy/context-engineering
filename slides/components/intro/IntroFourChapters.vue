<!-- Introduction, close ("Four chapters, one window"). Draws the slide; the words come from the page's frontmatter `diagram:`.
  Left: the window before, and from click 1 the window after (the after window changes at each click). Right: one chapter row per click.
  Clicks: 1 Skills (the instructions shrink), 2 Subagents (the search results become shortlists), 3 MCP (calendar and weather come in),
  4 RAG (the travel documents become passages). The slab of the current click is violet; the ghost slabs are dashed until their click.
  diagram: before, after, stack: [8, bottom up; each [label] or [label before, label after]], chapters: [4 x { name, move, gain }]. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
const WINDOWS = [{ k: 'b', x: 0, live: false }, { k: 'a', x: 206, live: true }]
// the slabs, bottom up: y and h per click state (the before window always uses state 0), the base class, the click that lights it, ghost (dashed until then)
const GEO = [
  { k: 'i', y: [272, 304, 304, 304, 304], h: [56, 24, 24, 24, 24], base: 'dg-slab', on: 1 },
  { k: 't', y: [244, 276, 276, 276, 276], h: [24, 24, 24, 24, 24], base: 'dg-slab', on: 9 },
  { k: 'q', y: [218, 250, 250, 250, 250], h: [22, 22, 22, 22, 22], base: 'dg-slab-s', on: 9 },
  { k: 'f', y: [194, 226, 226, 226, 226], h: [20, 20, 20, 20, 20], base: 'dg-slab-s', on: 9 },
  { k: 'r1', y: [154, 186, 200, 200, 200], h: [36, 36, 22, 22, 22], base: 'dg-slab-s', on: 2 },
  { k: 'r2', y: [114, 146, 174, 174, 174], h: [36, 36, 22, 22, 22], base: 'dg-slab-s', on: 2 },
  { k: 'm', y: [86, 118, 146, 146, 146], h: [24, 24, 24, 24, 24], base: 'dg-slab-s', on: 3, ghost: true },
  { k: 'd', y: [58, 90, 118, 118, 118], h: [24, 24, 24, 24, 24], base: 'dg-slab-s', on: 4, ghost: true },
]
const stack = computed(() => GEO.map((g, i) => ({ ...g, t: t.value.stack[i] })))
const cap = (w: { live: boolean }) => (w.live ? t.value.after : t.value.before)
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <g v-for="w in WINDOWS" :key="w.k">
      <g :style="{ opacity: !w.live || clicks >= 1 ? 1 : 0, transition: 'opacity 0.4s' }">
        <text :x="w.x + 79" y="20" text-anchor="middle" class="dg-cap">{{ cap(w) }}</text>
        <rect :x="w.x" y="30" width="158" height="310" rx="12" class="dg-window" />
        <g v-for="s in stack" :key="s.k" :class="clicks === s.on ? 'dg-slab-v' : s.base">
          <rect :x="w.x + 12" width="134" rx="5" :style="Object.assign({ y: s.y[w.live ? clicks : 0] + 'px', height: s.h[w.live ? clicks : 0] + 'px', transition: 'y 0.5s, height 0.5s' }, s.ghost && (!w.live || clicks < s.on) ? { fill: '#fff', stroke: clicks === s.on ? '#543edc' : '#b4b2c6', strokeWidth: 1.5, strokeDasharray: '5 4' } : {})" />
          <text :x="w.x + 79" y="0" text-anchor="middle" :style="Object.assign({ transform: `translateY(${s.y[w.live ? clicks : 0] + s.h[w.live ? clicks : 0] / 2 + 5}px)`, fontSize: s.h[w.live ? clicks : 0] < 26 ? '14px' : '15px', transition: 'transform 0.5s' }, s.ghost && (!w.live || clicks < s.on) ? { fill: clicks === s.on ? '#543edc' : '#8a88a3' } : {})">{{ w.live && clicks >= s.on && s.t[1] ? s.t[1] : s.t[0] }}</text>
        </g>
      </g>
    </g>
    <g v-click="1"><DgArrow d="M166 185 H196" tone="grey" /></g>
    <g v-for="(r, i) in t.chapters" :key="r.name">
      <g :style="{ opacity: clicks > i ? 1 : 0, transition: 'opacity 0.4s' }">
        <text x="410" :y="62 + i * 76" class="dg-cap" :style="{ fill: clicks === i + 1 ? '#543edc' : '#8a88a3' }">{{ r.name }}</text>
        <text x="520" :y="63 + i * 76" class="dg-b" :style="{ fill: clicks === i + 1 ? '#543edc' : '#8a88a3' }">{{ r.move }}</text>
        <text x="410" :y="94 + i * 76" class="dg-serif" :style="{ fontSize: '22px', fill: clicks === i + 1 ? '#080635' : '#8a88a3' }">{{ r.gain }}</text>
        <path v-if="i < 3" :d="`M410 ${110 + i * 76} H860`" style="stroke:#e4e3ec;stroke-width:1" />
      </g>
    </g>
  </svg>
</template>
