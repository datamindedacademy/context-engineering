<!-- Skills, "Test on your own tickets". A stack of your own tickets and a fresh agent on the left; its window (SkillWindow, same frame as "A skill may not load") holds the same instructions, the skill's one description, the tool list and the ticket, all grey, and the SKILL.md body above the ticket, violet; on the right, the steps the agent takes, checked one by one. Where it guesses, the skill is unclear: fix that line and run again.
  State 01: the tickets, the fresh agent and its window (the body violet). Clicks: 1 the steps it follows (each with a check), 2 the step where it guesses (violet question mark) with its note, 3 the arrow back to the body (violet again) and the fix line. The checked steps turn grey once the next click passes.
  diagram: tickets: [three ticket ids, the front one last], own: [2 lines], agent, window { cap, base: [instructions, tool list, ticket], descs: [one skill name], body }, cap, steps: [four; the last is the guess], guess: [2 lines], fix. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t } = useDg()
// the loaded body above the ticket: in focus from the start, and again when the fix goes back to it
const more = computed(() => [{ label: t.value.window.body, h: 64, mono: true, size: 14, hi: [0, 3] }])
// the step rows on the right: top of each, height
const RX = 590, RW = 232, RH = 36, ROW = [74, 118, 162, 206]
const ok = (y: number) => `M${RX + RW + 10} ${y + 18} l5 5 l9 -10`
const MONO = { fontFamily: 'ui-monospace, Menlo, monospace', fontSize: '14px' }
</script>

<template>
  <svg class="dg" viewBox="0 0 868 330">
    <g v-for="(id, k) in t.tickets" :key="k">
      <rect :x="40 + k * 10" :y="34 + k * 10" width="180" height="46" rx="6" class="ix-card" />
      <text v-if="k === t.tickets.length - 1" :x="58 + k * 10" :y="62 + k * 10" :style="MONO">{{ id }}</text>
    </g>
    <text x="140" y="130" text-anchor="middle" class="dg-b" style="font-size:16px">{{ t.own[0] }}</text>
    <text x="140" y="150" text-anchor="middle" class="dg-note">{{ t.own[1] }}</text>
    <IxGlyph kind="agent" :x="140" :y="222" :s="2.2" />
    <text x="140" y="276" text-anchor="middle" class="dg-b">{{ t.agent }}</text>
    <path d="M172 222 H316" class="dg-line g dash" />

    <SkillWindow :h="290" :cap="t.window.cap" :base="t.window.base" :descs="t.window.descs" :more="more" muted>
      <template #default="{ s, ix }">
        <DgStep v-slot="{ now: n }" :at="1" after="done" :cap="t.cap" :cx="RX" :cy="58">
          <g v-for="(st, i) in t.steps.slice(0, 3)" :key="i">
            <DgTag :x="RX" :y="ROW[i]" :w="RW" :h="RH" :lines="st" :size="15" :bold="false" bar="navy" />
            <path :d="ok(ROW[i])" class="dg-line" :class="n ? '' : 'g'" style="stroke-width:2.5" />
          </g>
        </DgStep>
        <DgStep v-slot="{ now: n }" :at="2" after="done">
          <DgTag :x="RX" :y="ROW[3]" :w="RW" :h="RH" :lines="t.steps[3]" :size="15" :hi="n" />
          <circle :cx="RX + RW + 21" :cy="ROW[3] + 18" r="12" :style="{ fill: n ? '#543edc' : '#b4b2c6', transition: 'fill 0.4s' }" />
          <text :x="RX + RW + 21" :y="ROW[3] + 23" text-anchor="middle" style="fill:#fff; font-weight:700; font-size:15px">?</text>
          <text :x="RX" y="268" class="dg-b" :class="{ 'dg-violet': n }" style="font-size:17px">{{ t.guess[0] }}</text>
          <text :x="RX" y="290" class="dg-note">{{ t.guess[1] }}</text>
        </DgStep>
        <DgStep :at="3">
          <DgArrow :d="`M${RX - 4} ${ROW[3] + 18} C ${RX - 34} ${ROW[3] + 18}, ${RX - 34} ${s[ix.more].y + s[ix.more].h / 2}, ${s[ix.more].x + s[ix.more].w + 6} ${s[ix.more].y + s[ix.more].h / 2}`" tone="violet" />
          <text :x="RX" y="320" class="dg-b dg-violet" style="font-size:17px">{{ t.fix }}</text>
        </DgStep>
      </template>
    </SkillWindow>
  </svg>
</template>
