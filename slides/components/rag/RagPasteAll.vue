<!-- RAG, "Paste it all in". The same ticket (RagTicket, grey); every policy and every past case pasted into the window; the passage that answers is one line among look-alikes. The window is not full: the documents fit, they bury the answer. Same window geometry as "The generic reply" and "One search" (y 26, h 262), so the floor does not jump. State 01: the ticket column and the window with the instructions, the tool list and the ticket. Clicks: 1 the policies and the past cases drop in (two slabs of grey rows) with a bracket and their sizes, 2 one row of the policies turns violet: the passage that answers, with its note; two other rows of the policies turn to grey outlines (the size guide and the holiday returns page): the look-alikes beside it, with their note, 3 a new past case drops onto the pile (the past cases grow), the bracket stretches to it and turns violet: all of it is read again on every turn (a note at the top right).
  diagram: ticket: [3 lines], customer, agent, window { cap, base: [instructions, tool list, ticket], policies, cases }, size: [3 lines, the last one grey], passage: [2 lines], lookalike: [2 lines], turn: [2 lines]. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, clicks, now, past } = useDg()
const slabs = computed(() => [
  { label: t.value.window.base[0], tone: 'navy' },
  { label: t.value.window.base[1], tone: 'navy' },
  { label: t.value.window.base[2], h: 22 },
  { h: 61, at: 1 },
  { h: 76, at: 1 },
  { h: 12, at: 3 },
])
// rows of each document slab: the policies have 3 (0 and 1 the look-alikes, 2 the passage that answers), the past cases 5
const ROWS = [3, 5]
const HIT = 2
const LOOK = [[0, 1], []]
const on2 = computed(() => now(2) || past(2))
// the policies' rows sit 3 lower: their first row is outlined, under the label
const rowY = (r: number, i = 4) => (i === 3 ? 24 : 21) + r * 11
</script>

<template>
  <svg class="dg" viewBox="0 0 868 296">
    <RagTicket muted />
    <DgWindow :y="26" :h="262" :cap="t.window.cap" :slabs="slabs">
      <template #slab="{ i, box }">
        <g v-if="i === 3 || i === 4">
          <text :x="box.x + 12" :y="box.y + 17" style="font-size:14px">{{ i === 3 ? t.window.policies : t.window.cases }}</text>
          <template v-for="r in ROWS[i - 3]" :key="r">
            <g v-if="i === 3 && r - 1 === HIT && on2" class="dg-slab-v">
              <rect :x="box.x + 8" :y="box.y + rowY(r - 1, i)" :width="box.w - 16" height="12" rx="3" />
            </g>
            <rect v-else-if="LOOK[i - 3].includes(r - 1) && on2" :x="box.x + 8" :y="box.y + rowY(r - 1, i)" :width="box.w - 16" height="12" rx="3" style="fill:#fff; stroke:#8a88a3; stroke-width:1.5" />
            <rect v-else :x="box.x + 12" :y="box.y + rowY(r - 1, i) + 3" :width="box.w - 24" height="6" rx="3" style="fill:#d9d8e3; stroke:none" />
          </template>
        </g>
        <rect v-if="i === 5" :x="box.x + 12" :y="box.y + 3" :width="box.w - 24" height="6" rx="3" :style="{ fill: now(3) ? '#543edc' : '#d9d8e3', stroke: 'none' }" />
      </template>
      <template #default="{ s }">
        <DgStep :at="1">
          <path :d="`M556 ${(clicks >= 3 ? s[5] : s[4]).y} h8 V${s[3].y + s[3].h} h-8`" class="dg-line" :class="now(3) ? 'v' : 'g'" />
          <text x="580" :y="s[4].y + 38" class="dg-b" style="font-size:17px">{{ t.size[0] }}</text>
          <text x="580" :y="s[4].y + 60" class="dg-b" style="font-size:17px">{{ t.size[1] }}</text>
          <text x="580" :y="s[4].y + 82" class="dg-note">{{ t.size[2] }}</text>
        </DgStep>
        <DgStep :at="2">
          <path :d="`M532 ${s[3].y + rowY(HIT, 3) + 6} H572`" class="dg-line" :class="now(2) ? 'v' : 'g'" />
          <text x="580" :y="s[3].y + rowY(HIT, 3) + 12" class="dg-b" :class="{ 'dg-violet': now(2) }" style="font-size:17px">{{ t.passage[0] }}</text>
          <text x="580" :y="s[3].y + rowY(HIT, 3) + 34" class="dg-note">{{ t.passage[1] }}</text>
          <text x="580" :y="s[3].y + rowY(HIT, 3) + 66" class="dg-b" style="font-size:15px; fill:#5f5b78">{{ t.lookalike?.[0] }}</text>
          <text x="580" :y="s[3].y + rowY(HIT, 3) + 87" class="dg-note">{{ t.lookalike?.[1] }}</text>
        </DgStep>
        <DgStep :at="3">
          <text x="580" y="32" class="dg-b dg-violet" style="font-size:17px">{{ t.turn[0] }}</text>
          <text x="580" y="54" class="dg-note">{{ t.turn[1] }}</text>
        </DgStep>
      </template>
    </DgWindow>
  </svg>
</template>
