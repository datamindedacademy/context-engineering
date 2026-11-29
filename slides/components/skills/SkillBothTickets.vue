<!-- Skills, "Back to the ticket: both follow the procedure". The title as one picture, the mirror of "Typed from memory": the two tickets on the left (serif quotes) run into one skill in the middle (a card with the doc glyph and its name, monospace) and come out as their own resolution on the right, level with their ticket; a dashed arrow from the skill down to the reply line: the reply form comes from the same procedure. Redesigned 30 November 2026 from the approved draft.
  State 01: the two tickets. Clicks: 1 the arrows into the skill and the skill card (violet at this click); 2 the arrows out and the two resolutions (bold, violet at this click); 3 the dashed arrow and the reply line (serif, violet at this click). Earlier parts turn navy.
  diagram: tickets: [{ lines }] (two), skill { cap, name }, resolution: [two lines], reply. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t } = useDg()
// the two lanes (middle of each ticket), the skill card in the middle
const LY = [70, 214], MID = 142
const K = { x: 360, y: MID - 44, w: 120, h: 88 }
const MONO = { fontFamily: 'ui-monospace, Menlo, monospace' }
</script>

<template>
  <svg class="dg" viewBox="0 0 868 340" style="margin-top: 34px">
    <g v-for="(tk, k) in t.tickets" :key="k">
      <text v-for="(l, j) in tk.lines" :key="j" x="0" :y="LY[k] - 6 + j * 28" class="dg-serif" style="font-size:20px">{{ l }}</text>
    </g>

    <!-- 1 · both tickets load the same skill -->
    <DgStep v-slot="{ now: n }" :at="1">
      <DgArrow v-for="k in [0, 1]" :key="k" :d="`M296 ${LY[k]} C 330 ${LY[k]}, 326 ${MID}, ${K.x - 8} ${MID}`" :tone="n ? 'violet' : 'navy'" />
      <text :x="K.x + K.w / 2" :y="K.y - 12" text-anchor="middle" class="dg-cap" :class="{ 'dg-violet': n }">{{ t.skill.cap }}</text>
      <rect :x="K.x" :y="K.y" :width="K.w" :height="K.h" rx="10" class="ix-card" :style="n ? { stroke: '#543edc', strokeWidth: 2 } : undefined" />
      <IxGlyph kind="doc" :x="K.x + K.w / 2" :y="K.y + 32" :s="1.2" :tone="n ? 'violet' : 'navy'" />
      <text :x="K.x + K.w / 2" :y="K.y + 72" text-anchor="middle" class="dg-b" :class="{ 'dg-violet': n }" :style="{ ...MONO, fontSize: '18px' }">{{ t.skill.name }}</text>
    </DgStep>

    <!-- 2 · each ticket gets its own resolution, by the same steps -->
    <DgStep v-slot="{ now: n }" :at="2">
      <DgArrow v-for="k in [0, 1]" :key="k" :d="`M${K.x + K.w + 6} ${MID} C 516 ${MID}, 512 ${LY[k]}, 538 ${LY[k]}`" :tone="n ? 'violet' : 'navy'" />
      <text v-for="(r, k) in t.resolution" :key="'r' + k" x="548" :y="LY[k] + 7" class="dg-b" :class="{ 'dg-violet': n }" style="font-size:18px">{{ r }}</text>
    </DgStep>

    <!-- 3 · the reply form comes from the same procedure -->
    <DgStep v-slot="{ now: n }" :at="3">
      <DgArrow :d="`M${K.x + K.w / 2} ${K.y + K.h + 6} V280`" :tone="n ? 'violet' : 'navy'" dash />
      <text x="434" y="316" text-anchor="middle" class="dg-serif" :style="{ fontSize: '22px', fill: n ? '#543edc' : '#080635' }">{{ t.reply }}</text>
    </DgStep>
  </svg>
</template>
