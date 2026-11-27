<!-- Introduction, "For every move: do in code what needs no model". One step with one right answer, done twice: by the model (the rows and the work in the window, as tokens) and by code (the rows stay outside, only the output enters the window).
  State 01: the step, as a tag at the top, and two windows with the instructions, the tool list and the user message, one per lane. Clicks: 1 the model does it (its caption): the rows and the sorted rows drop into the left window, with a bracket, 2 code does it (its caption): the rows go into code outside the right window, only the output drops in, with its note, 3 the same result every time (a note under the code).
  diagram: step: [cap, text], window { cap, base: [instructions, tool list, user message] }, rows, sorted, tokens: [2 lines], model, code, codeLane, output, outputNote: [2 lines], same: [2 lines]. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
const base = computed(() => [
  { label: t.value.window.base[0], tone: 'navy' },
  { label: t.value.window.base[1], tone: 'navy' },
  { label: t.value.window.base[2], h: 22 },
])
const left = computed(() => [...base.value, { label: t.value.rows, h: 80, at: 1 }, { label: t.value.sorted, h: 80, at: 1 }])
const right = computed(() => [...base.value, { label: t.value.output, h: 26, at: 2 }])
</script>

<template>
  <svg class="dg" viewBox="0 0 868 400">
    <DgTag :x="254" :y="0" :w="360" :h="38" :lines="t.step[1]" :px="112" bar="navy" />
    <text x="270" y="24" class="dg-cap">{{ t.step[0] }}</text>

    <DgWindow :x="60" :y="88" :w="200" :h="270" :cap="t.window.cap" :slabs="left">
      <template #default="{ s }">
        <DgStep :at="1">
          <path :d="`M272 ${s[4].y} h8 V${s[3].y + s[3].h} h-8`" class="dg-line" :class="now(1) ? 'v' : 'g'" />
          <text x="294" :y="Math.round((s[4].y + s[3].y + s[3].h) / 2) - 4" class="dg-b" :class="{ 'dg-violet': now(1) }" style="font-size:17px">{{ t.tokens[0] }}</text>
          <text x="294" :y="Math.round((s[4].y + s[3].y + s[3].h) / 2) + 18" class="dg-note">{{ t.tokens[1] }}</text>
        </DgStep>
      </template>
    </DgWindow>
    <DgStep :at="1">
      <text x="160" y="388" text-anchor="middle" class="dg-b">{{ t.model }}</text>
    </DgStep>

    <DgWindow :x="470" :y="88" :w="200" :h="270" :cap="t.window.cap" :slabs="right">
      <template #default="{ s }">
        <DgStep :at="2">
          <IxGlyph kind="doc" :x="785" :y="122" :s="1.4" />
          <text x="812" y="128" class="dg-note">{{ t.rows }}</text>
          <DgArrow d="M785 146 V170" />
          <DgSlab :x="730" :y="176" :w="110" :h="44" :rx="8" tone="navy" :label="t.code" bold />
          <DgArrow :d="`M728 198 H702 V${s[3].y + s[3].h / 2} H664`" :tone="now(2) ? 'violet' : 'navy'" />
          <text x="694" :y="s[3].y + 86" class="dg-b" :class="{ 'dg-violet': now(2) }" style="font-size:17px">{{ t.outputNote[0] }}</text>
          <text x="694" :y="s[3].y + 108" class="dg-note">{{ t.outputNote[1] }}</text>
        </DgStep>
      </template>
    </DgWindow>
    <DgStep :at="2">
      <text x="570" y="388" text-anchor="middle" class="dg-b">{{ t.codeLane }}</text>
    </DgStep>

    <DgStep :at="3">
      <text x="785" y="246" text-anchor="middle" class="dg-b dg-violet">{{ t.same[0] }}</text>
      <text x="785" y="266" text-anchor="middle" class="dg-note">{{ t.same[1] }}</text>
    </DgStep>
  </svg>
</template>
