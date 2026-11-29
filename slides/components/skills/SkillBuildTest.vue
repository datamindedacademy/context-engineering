<!-- Skills, "Test with another agent". Not used since 27 November 2026: the slide was deleted; the component stays. Build a skill with one agent, test it with another. Top row: your own tickets (a stack) and how you handled them go to one agent, which helps you write SKILL.md. Bottom row: a second, fresh agent gets only the skill and one ticket; the steps it takes on the right; where it guesses, a violet arrow goes back to SKILL.md: fix that line and run again.
  State 01: the stack of your own tickets with its label. Clicks: 1 the first agent, its arrows and SKILL.md (violet at this click, navy after), 2 the fresh agent, the arrows from SKILL.md and from the tickets ("one ticket"), and the steps it follows (each with a check), 3 the step where it guesses (violet question mark), the arrow back to SKILL.md and the fix lines. The checked steps turn grey once the next click passes.
  diagram: front (the text on the front ticket), own: [2 lines], build: [2 lines] (the first agent), skill (the file name), test: [2 lines] (the fresh agent), one (the label on the ticket arrow), steps: [three; the last is the guess], guess: [3 lines]. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t } = useDg()
// the first agent (top row), SKILL.md, the fresh agent (bottom row), the step rows on the right
const A1 = { x: 350, y: 62 }, SK = { x: 454, y: 24, w: 140, h: 80 }, A2 = { x: 524, y: 252 }
const RX = 600, RW = 220, RH = 36, ROW = [196, 238, 280]
const ok = (y: number) => `M${RX + RW + 12} ${y + 18} l5 5 l9 -10`
const MONO = { fontFamily: 'ui-monospace, Menlo, monospace' }
</script>

<template>
  <svg class="dg" viewBox="0 0 868 350">
    <g v-for="k in 3" :key="k">
      <rect :x="30 + k * 10" :y="20 + k * 10" width="196" height="46" rx="6" class="ix-card" />
    </g>
    <text x="74" y="79" class="dg-serif" style="font-size:15px">{{ t.front }}</text>
    <text x="148" y="134" text-anchor="middle" class="dg-b" style="font-size:16px">{{ t.own[0] }}</text>
    <text x="148" y="154" text-anchor="middle" class="dg-note">{{ t.own[1] }}</text>

    <DgStep v-slot="{ now: n }" :at="1">
      <DgArrow :d="`M264 ${A1.y} H${A1.x - 34}`" :tone="n ? 'violet' : 'navy'" />
      <IxGlyph kind="agent" :x="A1.x" :y="A1.y" :s="1.9" :tone="n ? 'violet' : 'navy'" />
      <text :x="A1.x" y="122" text-anchor="middle" class="dg-b" :class="{ 'dg-violet': n }" style="font-size:16px">{{ t.build[0] }}</text>
      <text :x="A1.x" y="142" text-anchor="middle" class="dg-note">{{ t.build[1] }}</text>
      <DgArrow :d="`M${A1.x + 34} ${A1.y} H${SK.x - 8}`" :tone="n ? 'violet' : 'navy'" />
      <rect :x="SK.x" :y="SK.y" :width="SK.w" :height="SK.h" rx="6" class="ix-card" :style="n ? { stroke: '#543edc' } : undefined" />
      <text :x="SK.x + 16" :y="SK.y + 28" class="dg-b" :class="{ 'dg-violet': n }" :style="{ ...MONO, fontSize: '15px' }">{{ t.skill }}</text>
      <rect v-for="r in 3" :key="r" :x="SK.x + 16" :y="SK.y + 32 + r * 11" :width="[96, 108, 72][r - 1]" height="5" rx="2.5" style="fill:#d9d8e3" />
    </DgStep>

    <DgStep v-slot="{ now: n, past }" :at="2">
      <DgArrow :d="`M${A2.x} ${SK.y + SK.h + 6} V${A2.y - 36}`" :tone="n ? 'violet' : 'navy'" />
      <DgArrow :d="`M148 166 V${A2.y} H${A2.x - 40}`" tone="grey" dash />
      <text x="300" :y="A2.y - 10" text-anchor="middle" class="dg-note">{{ t.one }}</text>
      <IxGlyph kind="agent" :x="A2.x" :y="A2.y" :s="1.9" :tone="n ? 'violet' : 'navy'" />
      <text :x="A2.x" y="310" text-anchor="middle" class="dg-b" :class="{ 'dg-violet': n }" style="font-size:16px">{{ t.test[0] }}</text>
      <text :x="A2.x" y="330" text-anchor="middle" class="dg-note">{{ t.test[1] }}</text>
      <path :d="`M${A2.x + 34} ${A2.y} H${RX - 8}`" class="dg-line g" style="stroke-width:1.5" />
      <g v-for="(st, i) in t.steps.slice(0, 2)" :key="i" :class="{ 'ix-done': past }">
        <DgTag :x="RX" :y="ROW[i]" :w="RW" :h="RH" :lines="st" :size="15" :bold="false" bar="navy" />
        <path :d="ok(ROW[i])" class="dg-line" :class="past ? 'g' : ''" style="stroke-width:2.5" />
      </g>
    </DgStep>

    <DgStep :at="3">
      <DgTag :x="RX" :y="ROW[2]" :w="RW" :h="RH" :lines="t.steps[2]" :size="15" hi />
      <circle :cx="RX + RW + 21" :cy="ROW[2] + 18" r="12" style="fill:#543edc" />
      <text :x="RX + RW + 21" :y="ROW[2] + 23" text-anchor="middle" style="fill:#fff; font-weight:700; font-size:15px">?</text>
      <DgArrow :d="`M${RX + RW + 33} ${ROW[2] + 18} H${RX + RW + 40} V${SK.y + SK.h / 2} H${SK.x + SK.w + 8}`" tone="violet" />
      <text x="618" y="94" class="dg-b dg-violet" style="font-size:17px">{{ t.guess[0] }}</text>
      <text x="618" y="116" class="dg-note">{{ t.guess[1] }}</text>
      <text x="618" y="146" class="dg-b dg-violet" style="font-size:17px">{{ t.guess[2] }}</text>
    </DgStep>
  </svg>
</template>
