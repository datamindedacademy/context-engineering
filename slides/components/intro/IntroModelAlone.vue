<!-- Introduction, "A model only writes text". The model reads its context window and writes text; three limits appear, each on its object.
  State 01: the context window, empty (DgWindow), the arrow the model reads along, and the model. Clicks: 1 it can't act: the text it writes, its only output, 2 it knows only its training: the training slab above the model, 3 it predicts: likely next words as bars under the text. Each limit's name is violet at its click, then navy.
  diagram: model, window { cap, empty }, reads, text, training, next, limits: [[name, note] x3] (can't act, training, predicts). -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
const name = (i: number) => ({ fill: now(i + 1) ? '#543edc' : '#080635', fontSize: '18px', transition: 'fill 0.4s' })
// the likely next words: three candidates, the top one longest (a shape only, no values)
const BARS = [66, 32, 14]
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <DgWindow :x="40" :y="50" :w="200" :h="300" :cap="t.window.cap" />
    <text x="140" y="205" text-anchor="middle" class="dg-note">{{ t.window.empty }}</text>
    <DgArrow d="M248 214 H362" />
    <text x="305" y="202" text-anchor="middle">{{ t.reads }}</text>
    <IxGlyph kind="agent" :x="404" :y="214" :s="2.6" />
    <text x="404" y="274" text-anchor="middle" class="dg-b">{{ t.model }}</text>

    <!-- 1 it can't act: its only output is text -->
    <DgStep :at="1">
      <DgArrow d="M444 214 H514" :tone="now(1) ? 'violet' : 'navy'" />
      <DgSlab :x="522" :y="192" :w="110" :h="44" :rx="8" :tone="now(1) ? 'violet' : 'ink'" :label="t.text" />
      <text x="652" y="210" class="dg-b" :style="name(0)">{{ t.limits[0][0] }}</text>
      <text x="652" y="232" class="dg-note">{{ t.limits[0][1] }}</text>
    </DgStep>

    <!-- 2 it knows only its training -->
    <DgStep :at="2">
      <DgSlab :x="334" :y="54" :w="140" :h="44" :rx="8" :tone="now(2) ? 'violet' : 'soft'" :label="t.training" />
      <DgArrow d="M404 104 V170" :tone="now(2) ? 'violet' : 'navy'" />
      <text x="494" y="72" class="dg-b" :style="name(1)">{{ t.limits[1][0] }}</text>
      <text x="494" y="94" class="dg-note">{{ t.limits[1][1] }}</text>
    </DgStep>

    <!-- 3 it predicts: likely next words -->
    <DgStep :at="3">
      <text x="522" y="278" class="dg-note">{{ t.next }}</text>
      <g v-for="(w, i) in BARS" :key="i">
        <rect x="522" :y="292 + i * 18" width="26" height="10" rx="3" style="fill:#d9d8e3; stroke:none" />
        <rect x="556" :y="292 + i * 18" :width="w" height="10" rx="3" :style="{ fill: i === 0 && now(3) ? '#543edc' : '#b4b2c6', stroke: 'none', transition: 'fill 0.4s' }" />
      </g>
      <text x="652" y="306" class="dg-b" :style="name(2)">{{ t.limits[2][0] }}</text>
      <text x="652" y="328" class="dg-note">{{ t.limits[2][1] }}</text>
    </DgStep>
  </svg>
</template>
