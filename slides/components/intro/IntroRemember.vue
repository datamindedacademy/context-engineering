<!-- Introduction, "What to remember about context engineering". Four takeaways in four columns, in the form of the Subagents and MCP chapters, each with one small drawing from the chapter.
  State 01: column 1 (the model rereads its whole window). Clicks: 1 to 3 one column each (2 more to read, worse answers: the falling line; 3 keep only what the step needs: a small window with one violet slab and the case notes beside it; 4 do in code what needs no model: code, and only its output in the window). The frame, the words and the violet parts of the drawing are violet only in the current column; done columns turn navy.
  diagram: cols: [[lines], [lines], [lines], [lines]] (two or three lines each), code. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
const cx = (i: number) => 106 + i * 218
// the scores of the line chart on the slide "Quality drops as the window fills", as a shape only
const SCORES = [97.3, 91.4, 97.2, 90.5, 86.0, 79.3, 57.5, 36.6]
const line = (x0: number) => 'M' + SCORES.map((v, i) => `${x0 - 60 + i * 120 / 7} ${176 - v * 1.2}`).join(' L')
</script>

<template>
  <svg class="dg" viewBox="0 0 868 330">
    <DgStep v-for="(lab, i) in t.cols" :key="i" :at="i" :appear="i > 0">
      <rect :x="4 + i * 218" y="6" width="204" height="318" rx="14" class="dg-frame" :style="{ stroke: now(i) ? '#543edc' : '#b4b2c6', strokeDasharray: 'none', transition: 'stroke 0.4s' }" />
      <text v-for="(l, j) in lab" :key="j" :x="cx(i)" :y="246 + j * 24" text-anchor="middle" class="dg-b" :style="{ fontSize: '16px', fill: now(i) ? '#543edc' : '#080635', transition: 'fill 0.4s' }">{{ l }}</text>
    </DgStep>

    <!-- the drawings, 16 lower than the cards' old top; violet only while their column is the current one -->
    <g transform="translate(0 16)">
    <!-- 1: the window, reread every turn -->
    <g>
      <rect x="70" y="36" width="64" height="148" rx="8" class="dg-window" />
      <g class="dg-slab"><rect x="76" y="164" width="52" height="14" rx="3" /><rect x="76" y="146" width="52" height="14" rx="3" /></g>
      <g class="dg-slab-s"><rect x="76" y="128" width="52" height="14" rx="3" /><rect x="76" y="96" width="52" height="28" rx="3" /><rect x="76" y="64" width="52" height="28" rx="3" /></g>
      <DgArrow d="M146 178 C 172 160, 172 84, 146 66" :tone="now(0) ? 'violet' : 'navy'" />
    </g>

    <!-- 2: more to read, worse answers -->
    <DgStep :at="1">
      <path :d="`M${cx(1) - 70} 44 V184 H${cx(1) + 70}`" class="dg-line g" />
      <DgArrow :d="line(cx(1))" :tone="now(1) ? 'violet' : 'navy'" :head="false" :width="3" />
    </DgStep>

    <!-- 3: keep only what the step needs, the rest in the case notes -->
    <DgStep :at="2">
      <rect :x="cx(2) - 62" y="36" width="64" height="148" rx="8" class="dg-window" />
      <g class="dg-slab"><rect :x="cx(2) - 56" y="164" width="52" height="14" rx="3" /><rect :x="cx(2) - 56" y="146" width="52" height="14" rx="3" /></g>
      <g class="dg-slab-s"><rect :x="cx(2) - 56" y="128" width="52" height="14" rx="3" /></g>
      <g :class="now(2) ? 'dg-slab-v' : 'dg-slab-s'"><rect :x="cx(2) - 56" y="110" width="52" height="14" rx="3" /></g>
      <IxGlyph kind="doc" :x="cx(2) + 46" :y="80" :s="1.4" />
      <DgArrow :d="`M${cx(2) + 46} 104 C ${cx(2) + 46} 116, ${cx(2) + 24} 117, ${cx(2) + 8} 117`" :tone="now(2) ? 'violet' : 'navy'" dash />
    </DgStep>

    <!-- 4: do in code what needs no model -->
    <DgStep :at="3">
      <DgSlab :x="cx(3) - 78" :y="94" :w="64" :h="40" :rx="8" tone="navy" :label="t.code" bold :size="14" />
      <DgArrow :d="`M${cx(3) - 12} 114 H${cx(3) + 10}`" :tone="now(3) ? 'violet' : 'navy'" />
      <rect :x="cx(3) + 14" y="36" width="64" height="148" rx="8" class="dg-window" />
      <g class="dg-slab"><rect :x="cx(3) + 20" y="164" width="52" height="14" rx="3" /><rect :x="cx(3) + 20" y="146" width="52" height="14" rx="3" /></g>
      <g class="dg-slab-s"><rect :x="cx(3) + 20" y="128" width="52" height="14" rx="3" /></g>
      <g :class="now(3) ? 'dg-slab-v' : 'dg-slab-s'"><rect :x="cx(3) + 20" y="110" width="52" height="14" rx="3" /></g>
    </DgStep>
    </g>
  </svg>
</template>
