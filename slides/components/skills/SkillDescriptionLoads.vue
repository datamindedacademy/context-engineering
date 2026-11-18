<!-- Skills, writing a skill ("The description decides if it loads"). Draws the slide; the words come from the page's frontmatter `diagram:`.
  Three description tags, top to bottom. 0 the vague one, with empty WHAT and WHEN bars (grey from click 1).
  Clicks: 1 the too broad one and a question it also loads for (cap violet, grey once the next one is said), 2 the better one, its WHAT and WHEN.
  diagram: what, when (the two caps), vague { cap, quote }, broad { cap, quote, note, example }, better { cap, what: [2], when }. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <g :class="{ 'ix-done': clicks >= 1 }">
      <DgTag :x="40" :y="12" :w="788" :h="72" :rx="8" :lines="[]" />
      <text x="64" y="38" class="dg-cap">{{ t.vague?.cap }}</text>
      <text x="64" y="68" class="dg-b" style="font-size:19px">{{ t.vague?.quote }}</text>
      <text x="420" y="42" class="dg-cap">{{ t.what }}</text>
      <rect x="490" y="33" width="140" height="10" rx="5" style="fill:#dcdbe8" />
      <text x="420" y="70" class="dg-cap">{{ t.when }}</text>
      <rect x="490" y="61" width="140" height="10" rx="5" style="fill:#dcdbe8" />
    </g>
    <DgStep :at="1" after="done" v-slot="{ now: on }">
      <DgTag :x="40" :y="98" :w="788" :h="72" :rx="8" :lines="[]" />
      <text x="64" y="124" class="dg-cap" :class="{ 'dg-violet': on }">{{ t.broad?.cap }}</text>
      <text x="64" y="154" class="dg-b" style="font-size:19px">{{ t.broad?.quote }}</text>
      <text x="470" y="126" class="dg-note">{{ t.broad?.note }}</text>
      <text x="470" y="152" style="font-size:17px">{{ t.broad?.example }}</text>
    </DgStep>
    <DgStep :at="2">
      <DgTag :x="40" :y="184" :w="788" :h="142" :rx="8" :lines="[]" />
      <text x="64" y="210" class="dg-cap dg-violet">{{ t.better?.cap }}</text>
      <text x="64" y="246" class="dg-cap">{{ t.what }}</text>
      <text v-for="(l, i) in t.better?.what" :key="i" x="150" :y="246 + i * 24" style="font-size:17px">{{ l }}</text>
      <text x="64" y="304" class="dg-cap">{{ t.when }}</text>
      <text x="150" y="304" style="font-size:17px">{{ t.better?.when }}</text>
    </DgStep>
  </svg>
</template>
