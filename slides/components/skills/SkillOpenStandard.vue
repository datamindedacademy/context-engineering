<!-- Skills, "Where skills come from" (Extras). Three steps left to right: one provider launches skills, the format becomes an open standard, several providers document support for it.
  State 01: the first card (the launch: a skill file, the provider, what a skill is). Clicks: 1 the arrow and the second card (the open standard and its two required fields), the first card turns grey; 2 the providers that document support, one tag each, joined to the standard; the second card turns grey.
  diagram: steps: [{ cap, main, note: [lines] }] (two: the launch, the standard), today: { cap, names: [four names] }. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t } = useDg()
const CX = [148, 434], CW = 236, CY = 66, CH = 220
const TX = 650, TW = 190, TH = 42, TY = [70, 124, 178, 232]
</script>

<template>
  <svg class="dg" viewBox="0 0 868 300">
    <DgStep v-for="(s, i) in t.steps" :key="i" v-slot="{ now }" :at="i" :appear="i > 0" after="done" :cap="s.cap" :cx="CX[i]" :cy="CY - 16" anchor="middle">
      <DgArrow v-if="i > 0" :d="`M${CX[i - 1] + CW / 2 + 8} ${CY + CH / 2} H${CX[i] - CW / 2 - 10}`" :tone="now ? 'violet' : 'grey'" />
      <rect :x="CX[i] - CW / 2" :y="CY" :width="CW" :height="CH" rx="10" class="ix-card" :style="now ? { stroke: '#543edc' } : {}" />
      <IxGlyph kind="doc" :x="CX[i]" :y="CY + 52" :s="1.5" :tone="now ? 'violet' : 'grey'" />
      <text :x="CX[i]" :y="CY + 116" text-anchor="middle" class="dg-b" style="font-size:20px">{{ s.main }}</text>
      <text v-for="(l, j) in s.note" :key="j" :x="CX[i]" :y="CY + 146 + j * 21" text-anchor="middle" class="dg-note" style="font-size:15px">{{ l }}</text>
    </DgStep>

    <DgStep v-slot="{ now }" :at="2" :cap="t.today.cap" :cx="TX + TW / 2" :cy="CY - 16" anchor="middle">
      <g v-for="(n, j) in t.today.names" :key="j">
        <path :d="`M${CX[1] + CW / 2 + 8} ${CY + CH / 2} C ${TX - 50} ${CY + CH / 2}, ${TX - 60} ${TY[j] + TH / 2}, ${TX - 8} ${TY[j] + TH / 2}`" class="dg-line" :class="now ? 'v' : 'g'" style="stroke-width:1.5" />
        <rect :x="TX" :y="TY[j]" :width="TW" :height="TH" rx="6" class="ix-tag" />
        <rect :x="TX" :y="TY[j]" width="4" :height="TH" class="ix-bar" />
        <text :x="TX + 20" :y="TY[j] + 27" class="dg-b" style="font-size:17px">{{ n }}</text>
      </g>
    </DgStep>
  </svg>
</template>
