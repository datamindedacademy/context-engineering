<!-- Introduction, "The whole window is reread every turn". Three context windows side by side, one per turn, each fuller than the last: the window grows with every turn, and the model reads all of it again each time.
  Each window: what the model reads at that turn (the floor slabs and the turns so far), and on top what it writes at that turn (violet at its click, then soft), with a caption under the window.
  State 01: the window of turn 1 with the floor (instructions, tool list, user message). Clicks: 1 turn 1: the model writes a tool call (on top, with its caption); 2 the window of turn 2: the same floor, the first tool call and its tool result, and the new tool call on top; 3 the window of turn 3: two tool calls and results, and the reply on top; 4 a violet bracket beside what each window's model reads (all of it below the new slab) and the line under the drawing.
  diagram: caps: [3 window caps], base: [instructions, tool list, user message], call, result, reply, writes: [3 captions], line. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
const X = [40, 334, 628], W = 200, Y = 40, H = 280
const floor = computed(() => [
  { label: t.value.base[0], tone: 'navy' },
  { label: t.value.base[1], tone: 'navy' },
  { label: t.value.base[2], h: 22 },
])
const turn = computed(() => [{ label: t.value.call, h: 22, size: 14 }, { label: t.value.result, h: 30 }])
// window n (0, 1, 2): the floor, n earlier turns, and what the model writes at this turn (a tool call, or the reply at the last)
const slabs = (n: number) => [
  ...floor.value,
  ...Array.from({ length: n }).flatMap(() => turn.value),
  n < 2 ? { label: t.value.call, h: 22, size: 14, hi: n + 1, ...(n === 0 ? { at: 1 } : {}) } : { label: t.value.reply, h: 28, hi: 3 },
]
</script>

<template>
  <svg class="dg" viewBox="0 0 868 390">
    <template v-for="n in [0, 1, 2]" :key="n">
      <DgStep :at="n + 1" :appear="n > 0">
        <DgWindow :x="X[n]" :y="Y" :w="W" :h="H" :cap="t.caps[n]" :slabs="slabs(n)">
          <template #default="{ s }">
            <DgStep :at="4">
              <path :d="`M${X[n] - 6} ${s[s.length - 2].y} h-8 V${s[0].y + s[0].h} h8`" class="dg-line v" style="stroke-width:2.5" />
            </DgStep>
          </template>
        </DgWindow>
      </DgStep>
      <DgStep :at="n + 1">
        <text :x="X[n] + W / 2" :y="Y + H + 26" text-anchor="middle" :class="now(n + 1) ? 'dg-b dg-violet' : 'dg-note'" style="font-size:16px">{{ t.writes[n] }}</text>
      </DgStep>
    </template>

    <DgStep :at="4">
      <text x="434" y="382" text-anchor="middle" class="dg-b dg-violet" style="font-size:18px">{{ t.line }}</text>
    </DgStep>
  </svg>
</template>
