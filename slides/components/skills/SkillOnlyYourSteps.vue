<!-- Skills, "Only what it can't know". Two SKILL.md bodies side by side, as in Mario's "Design tools around tasks": on the left a first draft full of general advice the model already knows, on the right lines of the real broken-item body: the team's steps and its reply form.
  State 01: the left body (navy text). Clicks: 1 its general lines struck out and grey, with its verdict, 2 the right body box with its step lines (violet; the box has its full height already), with their caption, 3 the reply lines under the steps (violet; the steps navy again), with their caption. Headings (lines that start with #) stay navy. Captions turn grey once the next click passes.
  diagram: draft: { cap, lines (headings, lines that start with #, are never struck), main, note }, body: { cap, steps: [lines], reply: [lines], sign, caps: [{ main, note }] (two: steps, reply) }. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
const FS = 14, CW = FS * 0.602
const MONO = { fontFamily: 'ui-monospace, Menlo, monospace', fontSize: `${FS}px`, whiteSpace: 'pre' }
const LH = 20, CAP = 14, CARD = 26, TOP = CARD + 30, W = 404, RX = 464, BOT = 306
const draft = computed<string[]>(() => t.value.draft?.lines ?? [])
const steps = computed<string[]>(() => t.value.body?.steps ?? [])
const reply = computed<string[]>(() => [...(t.value.body?.reply ?? []), ...(t.value.body?.sign ? [t.value.body.sign] : [])])
const H = computed(() => Math.max(draft.value.length, steps.value.length + reply.value.length) * LH + 24)
// a strike line over the text of one line, without its leading spaces
const strike = (l: string, i: number) => {
  const lead = l.length - l.trimStart().length
  const y = TOP + i * LH - 5
  return `M${22 + lead * CW - 3} ${y} H${22 + l.length * CW + 3}`
}
const head = (l: string) => l.startsWith('#')
</script>

<template>
  <svg class="dg" viewBox="0 0 868 340">
    <text x="0" :y="CAP" class="dg-cap">{{ t.draft.cap }}</text>
    <rect x="0" :y="CARD" :width="W" :height="H" rx="10" class="ix-card" />
    <text v-for="(l, i) in draft" :key="i" x="22" :y="TOP + i * LH" :style="{ ...MONO, ...(clicks >= 1 && !head(l) ? { fill: '#8a88a3' } : {}) }" style="transition: fill 0.4s">{{ l }}</text>

    <DgStep :at="1" after="done">
      <template v-for="(l, i) in draft" :key="i"><path v-if="!head(l)" :d="strike(l, i)" class="dg-line g" style="stroke-width:1.5; stroke:#8a88a3" /></template>
      <text x="0" :y="BOT" class="dg-b" style="font-size:17px">{{ t.draft.main }}</text>
      <text x="0" :y="BOT + 22" class="dg-note">{{ t.draft.note }}</text>
    </DgStep>

    <DgStep v-slot="{ now }" :at="2">
      <path d="M434 0 V340" class="dg-line g dash" />
      <text :x="RX" :y="CAP" class="dg-cap" :class="{ 'dg-violet': now || clicks >= 3 }">{{ t.body.cap }}</text>
      <rect :x="RX" :y="CARD" :width="W" :height="H" rx="10" class="ix-card" />
      <text v-for="(l, i) in steps" :key="i" :x="RX + 22" :y="TOP + i * LH" :class="{ 'dg-violet': now && !head(l) }" :style="MONO">{{ l }}</text>
    </DgStep>

    <DgStep :at="3">
      <text v-for="(l, i) in reply" :key="i" :x="RX + 22" :y="TOP + (steps.length + i) * LH" :class="{ 'dg-violet': !head(l) }" :style="MONO">{{ l }}</text>
    </DgStep>

    <DgStep v-for="(c, k) in t.body.caps" :key="k" v-slot="{ now }" :at="k + 2" after="done">
      <text :x="RX + k * 210" :y="BOT" class="dg-b" :class="{ 'dg-violet': now }" style="font-size:17px">{{ c.main }}</text>
      <text :x="RX + k * 210" :y="BOT + 22" class="dg-note">{{ c.note }}</text>
    </DgStep>
  </svg>
</template>
