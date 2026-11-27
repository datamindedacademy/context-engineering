<!-- Introduction, "Instructions tell the model its job". A light reminder: one instructions block at the floor of the window, made of two rows, the system prompt and AGENTS.md; what the system prompt holds and where the AGENTS.md files live point at their rows; the whole block is read at every turn.
  State 01: the window with the instructions block (its name on top, the two rows inside). Clicks: 1 what the system prompt holds: three chips (role, rules, tone and format) and an arrow into the system prompt row (violet); 2 the AGENTS.md files: three file cards (home folder, repo, subfolder, each with what it covers) and an arrow into the AGENTS.md row (violet); 3 the whole block violet and the note under the window: read at every turn.
  diagram: window { cap }, block (the block's name), rows: [system prompt, AGENTS.md], holds: [3 chips], file (the file name), levels: [[level, what it covers] x3], every. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
const CHIP = [{ x: 420, w: 100 }, { x: 532, w: 100 }, { x: 644, w: 176 }]
const FILE_X = [420, 560, 700]
// the instructions block and its two rows (bottom: system prompt, top: AGENTS.md)
const B = { x: 72, y: 210, w: 186, h: 120 }
const ROW = { sp: 286, md: 248, h: 30 }
const MONO = 'font-family: ui-monospace, Menlo, monospace'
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

    <DgStep :at="2">
      <g v-for="(x, i) in FILE_X" :key="i">
        <rect :x="x" y="62" width="120" height="84" rx="8" class="ix-card" :style="now(2) ? { stroke: '#543edc' } : undefined" />
        <IxGlyph kind="doc" :x="x + 60" :y="90" :s="1" :tone="now(2) ? 'violet' : 'navy'" />
        <text :x="x + 60" y="130" text-anchor="middle" :style="MONO + '; font-size:14px'">{{ t.file }}</text>
        <text :x="x + 60" y="170" text-anchor="middle" class="dg-b" style="font-size:16px">{{ t.levels[i][0] }}</text>
        <text :x="x + 60" y="192" text-anchor="middle" class="dg-note">{{ t.levels[i][1] }}</text>
      </g>
      <DgArrow :d="`M412 104 H360 Q344 104 344 120 V${ROW.md + ROW.h / 2} H252`" :tone="now(2) ? 'violet' : 'navy'" />
    </DgStep>

    <DgStep :at="3">
      <text x="165" y="368" text-anchor="middle" class="dg-b dg-violet" style="font-size:17px">{{ t.every }}</text>
    </DgStep>
  </svg>
</template>
