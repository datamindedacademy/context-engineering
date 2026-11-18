<!-- Introduction, "The window has a fixed size". Draws the slide; the words come from the page's frontmatter `diagram:`.
  Clicks: 1 the context window frame and its limit (violet while current), 2 tokens: a word cut into pieces (violet, grey once said),
  3 pages to tokens (grey once said), 4 the budget bracket.
  diagram: stack: [7, bottom up], window, limit, tokens: [5], tokensNote, pages: [3], budget, budgetNote.
  The stack comes from IntroStack (instructions and tool list navy, the rest soft). -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
// the five token slabs: x and width
const TOKENS = [{ x: 400, w: 58 }, { x: 464, w: 52 }, { x: 522, w: 62 }, { x: 588, w: 72 }, { x: 664, w: 68 }]
const ink = (b: boolean) => (b ? '#8a88a3' : '#080635')
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <path v-if="clicks < 1" d="M46 340 H240" class="dg-line g" />
    <IntroStack :tones="['navy', 'navy', 'soft', 'soft', 'soft', 'soft', 'soft']" />

    <DgStep :at="1" v-slot="{ now: on }">
      <rect x="46" y="30" width="194" height="310" rx="12" style="fill:none;stroke:#080635;stroke-width:2" />
      <path v-if="on" d="M58 30 H228" style="stroke:#543edc;stroke-width:3;stroke-linecap:round" />
      <text x="143" y="20" text-anchor="middle" class="dg-cap" :class="{ 'dg-violet': on }">{{ t.window }}</text>
      <path d="M240 30 H268" class="dg-line" :style="{ stroke: on ? '#543edc' : '#080635' }" />
      <text x="276" y="35" class="dg-b" :class="{ 'dg-violet': on }">{{ t.limit }}</text>
    </DgStep>

    <DgStep :at="2">
      <DgSlab v-for="(b, i) in TOKENS" :key="i" :x="b.x" :y="70" :w="b.w" :h="34" :label="t.tokens[i]" :tone="clicks > 2 ? 'soft' : 'violet'" />
      <text x="400" y="134" class="dg-b" :style="{ fontSize: '17px', fill: ink(clicks > 2) }">{{ t.tokensNote }}</text>
    </DgStep>

    <DgStep :at="3">
      <text x="400" y="224" class="dg-b" :style="{ fontSize: '17px', fill: ink(clicks > 3) }">{{ t.pages[0] }}</text>
      <text v-for="(l, i) in t.pages.slice(1)" :key="i" x="400" :y="262 + i * 26" :style="{ fill: ink(clicks > 3) }">{{ l }}</text>
    </DgStep>

    <DgStep :at="4">
      <path d="M256 102 h8 V334 h-8" class="dg-line v" />
      <text x="276" y="318" class="dg-b dg-violet" style="font-size:17px">{{ t.budget }}</text>
      <text x="276" y="340" class="dg-note">{{ t.budgetNote }}</text>
    </DgStep>
  </svg>
</template>
