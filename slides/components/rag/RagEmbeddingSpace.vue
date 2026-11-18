<!-- RAG, "The retriever searches by meaning". Draws the slide; the words come from the page's frontmatter `diagram:`.
  Clicks: 0 a text becomes an embedding (grey from click 1), 1 the chunks as points in three clusters, 2 the question lands among the passports, 3 the top-k circle.
  diagram: rule: [2], model, vector, clusters: [3], chunks: [9, in the order of POINTS below], farNote, question, topk. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, past } = useDg()
// the faint background chunks (no label)
const DUST = [[300, 140], [420, 300], [770, 140], [800, 250], [250, 250], [380, 180], [460, 340], [812, 290], [40, 232], [520, 150], [340, 340], [540, 346]]
const CAPS = [[30, 128], [30, 268], [520, 112]]
// the labelled chunks: point, then label position and anchor; t.chunks[i] is the label of POINTS[i]
const POINTS = [
  { cx: 44, cy: 166, x: 44, y: 152 }, { cx: 150, cy: 206, x: 162, y: 211 },
  { cx: 44, cy: 294, x: 56, y: 299 }, { cx: 160, cy: 322, x: 172, y: 327 }, { cx: 60, cy: 350, x: 72, y: 355 },
  { cx: 560, cy: 200, x: 570, y: 190 }, { cx: 684, cy: 240, x: 684, y: 226, a: 'middle' }, { cx: 614, cy: 294, x: 614, y: 316, a: 'middle' }, { cx: 776, cy: 318, x: 776, y: 342, a: 'middle' },
]
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <g :class="{ 'ix-done': past(0) }">
      <rect x="0" y="28" width="360" height="58" rx="8" class="ix-tag" />
      <text v-for="(l, i) in t.rule" :key="i" x="16" :y="52 + i * 22">{{ l }}</text>
      <DgArrow d="M360 57 H410" :tone="past(0) ? 'grey' : 'navy'" />
      <DgSlab :x="416" :y="35" :w="170" :h="44" :rx="8" :label="t.model" bold :tone="past(0) ? 'soft' : 'navy'" />
      <DgArrow d="M586 57 H630" :tone="past(0) ? 'grey' : 'navy'" />
      <text x="638" y="62">{{ t.vector }}</text>
    </g>
    <DgStep :at="3">
      <circle cx="620" cy="236" r="115" style="fill:none;stroke:#543edc;stroke-width:2;stroke-dasharray:7 5" />
    </DgStep>
    <DgStep :at="1">
      <path d="M10 112 V362 H818" class="dg-line g" />
      <g style="fill:#e4e3ec"><circle v-for="([cx, cy], i) in DUST" :key="i" :cx="cx" :cy="cy" r="4" /></g>
      <text v-for="(c, i) in t.clusters" :key="i" :x="CAPS[i][0]" :y="CAPS[i][1]" class="dg-cap">{{ c }}</text>
      <g style="fill:#080635"><circle v-for="(p, i) in POINTS" :key="i" :cx="p.cx" :cy="p.cy" r="6" /></g>
      <g style="paint-order:stroke;stroke:#fff;stroke-width:6px;stroke-linejoin:round">
        <text v-for="(p, i) in POINTS" :key="i" :x="p.x" :y="p.y" :text-anchor="p.a" style="font-size:14px">{{ t.chunks[i] }}</text>
      </g>
    </DgStep>
    <DgStep :at="2">
      <path d="M612 234 L54 168" class="dg-line g dash" />
      <text x="300" y="244" class="dg-note">{{ t.farNote }}</text>
      <circle cx="620" cy="236" r="8" style="fill:#543edc" />
      <text x="620" y="262" text-anchor="middle" class="dg-b dg-violet" style="font-size:15px">{{ t.question }}</text>
    </DgStep>
    <DgStep :at="3">
      <text x="738" y="160" class="dg-b dg-violet" style="font-size:17px">{{ t.topk }}</text>
    </DgStep>
  </svg>
</template>
