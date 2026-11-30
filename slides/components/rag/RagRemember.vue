<!-- RAG, "What to remember about RAG". Four takeaways in four columns, in the form of the Subagents and MCP chapters (and IntroRemember), each with one small drawing. Rewritten 30 November 2026 (presenter): what RAG solves, what it brings, that you can tune it, and that the use case decides how you retrieve.
  State 01: column 1 (the training slab, grey, a plus, and your documents). Clicks: 1 to 3 one column each (2 what it brings: the documents outside, three passages with a source dot in a small window; 3 the four components as four tags; 4 two ways to retrieve, each a tag with its use case under the name). The frame, the words and the drawing are violet only in the current column; done columns turn navy.
  diagram: cols: [[lines], [lines], [lines], [lines]] (two or three lines each), training (the slab's word), docs (the label under the documents), parts: [4 component names], ways: [[name, use case], [name, use case]]. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
const cx = (i: number) => 106 + i * 218
const V = '#543edc', N = '#080635'
</script>

<template>
  <svg class="dg" viewBox="0 0 868 330">
    <DgStep v-for="(lab, i) in t.cols" :key="i" :at="i" :appear="i > 0">
      <rect :x="4 + i * 218" y="6" width="204" height="318" rx="14" class="dg-frame" :style="{ stroke: now(i) ? V : '#b4b2c6', strokeDasharray: 'none', transition: 'stroke 0.4s' }" />
      <text v-for="(l, j) in lab" :key="j" :x="cx(i)" :y="246 + j * 24" text-anchor="middle" class="dg-b" :style="{ fontSize: '16px', fill: now(i) ? V : N, transition: 'fill 0.4s' }">{{ l }}</text>
    </DgStep>

    <g transform="translate(0 16)">
      <!-- 1: what RAG solves: the training holds nothing of yours; your documents come beside it -->
      <g>
        <DgSlab :x="cx(0) - 62" :y="50" :w="124" :h="34" :rx="8" tone="paper" muted :label="t.training" :size="15" />
        <text :x="cx(0)" y="112" text-anchor="middle" class="dg-serif" :style="{ fontSize: '22px', fill: now(0) ? V : N }">+</text>
        <IxGlyph v-for="x in [-30, 0, 30]" :key="x" kind="doc" :x="cx(0) + x" :y="142" :s="1.1" :tone="now(0) ? 'violet' : 'navy'" />
        <text :x="cx(0)" y="184" text-anchor="middle" :style="{ fontSize: '15px', fontWeight: 700, fill: now(0) ? V : N }">{{ t.docs }}</text>
      </g>

      <!-- 2: what RAG brings: the documents stay outside; three passages, each with its source, enter a small window -->
      <DgStep :at="1">
        <g transform="translate(218 0)">
          <template v-for="(cy, r) in [70, 104, 138]" :key="r">
            <IxGlyph v-for="(x, c) in [34, 62]" :key="c" kind="doc" :x="x" :y="cy" :s="1" :tone="r === 1 && c === 1 ? (now(1) ? 'violet' : 'navy') : 'grey'" />
          </template>
          <DgArrow d="M80 104 C 92 104, 94 94, 110 94" :tone="now(1) ? 'violet' : 'navy'" />
          <rect x="116" y="36" width="64" height="148" rx="8" class="dg-window" />
          <g class="dg-slab"><rect x="122" y="164" width="52" height="14" rx="3" /><rect x="122" y="146" width="52" height="14" rx="3" /></g>
          <g class="dg-slab-s"><rect x="122" y="128" width="52" height="14" rx="3" /></g>
          <g :class="now(1) ? 'dg-slab-v' : 'dg-slab'"><rect v-for="y in [112, 98, 84]" :key="y" x="122" :y="y" width="52" height="11" rx="3" /></g>
          <circle v-for="y in [117.5, 103.5, 89.5]" :key="'d' + y" cx="130" :cy="y" r="2.5" style="fill:#8a88a3" />
        </g>
      </DgStep>

      <!-- 3: you can tune it: the four components -->
      <DgStep :at="2">
        <g v-for="(w, k) in t.parts" :key="k">
          <rect :x="cx(2) - 75" :y="38 + k * 38" width="150" height="30" rx="5" :style="{ fill: now(2) ? '#ece9fc' : '#e8e8f0', stroke: now(2) ? V : N, strokeWidth: 1.5 }" />
          <text :x="cx(2)" :y="58 + k * 38" text-anchor="middle" :style="{ fontSize: '15px', fontWeight: 700, fill: now(2) ? V : N }">{{ w }}</text>
        </g>
      </DgStep>

      <!-- 4: the use case decides how you retrieve: two ways side by side in one frame each -->
      <DgStep :at="3">
        <g v-for="(w, k) in t.ways" :key="k">
          <rect :x="cx(3) - 80" :y="52 + k * 66" width="160" height="50" rx="5" :style="{ fill: now(3) ? '#ece9fc' : '#e8e8f0', stroke: now(3) ? V : N, strokeWidth: 1.5 }" />
          <text :x="cx(3)" :y="73 + k * 66" text-anchor="middle" :style="{ fontSize: '15px', fontWeight: 700, fill: now(3) ? V : N }">{{ w[0] }}</text>
          <text :x="cx(3)" :y="92 + k * 66" text-anchor="middle" :style="{ fontSize: '14px', fill: '#8a88a3' }">{{ w[1] }}</text>
        </g>
      </DgStep>
    </g>
  </svg>
</template>
