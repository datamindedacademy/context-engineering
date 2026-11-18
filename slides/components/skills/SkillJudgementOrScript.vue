<!-- Skills, scripts ("Judgement or script"). Draws the slide; the words come from the page's frontmatter `diagram:`.
  A dashed line splits the slide. Clicks: 1 left, the procedure in SKILL.md: the model picks one of three outcomes (the top one violet), grey once said;
  2 right, the code in scripts/: input, budget_check.py, one output (the cap violet while current); 3 the loop from the output back to the model.
  diagram: judgement { cap, head, note: [2] }, script { cap, head, note, name, out }, loop: [2]. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <path d="M434 20 V356" class="dg-line g dash" />
    <g v-click="1">
      <g :class="{ 'ix-done': clicks > 1 }">
        <text x="20" y="40" class="dg-cap">{{ t.judgement?.cap }}</text>
        <text x="20" y="66" class="dg-b" style="font-size:17px">{{ t.judgement?.head }}</text>
        <text v-for="(l, i) in t.judgement?.note" :key="i" x="20" :y="306 + i * 20" class="dg-note">{{ l }}</text>
      </g>
      <circle cx="34" cy="190" r="7" :fill="clicks > 1 ? '#b4b2c6' : '#080635'" />
      <DgArrow d="M44 190 H88" :tone="clicks > 1 ? 'grey' : 'navy'" />
      <IxGlyph kind="agent" :tone="clicks > 1 ? 'grey' : 'navy'" :x="130" :y="190" :s="2.2" />
      <DgArrow d="M164 190 C 234 190, 264 265, 350 265" tone="grey" />
      <DgArrow d="M164 190 H350" tone="grey" />
      <DgArrow d="M164 190 C 234 190, 264 115, 350 115" :tone="clicks === 1 ? 'violet' : 'grey'" :width="3" />
      <circle cx="374" cy="115" r="12" :fill="clicks === 1 ? '#543edc' : '#b4b2c6'" />
      <circle cx="374" cy="190" r="12" style="fill:none;stroke:#b4b2c6;stroke-width:2" />
      <circle cx="374" cy="265" r="12" style="fill:none;stroke:#b4b2c6;stroke-width:2" />
    </g>
    <DgStep :at="2" :cap="t.script?.cap" :cx="476" :cy="40">
      <text x="476" y="66" class="dg-b" style="font-size:17px">{{ t.script?.head }}</text>
      <text x="476" y="180" class="dg-note">{{ t.script?.note }}</text>
      <circle cx="490" cy="210" r="7" fill="#080635" />
      <DgArrow d="M500 210 H580" />
      <DgSlab :x="586" :y="188" :w="144" :h="44" :rx="8" :label="t.script?.name" />
      <DgArrow d="M730 210 H790" />
      <rect x="798" y="196" width="28" height="28" rx="6" fill="#080635" />
      <text x="812" y="250" text-anchor="middle" class="dg-note">{{ t.script?.out }}</text>
    </DgStep>
    <g v-click="3">
      <DgArrow d="M812 192 V108 Q812 96 800 96 H142 Q130 96 130 108 V160" tone="violet" />
      <text v-for="(l, i) in t.loop" :key="i" x="476" :y="124 + i * 20" class="dg-b dg-violet">{{ l }}</text>
    </g>
  </svg>
</template>
