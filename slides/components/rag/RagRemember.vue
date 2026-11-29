<!-- RAG, "What to remember about RAG". Four takeaways in four columns, in the form of the Subagents and MCP chapters (and IntroRemember), each with one small drawing from the chapter. Since the polish of 29 November 2026 the drawings of columns 2 to 4 are larger (tags 34 high, 15px) and level with column 1's window.
  State 01: column 1 (the documents outside, three passages in a small window). Clicks: 1 to 3 one column each (2 the near miss: the size guide ranked above the right one, which moved up; 3 the old page: the archived page struck through and grey, the current page under it violet ("Refining"); 4 the ways in: three small tags, the instructions and plain search grey, the index violet ("When to use RAG, or not")). The frame, the words and the violet parts of a drawing are violet only in the current column; done columns turn navy. The near miss stays coral. Since 27 November 2026 no column names the test or draws the three questions flowchart (both left the flow).
  diagram: cols: [[lines], [lines], [lines], [lines]] (two or three lines each), miss: [2 short labels: the near miss, the answer], ranks: [their two ranks, written as ranks: 2nd, 8th] (optional, 1 and 2), old: [2 short labels: the archived page, the current one], ways: [3 short labels, the index last]. -->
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
      <!-- 1: the documents stay outside; three passages, each with its source, enter a small window -->
      <g>
        <template v-for="(cy, r) in [70, 104, 138]" :key="r">
          <IxGlyph v-for="(x, c) in [34, 62]" :key="c" kind="doc" :x="x" :y="cy" :s="1" :tone="r === 1 && c === 1 ? (now(0) ? 'violet' : 'navy') : 'grey'" />
        </template>
        <DgArrow d="M80 104 C 92 104, 94 94, 110 94" :tone="now(0) ? 'violet' : 'navy'" />
        <rect x="116" y="36" width="64" height="148" rx="8" class="dg-window" />
        <g class="dg-slab"><rect x="122" y="164" width="52" height="14" rx="3" /><rect x="122" y="146" width="52" height="14" rx="3" /></g>
        <g class="dg-slab-s"><rect x="122" y="128" width="52" height="14" rx="3" /></g>
        <g :class="now(0) ? 'dg-slab-v' : 'dg-slab'"><rect v-for="y in [112, 98, 84]" :key="y" x="122" :y="y" width="52" height="11" rx="3" /></g>
        <circle v-for="y in [117.5, 103.5, 89.5]" :key="'d' + y" cx="130" :cy="y" r="2.5" style="fill:#8a88a3" />
      </g>

      <!-- 2: the near miss ranked first; the right chunk moved up -->
      <DgStep :at="1">
        <text :x="cx(1) - 66" y="95" text-anchor="end" class="dg-serif" style="font-size:19px; fill:#c2412a">{{ t.ranks?.[0] ?? 1 }}</text>
        <text :x="cx(1) - 66" y="143" text-anchor="end" class="dg-serif" style="font-size:19px; fill:#080635">{{ t.ranks?.[1] ?? 2 }}</text>
        <DgSlab :x="cx(1) - 58" :y="72" :w="124" :h="34" :rx="5" tone="coral" :label="t.miss[0]" :size="15" />
        <DgSlab :x="cx(1) - 58" :y="120" :w="124" :h="34" :rx="5" :tone="now(1) ? 'violet' : 'navy'" :label="t.miss[1]" :size="15" />
        <DgArrow :d="`M${cx(1) + 72} 137 C ${cx(1) + 96} 130, ${cx(1) + 96} 68, ${cx(1) + 74} 62`" :tone="now(1) ? 'violet' : 'navy'" />
      </DgStep>

      <!-- 3: the old page struck out by a filter; the current page stays -->
      <DgStep :at="2">
        <DgSlab :x="cx(2) - 75" :y="72" :w="150" :h="34" :rx="5" tone="paper" muted :label="t.old?.[0]" :size="15" />
        <path :d="`M${cx(2) - 66} 89 H${cx(2) + 66}`" class="dg-line" style="stroke:#c2412a; stroke-width:1.5" />
        <DgSlab :x="cx(2) - 75" :y="120" :w="150" :h="34" :rx="5" :tone="now(2) ? 'violet' : 'navy'" :label="t.old?.[1]" :size="15" />
      </DgStep>

      <!-- 4: three ways in; the index is the last -->
      <DgStep :at="3">
        <g v-for="(w, k) in t.ways" :key="k">
          <rect :x="cx(3) - 75" :y="52 + k * 42" width="150" height="32" rx="5" :style="k === 2 ? { fill: now(3) ? '#ece9fc' : '#e8e8f0', stroke: now(3) ? V : N, strokeWidth: 1.5 } : { fill: '#efeef4', stroke: 'none' }" />
          <text :x="cx(3)" :y="73 + k * 42" text-anchor="middle" :style="{ fontSize: '15px', fontWeight: k === 2 ? 700 : 400, fill: k === 2 ? (now(3) ? V : N) : '#8a88a3' }">{{ w }}</text>
        </g>
      </DgStep>
    </g>
  </svg>
</template>
