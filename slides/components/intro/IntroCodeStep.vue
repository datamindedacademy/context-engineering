<!-- Introduction, "For every move: do in code what needs no model". One step with one right answer, done twice: by the model (the rows and the work in the window, as tokens) and by code (the rows stay outside, only the output enters the window). The lane names stand above the two windows.
  State 01: the step, as a tag at the top, and two windows with the instructions, the tool list and the user message, one per lane. Clicks: 1 the model does it (its lane name): the rows and the sorted rows drop into the left window, with a bracket and one bold line, 2 code does it (its lane name): the rows go into code outside the right window, only the output drops in, with one bold line under the code box, 3 the same result every time (one violet line under it). No grey lines since the simplification of 29 November 2026.
  diagram: step: [cap, text], window { cap, base: [instructions, tool list, user message] }, rows, sorted, tokens, model, code, codeLane, output, outputNote, same (each one string). -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
const base = computed(() => [
  { label: t.value.window.base[0], tone: 'navy' },
  { label: t.value.window.base[1], tone: 'navy' },
  { label: t.value.window.base[2], h: 22 },
])
const left = computed(() => [...base.value, { label: t.value.rows, h: 58, at: 1 }, { label: t.value.sorted, h: 58, at: 1 }])
const right = computed(() => [...base.value, { label: t.value.output, h: 26, at: 2 }])
</script>

<template>
  <svg class="dg" viewBox="0 0 868 336">
    <DgTag :x="254" :y="0" :w="360" :h="38" :lines="t.step[1]" :px="112" bar="navy" />
    <text x="270" y="24" class="dg-cap">{{ t.step[0] }}</text>

    <DgWindow :x="60" :y="106" :w="200" :h="226" :cap="t.window.cap" :slabs="left">
      <template #default="{ s }">
        <DgStep :at="1">
          <path :d="`M272 ${s[4].y} h8 V${s[3].y + s[3].h} h-8`" class="dg-line" :class="now(1) ? 'v' : 'g'" />
          <text x="294" :y="Math.round((s[4].y + s[3].y + s[3].h) / 2) + 6" class="dg-b" :class="{ 'dg-violet': now(1) }" style="font-size:17px">{{ t.tokens }}</text>
        </DgStep>
      </template>
    </DgWindow>
    <DgStep :at="1">
      <text x="160" y="68" text-anchor="middle" class="dg-b" style="font-size:17px">{{ t.model }}</text>
    </DgStep>

    <DgWindow :x="470" :y="106" :w="200" :h="226" :cap="t.window.cap" :slabs="right">
      <template #default="{ s }">
        <DgStep :at="2">
          <IxGlyph kind="doc" :x="785" :y="130" :s="1.4" />
          <text x="812" y="136" class="dg-note">{{ t.rows }}</text>
          <DgArrow d="M785 154 V178" />
          <DgSlab :x="730" :y="184" :w="110" :h="44" :rx="8" tone="navy" :label="t.code" bold />
          <DgArrow :d="`M728 206 H702 V${s[3].y + s[3].h / 2} H664`" :tone="now(2) ? 'violet' : 'navy'" />
          <text x="785" y="254" text-anchor="middle" class="dg-b" :class="{ 'dg-violet': now(2) }" style="font-size:17px">{{ t.outputNote }}</text>
        </DgStep>
      </template>
    </DgWindow>
    <DgStep :at="2">
      <text x="570" y="68" text-anchor="middle" class="dg-b" style="font-size:17px">{{ t.codeLane }}</text>
    </DgStep>

    <DgStep :at="3">
      <text x="785" y="280" text-anchor="middle" class="dg-b dg-violet" style="font-size:17px">{{ t.same }}</text>
    </DgStep>
  </svg>
</template>
