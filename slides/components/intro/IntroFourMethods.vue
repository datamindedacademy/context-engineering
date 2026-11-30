<!-- Introduction, "Four methods control what is in the window". The principles only: four columns, one per method, each with its name (serif), one small drawing that shows only that method, and its one line. The examples are on the next slide (IntroMethodExamples). Replaces the large one-window drawing (IntroFourMoves) in the flow since 30 November 2026: the presenter found it too bulky.
  The drawings, each on the same small context window: Select: one row of a data stack comes in (left). Write: a slab goes out to a notepad (right). Compress: two dashed outlines above one slab, with a bracket (old slabs pressed into one). Isolate: a second small window sends one slab in (right).
  State 01: column 1 (Select). Clicks: 1 to 3 one column each (Write, Compress, Isolate). The frame, the name and the method's mark are violet only in the current column; done columns turn navy.
  diagram: moves: [{ name, line: [lines] }] (four, in the order select, write, compress, isolate). -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
const cx = (i: number) => 106 + i * 218
const ink = (i: number) => (now(i) ? '#543edc' : '#080635')
const tone = (i: number) => (now(i) ? 'violet' : 'navy') as 'violet' | 'navy'
const slab = (i: number) => (now(i) ? 'dg-slab-v' : 'dg-slab')
const GREY = '#d9d8e3'
</script>

<template>
  <svg class="dg" viewBox="0 0 868 330">
    <DgStep v-for="(m, i) in t.moves" :key="i" :at="i" :appear="i > 0">
      <rect :x="4 + i * 218" y="6" width="204" height="318" rx="14" class="dg-frame" :style="{ stroke: now(i) ? '#543edc' : '#b4b2c6', strokeDasharray: 'none', transition: 'stroke 0.4s' }" />
      <text :x="cx(i)" y="52" text-anchor="middle" class="dg-serif" :style="{ fontSize: '28px', fill: ink(i), transition: 'fill 0.4s' }">{{ m.name }}</text>
      <text v-for="(l, j) in m.line" :key="j" :x="cx(i)" :y="266 + j * 24" text-anchor="middle" style="font-size: 16px">{{ l }}</text>

      <!-- the same small window in every column: two floor slabs and one earlier slab -->
      <rect :x="cx(i) - 36" y="82" width="72" height="144" rx="8" class="dg-window" />
      <g class="dg-slab"><rect :x="cx(i) - 29" y="204" width="58" height="15" rx="3" /><rect :x="cx(i) - 29" y="185" width="58" height="15" rx="3" /></g>
      <g class="dg-slab-s"><rect :x="cx(i) - 29" y="166" width="58" height="15" rx="3" /></g>

      <!-- Select: one row of the data comes in -->
      <template v-if="i === 0">
        <rect :x="cx(i) - 92" y="118" width="38" height="74" rx="5" style="fill:#efeef4; stroke:none" />
        <rect v-for="r in [0, 1, 3, 4]" :key="r" :x="cx(i) - 87" :y="126 + r * 13" width="28" height="5" rx="2.5" :style="{ fill: GREY, stroke: 'none' }" />
        <g :class="slab(i)"><rect :x="cx(i) - 89" y="149" width="32" height="10" rx="3" /></g>
        <DgArrow :d="`M${cx(i) - 50} 154 H${cx(i) - 40}`" :tone="tone(i)" />
        <g :class="slab(i)"><rect :x="cx(i) - 29" y="147" width="58" height="15" rx="3" /></g>
      </template>

      <!-- Write: a slab goes out to the notes -->
      <template v-else-if="i === 1">
        <g :class="slab(i)"><rect :x="cx(i) - 29" y="147" width="58" height="15" rx="3" /></g>
        <DgArrow :d="`M${cx(i) + 40} 154 H${cx(i) + 50}`" :tone="tone(i)" />
        <rect :x="cx(i) + 54" y="122" width="38" height="64" rx="6" :style="{ fill: '#fff', stroke: ink(i), strokeWidth: 1.5, transition: 'stroke 0.4s' }" />
        <rect v-for="r in 3" :key="r" :x="cx(i) + 60" :y="126 + r * 13" width="26" height="5" rx="2.5" :style="{ fill: now(i) ? '#cacdf9' : GREY, stroke: 'none' }" />
      </template>

      <!-- Compress: old slabs pressed into one -->
      <template v-else-if="i === 2">
        <rect v-for="y in [109, 128]" :key="y" :x="cx(i) - 29" :y="y" width="58" height="15" rx="3" style="fill:none; stroke:#b4b2c6; stroke-width:1.5; stroke-dasharray:4 4" />
        <g :class="slab(i)"><rect :x="cx(i) - 29" y="147" width="58" height="15" rx="3" /></g>
        <path :d="`M${cx(i) - 44} 109 h-8 V162 h8`" class="dg-line" :style="{ stroke: ink(i), transition: 'stroke 0.4s' }" />
        <DgArrow :d="`M${cx(i) - 64} 112 V140`" :tone="tone(i)" />
      </template>

      <!-- Isolate: a second window sends one slab in -->
      <template v-else>
        <rect :x="cx(i) + 54" y="112" width="38" height="84" rx="6" class="dg-window" />
        <g class="dg-slab-s"><rect v-for="r in 4" :key="r" :x="cx(i) + 59" :y="106 + r * 13" width="28" height="9" rx="2" /></g>
        <g :class="slab(i)"><rect :x="cx(i) + 59" y="176" width="28" height="12" rx="2" /></g>
        <DgArrow :d="`M${cx(i) + 50} 154 H${cx(i) + 40}`" :tone="tone(i)" />
        <g :class="slab(i)"><rect :x="cx(i) - 29" y="147" width="58" height="15" rx="3" /></g>
      </template>
    </DgStep>
  </svg>
</template>
