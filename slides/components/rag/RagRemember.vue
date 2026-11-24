<!-- RAG, "What to remember about RAG". Four takeaways in four columns, in the form of the Subagents and MCP chapters (and IntroRemember), each with one small drawing from the chapter.
  State 01: column 1 (the documents outside, three passages in a small window). Clicks: 1 to 3 one column each (2 the near miss: the size guide ranked 1, the right one, ranked lower, moved up; 3 the three questions: three diamonds, the third way in violet; 4 the test on closed tickets: three rows, two ticks and a cross). The frame, the words and the violet parts of a drawing are violet only in the current column; done columns turn navy. The near miss and the cross stay coral.
  diagram: cols: [[lines], [lines], [lines], [lines]] (two or three lines each), miss: [2 short labels: the near miss, the answer], ranks: [their two ranks] (optional, 1 and 2). -->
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
        <text :x="cx(1) - 74" y="87" text-anchor="middle" class="dg-serif" style="font-size:18px; fill:#c2412a">{{ t.ranks?.[0] ?? 1 }}</text>
        <text :x="cx(1) - 74" y="133" text-anchor="middle" class="dg-serif" style="font-size:18px; fill:#080635">{{ t.ranks?.[1] ?? 2 }}</text>
        <DgSlab :x="cx(1) - 58" :y="66" :w="120" :h="30" :rx="5" tone="coral" :label="t.miss[0]" :size="14" />
        <DgSlab :x="cx(1) - 58" :y="112" :w="120" :h="30" :rx="5" :tone="now(1) ? 'violet' : 'navy'" :label="t.miss[1]" :size="14" />
        <DgArrow :d="`M${cx(1) + 68} 127 C ${cx(1) + 94} 120, ${cx(1) + 94} 62, ${cx(1) + 70} 56`" :tone="now(1) ? 'violet' : 'navy'" />
      </DgStep>

      <!-- 3: three questions; the third way in is the index -->
      <DgStep :at="2">
        <template v-for="k in 3" :key="k">
          <polygon :points="`${cx(2) - 120 + k * 60},62 ${cx(2) - 100 + k * 60},82 ${cx(2) - 120 + k * 60},102 ${cx(2) - 140 + k * 60},82`" style="fill:#fff; stroke:#080635; stroke-width:1.5" />
          <DgArrow :d="`M${cx(2) - 120 + k * 60} 104 V124`" tone="grey" />
          <rect :x="cx(2) - 138 + k * 60" y="128" width="36" height="22" rx="4" :style="{ fill: k === 3 ? (now(2) ? '#ece9fc' : '#e8e8f0') : '#efeef4', stroke: k === 3 ? (now(2) ? V : N) : 'none', strokeWidth: 1.5 }" />
          <DgArrow v-if="k < 3" :d="`M${cx(2) - 98 + k * 60} 82 H${cx(2) - 82 + k * 60}`" tone="grey" />
        </template>
      </DgStep>

      <!-- 4: closed tickets as a test: two ticks and a cross -->
      <DgStep :at="3">
        <template v-for="(ok, r) in [true, true, false]" :key="r">
          <rect :x="cx(3) - 76" :y="62 + r * 34" width="96" height="20" rx="4" class="ix-tag" />
          <rect :x="cx(3) - 76" :y="62 + r * 34" width="4" height="20" class="ix-bar" :style="now(3) ? undefined : { fill: N }" />
          <path v-if="ok" :d="`M${cx(3) + 36} ${72 + r * 34} l6 6 l11 -13`" class="dg-line" :class="{ v: now(3) }" style="stroke-width:3" />
          <path v-else :d="`M${cx(3) + 37} ${66 + r * 34} l12 12 M${cx(3) + 49} ${66 + r * 34} l-12 12`" class="dg-line" style="stroke:#c2412a; stroke-width:3" />
        </template>
      </DgStep>
    </g>
  </svg>
</template>
