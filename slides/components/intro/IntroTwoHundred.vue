<!-- Introduction, "200 options, three needed". Draws the slide; the words come from the page's frontmatter `diagram:`.
  Clicks: 0 the flight search result, zoomed out of the window stack (its slab outlined violet); 1 the three options worth comparing (violet, grey once said);
  2 the rest, reread on every turn (grey once said); 3 the hotel search result (its slab outlined violet).
  diagram: stack: [7, bottom up], flights { cap, tool, note }, three, rest, restNote, hotels { cap, tool, note }.
  The stack is drawn here in plain SVG at 13px, not with IntroStack: DgSlab at 13px puts each label 1 px lower than this slide. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
// the window stack, bottom up: top, height, text baseline
const STACK = [{ y: 310, h: 24, ty: 326 }, { y: 282, h: 24, ty: 298 }, { y: 256, h: 22, ty: 271 }, { y: 234, h: 18, ty: 247 }, { y: 194, h: 36, ty: 216 }, { y: 172, h: 18, ty: 185 }, { y: 102, h: 66, ty: 139 }]
// outline of the two search-result slabs: violet while that result is the one to look at
const outline = (i: number) => (i === 4 ? { stroke: clicks.value === 0 ? '#543edc' : '#b4b2c6', strokeWidth: 2 } : i === 6 ? { stroke: clicks.value === 3 ? '#543edc' : 'none', strokeWidth: 2 } : undefined)
// the 20 option rows of a result card: rows 3, 6 and 8 are the three worth comparing (flights only); the last four fade out
const FADE: Record<number, number> = { 17: 0.8, 18: 0.6, 19: 0.4, 20: 0.2 }
const rowStyle = (i: number, pick: boolean) => (pick && [3, 6, 8].includes(i) ? { fill: clicks.value >= 1 ? '#543edc' : '#e4e3ec', transition: 'fill 0.4s' } : FADE[i] ? { opacity: FADE[i] } : undefined)
const grey = (b: boolean) => (b ? '#8a88a3' : '#543edc')
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <g class="dg-slab-s" style="font-size:13px">
      <template v-for="(r, i) in STACK" :key="i">
        <rect x="16" :y="r.y" width="120" :height="r.h" rx="5" :style="outline(i)" /><text x="76" :y="r.ty" text-anchor="middle" style="font-size:13px">{{ t.stack[i] }}</text>
      </template>
    </g>
    <path d="M138 194 L176 58 M138 230 L176 324" class="dg-line g" />
    <text x="176" y="28" class="dg-cap">{{ t.flights.cap }}</text>
    <text x="176" y="48" class="dg-b">{{ t.flights.tool }}</text>
    <rect x="176" y="58" width="190" height="266" rx="8" class="ix-card" />
    <g style="fill:#e4e3ec">
      <g v-for="i in 20" :key="i" :style="rowStyle(i, true)"><rect x="188" :y="57.5 + i * 12.5" width="110" height="6" rx="3" /><rect x="316" :y="57.5 + i * 12.5" width="38" height="6" rx="3" /></g>
    </g>
    <text x="271" y="348" text-anchor="middle" class="dg-note">{{ t.flights.note }}</text>

    <DgStep :at="1">
      <g class="dg-line" :class="clicks > 1 ? 'g' : 'v'" style="stroke-width:1.5"><path d="M358 98 L392 132" /> <path d="M358 135.5 L392 132" /> <path d="M358 160.5 L392 132" /></g>
      <text x="400" y="137" class="dg-b" :style="{ fontSize: '17px', fill: grey(clicks > 1) }">{{ t.three }}</text>
    </DgStep>

    <DgStep :at="2">
      <path d="M374 170 h8 V314 h-8" class="dg-line g" />
      <text x="400" y="238" class="dg-b" :style="{ fontSize: '17px', fill: grey(clicks > 2) }">{{ t.rest }}</text>
      <text x="400" y="260" class="dg-note">{{ t.restNote }}</text>
    </DgStep>

    <DgStep :at="3">
      <text x="640" y="28" class="dg-cap">{{ t.hotels.cap }}</text>
      <text x="640" y="48" class="dg-b">{{ t.hotels.tool }}</text>
      <rect x="640" y="58" width="190" height="266" rx="8" class="ix-card" />
      <g style="fill:#e4e3ec">
        <g v-for="i in 20" :key="i" :style="rowStyle(i, false)"><rect x="652" :y="57.5 + i * 12.5" width="110" height="6" rx="3" /><rect x="780" :y="57.5 + i * 12.5" width="38" height="6" rx="3" /></g>
      </g>
      <text x="735" y="352" text-anchor="middle" class="dg-b dg-violet">{{ t.hotels.note }}</text>
    </DgStep>
  </svg>
</template>
