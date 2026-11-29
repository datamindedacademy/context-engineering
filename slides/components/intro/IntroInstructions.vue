<!-- Introduction, "Instructions tell the model its job". A light reminder: one instructions block at the floor of the window, made of two rows, the system prompt and AGENTS.md; what the system prompt holds (three chips) points at its row; the AGENTS.md files drawn as what they are: one folder tree (a card), the home folder, the repo inside it, a subfolder inside that, each with its own AGENTS.md at the end of its row. A bracket groups the three files and one arrow takes them into the AGENTS.md row: the agent reads them all and joins them into one text (the notes say it). Redesigned 30 November 2026 from the approved draft.
  State 01: the window with the instructions block (its name on top, the two rows inside). Clicks: 1 the three chips and an arrow into the system prompt row (violet); 2 the folder tree, the bracket over its three files and the arrow into the AGENTS.md row (violet); 3 the whole block violet and the note under the window: read at every turn.
  diagram: window { cap }, block, rows: [system prompt, AGENTS.md], holds: [3 chips], file, levels: [home folder, repo, subfolder], every. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
const CHIP = [{ x: 420, w: 100 }, { x: 532, w: 100 }, { x: 644, w: 176 }]
const B = { x: 72, y: 210, w: 186, h: 120 }
const ROW = { sp: 286, md: 248, h: 30 }
const MONO = 'font-family: ui-monospace, Menlo, monospace'
// the folder tree: one row per level, each indented under the one before; the files in one column
const T = { x: 420, y: 40, w: 400, h: 156 }, TY = [86, 126, 166], IND = 30, FX = 664
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <DgWindow :x="60" :y="40" :w="210" :h="300" :cap="t.window.cap" />
    <DgSlab :x="B.x" :y="B.y" :w="B.w" :h="B.h" :rx="8" :tone="now(3) ? 'violet' : 'navy'" />
    <text :x="B.x + B.w / 2" :y="B.y + 25" text-anchor="middle" class="dg-b" :class="{ 'dg-violet': now(3) }" style="font-size:16px">{{ t.block }}</text>
    <DgSlab :x="B.x + 10" :y="ROW.sp" :w="B.w - 20" :h="ROW.h" :rx="5" :tone="now(1) ? 'violet' : 'paper'" :label="t.rows[0]" :size="15" />
    <DgSlab :x="B.x + 10" :y="ROW.md" :w="B.w - 20" :h="ROW.h" :rx="5" :tone="now(2) ? 'violet' : 'paper'" />
    <text :x="B.x + B.w / 2" :y="ROW.md + 20" text-anchor="middle" :style="MONO + '; font-size:15px'" :class="{ 'dg-violet': now(2) }">{{ t.rows[1] }}</text>

    <DgStep :at="1">
      <DgSlab v-for="(c, i) in CHIP" :key="i" :x="c.x" :y="ROW.sp - 5" :w="c.w" :h="40" :rx="6" :tone="now(1) ? 'violet' : 'ink'" :label="t.holds[i]" :size="16" />
      <DgArrow :d="`M412 ${ROW.sp + ROW.h / 2} H252`" :tone="now(1) ? 'violet' : 'navy'" />
    </DgStep>

    <DgStep v-slot="{ now: n }" :at="2">
      <rect :x="T.x" :y="T.y" :width="T.w" :height="T.h" rx="10" class="ix-card" :style="n ? { stroke: '#543edc' } : undefined" />
      <g v-for="(lv, i) in t.levels" :key="i">
        <path v-if="i > 0" :d="`M${T.x + 30 + (i - 1) * IND} ${TY[i - 1] + 8} V${TY[i] - 5} H${T.x + 22 + i * IND}`" class="dg-line g" style="stroke-width:1.5" />
        <text :x="T.x + 24 + i * IND" :y="TY[i]" class="dg-b" style="font-size:16px">{{ lv }}</text>
        <IxGlyph kind="doc" :x="FX" :y="TY[i] - 5" :s="0.9" :tone="n ? 'violet' : 'navy'" />
        <text :x="FX + 18" :y="TY[i]" :style="MONO + '; font-size:15px'">{{ t.file }}</text>
      </g>
      <path :d="`M${T.x - 8} ${TY[0] - 16} h-10 V${TY[2] + 8} h10`" class="dg-line" :class="{ v: n }" />
      <DgArrow :d="`M${T.x - 18} ${TY[1] - 4} H356 Q344 ${TY[1] - 4} 344 ${TY[1] + 8} V${ROW.md + ROW.h / 2} H252`" :tone="n ? 'violet' : 'navy'" />
    </DgStep>

    <DgStep :at="3">
      <text x="165" y="368" text-anchor="middle" class="dg-b dg-violet" style="font-size:17px">{{ t.every }}</text>
    </DgStep>
  </svg>
</template>
