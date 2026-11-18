<!-- Introduction, "Every turn, the model rereads everything". Draws the slide; the words come from the page's frontmatter `diagram:`.
  Clicks: 1 turn 1 (instructions, tool list, the trip request in violet), 2 turn 2 (+ the flight search and its result), 3 turn 3 (+ the hotel search and its result);
  each turn's new slabs are violet while current, then soft, and a violet arrow sends the turn to the model (navy after click 3). 4 the two brackets.
  diagram: model, harness, harnessNote, turns: [3], grows { head, note: [2] }, start { head, note }, stack: [7, bottom up].
  The slab columns come from IntroStack. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
const n = (b: boolean) => (b ? 'navy' : 'soft')
const v = (b: boolean) => (b ? 'violet' : 'soft')
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <g transform="translate(0 -12)">
      <IxGlyph kind="agent" :x="52" :y="150" :s="2.4" />
      <text x="52" y="206" text-anchor="middle" class="dg-b">{{ t.model }}</text>
      <rect x="110" y="40" width="514" height="308" rx="16" class="dg-frame" />
      <text x="110" y="28" class="dg-cap" style="fill:#080635">{{ t.harness }}</text>
      <text x="194" y="28" class="dg-note">{{ t.harnessNote }}</text>
      <path d="M122 306 H612" class="dg-line g" />
      <text x="201" y="330" text-anchor="middle" class="dg-cap" :class="{ 'dg-violet': clicks <= 1 }">{{ t.turns[0] }}</text>

      <DgStep :at="1">
        <IntroStack :x="126" :w="150" :base="276" :n="3" :tones="[n(clicks <= 1), n(clicks <= 1), v(clicks <= 1)]" />
      </DgStep>
      <DgArrow v-if="clicks === 1" d="M120 228 L92 176" tone="violet" />

      <DgStep :at="2">
        <IntroStack :x="292" :w="150" :base="276" :n="5" :tones="[n(clicks <= 2), n(clicks <= 2), 'soft', v(clicks <= 2), v(clicks <= 2)]" />
        <text x="367" y="330" text-anchor="middle" class="dg-cap" :class="{ 'dg-violet': clicks === 2 }">{{ t.turns[1] }}</text>
      </DgStep>
      <DgArrow v-if="clicks === 2" d="M286 166 L94 154" tone="violet" />

      <DgStep :at="3">
        <IntroStack :x="458" :w="150" :base="276" :tones="['navy', 'navy', 'soft', 'soft', 'soft', v(clicks <= 3), v(clicks <= 3)]" />
        <text x="533" y="330" text-anchor="middle" class="dg-cap" :class="{ 'dg-violet': clicks === 3 }">{{ t.turns[2] }}</text>
      </DgStep>
      <DgArrow v-if="clicks >= 3" d="M452 74 L94 140" :tone="clicks === 3 ? 'violet' : 'navy'" />

      <DgStep :at="4">
        <path d="M634 68 h8 V242 h-8" class="dg-line v" />
        <text x="656" y="140" class="dg-b" style="font-size:17px">{{ t.grows.head }}</text>
        <text v-for="(l, i) in t.grows.note" :key="i" x="656" :y="162 + i * 18" class="dg-note">{{ l }}</text>
        <path d="M634 250 h8 V300 h-8" class="dg-line v" />
        <text x="656" y="268" class="dg-b" style="font-size:17px">{{ t.start.head }}</text>
        <text x="656" y="290" class="dg-note">{{ t.start.note }}</text>
      </DgStep>
    </g>
  </svg>
</template>
