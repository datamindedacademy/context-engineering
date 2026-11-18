<!-- Introduction, move 3 ("Shrink what is there"). Draws the slide; the words come from the page's frontmatter `diagram:`.
  The goal, the window and its base slabs come from IntroMoveFrame.
  Clicks: 1 the tool results become references to a file, 2 the older turns become one summary, 3 the rule, 4 the result.
  diagram: goal { cap, lines: [2] }, window, base: [2, bottom up], stack { question, call, result, reference, summary },
  replace { label, note }, summarise { label, notes: [2] }, rule: [2], result { cap, line }. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, clicks, now } = useDg()
// the turn slabs above the base: question, call 1, result 1, call 2, result 2; click 2 folds the first three into the summary
const slabs = computed(() => {
  const c = clicks.value, s = t.value.stack
  return [
    { k: 'q', t: s.question, y: c >= 2 ? 178 : 184, h: c >= 2 ? 30 : 24, v: c === 2, txt: c < 2 },
    { k: 'c1', t: s.call, y: c >= 2 ? 178 : 158, h: c >= 2 ? 30 : 22, v: c === 2, txt: c < 2 },
    { k: 'r1', t: c >= 1 ? s.reference : s.result, y: c >= 2 ? 178 : c >= 1 ? 136 : 120, h: c >= 2 ? 30 : c >= 1 ? 18 : 34, v: c === 1 || c === 2, txt: c < 2 },
    { k: 'c2', t: s.call, y: c >= 2 ? 152 : c >= 1 ? 110 : 94, h: 22, v: false, txt: true },
    { k: 'r2', t: c >= 1 ? s.reference : s.result, y: c >= 2 ? 130 : c >= 1 ? 88 : 56, h: c >= 1 ? 18 : 34, v: c === 1, txt: true },
  ]
})
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <IntroMoveFrame />
    <g v-for="s in slabs" :key="s.k" :class="s.v ? 'dg-slab-v' : 'dg-slab-s'">
      <rect x="356" width="156" rx="4" :style="{ y: s.y + 'px', height: s.h + 'px', transition: 'y 0.5s, height 0.5s' }" />
      <text v-if="s.txt" x="434" y="0" text-anchor="middle" :style="{ transform: `translateY(${s.y + s.h / 2 + (s.h < 20 ? 4.5 : 5)}px)`, fontSize: s.h < 20 ? '13px' : '15px', transition: 'transform 0.5s' }">{{ s.t }}</text>
    </g>
    <g v-if="clicks >= 2" :class="now(2) ? 'dg-slab-v' : 'dg-slab-s'"><text x="434" y="198" text-anchor="middle">{{ t.stack.summary }}</text></g>
    <DgStep :at="1">
      <DgArrow d="M530 104 H566" :tone="now(1) ? 'violet' : 'grey'" />
      <IxGlyph kind="doc" :tone="now(1) || now(2) ? 'violet' : 'grey'" :x="590" :y="104" :s="1.5" />
      <text x="620" y="100" class="dg-b" :style="{ fill: now(1) ? '#543edc' : '#8a88a3', fontSize: '17px' }">{{ t.replace.label }}</text>
      <text x="620" y="122" class="dg-note">{{ t.replace.note }}</text>
    </DgStep>
    <DgStep :at="2">
      <DgArrow d="M530 193 C 562 193, 588 168, 590 132" :tone="now(2) ? 'violet' : 'grey'" dash />
      <text x="548" y="236" class="dg-b" :style="{ fill: now(2) ? '#543edc' : '#8a88a3', fontSize: '17px' }">{{ t.summarise.label }}</text>
      <text v-for="(l, i) in t.summarise.notes" :key="i" x="548" :y="258 + i * 20" class="dg-note">{{ l }}</text>
    </DgStep>
    <DgStep :at="3">
      <text v-for="(l, i) in t.rule" :key="i" x="24" :y="180 + i * 30" class="dg-serif" :style="{ fill: now(3) ? '#543edc' : '#8a88a3' }">{{ l }}</text>
    </DgStep>
    <DgStep :at="4">
      <text x="434" y="308" text-anchor="middle" class="dg-cap dg-violet">{{ t.result.cap }}</text>
      <text x="434" y="332" text-anchor="middle" class="dg-b dg-violet" style="font-size:17px">{{ t.result.line }}</text>
    </DgStep>
  </svg>
</template>
