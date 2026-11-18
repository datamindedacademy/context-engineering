<!-- Skills, the goal ("The procedure moves out of the window"). Draws the slide; the words come from the page's frontmatter `diagram:`.
  The trip window of "The instructions grow" in soft tones (SkillWindow, SkillSections). Clicks: 1 the five sections leave the window for the disk (the tool list drops),
  2 the skill description takes the lowest slot (the tool list sits on it), 3 the goal and its method, 4 the trade-off. A part turns grey once the next click is said.
  diagram: window, instructions, preferences, sections: [5, floor up], tools, disk, waiting, description, oneLine, always, goal { cap, text, method }, tradeoff { cap, text }. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <SkillWindow tone="soft" />
    <SkillSections tone="soft" :style="{ transform: clicks >= 1 ? 'translate(420px, -40px)' : 'none', opacity: clicks >= 1 ? 0 : 1, transition: 'transform 0.7s, opacity 0.7s' }" />
    <DgSlab :x="60" :y="88" :w="166" :h="22" :label="t.tools" :size="14" tone="soft" :style="{ transform: `translateY(${clicks >= 2 ? 134 : clicks >= 1 ? 160 : 0}px)`, transition: 'transform 0.7s' }" />
    <DgStep :at="1">
      <text x="630" y="70" text-anchor="middle" class="dg-cap">{{ t.disk }}</text>
      <IxGlyph v-for="x in [510, 570, 630, 690, 750]" :key="x" kind="doc" :tone="clicks === 1 ? 'navy' : 'grey'" :x="x" :y="136" :s="1.7" />
      <rect x="470" y="162" width="320" height="8" rx="3" style="fill:#e4e3ec;stroke:#b4b2c6;stroke-width:1.5" />
      <text x="630" y="200" text-anchor="middle" class="dg-note">{{ t.waiting }}</text>
    </DgStep>
    <DgStep :at="2">
      <DgSlab :x="60" :y="248" :w="166" :h="22" :label="t.description" :size="14" :tone="clicks === 2 ? 'violet' : 'soft'" />
      <path d="M232 259 H256" class="dg-line g" />
      <text x="266" y="256" class="dg-b" :style="{ fill: clicks === 2 ? '#543edc' : '#8a88a3' }">{{ t.oneLine }}</text>
      <text x="266" y="278" class="dg-note">{{ t.always }}</text>
    </DgStep>
    <DgStep :at="3" :cap="t.goal.cap" :cx="630" :cy="236" anchor="middle">
      <text x="630" y="266" text-anchor="middle" class="dg-serif" style="font-size:26px">{{ t.goal.text }}</text>
      <rect x="530" y="280" width="200" height="28" rx="14" style="fill:#fff;stroke:#543edc;stroke-width:1.5" />
      <text x="630" y="299" text-anchor="middle" class="dg-b dg-violet">{{ t.goal.method }}</text>
    </DgStep>
    <DgStep :at="4">
      <text x="630" y="336" text-anchor="middle" class="dg-cap">{{ t.tradeoff.cap }}</text>
      <text x="630" y="360" text-anchor="middle" class="dg-b dg-violet" style="font-size:17px">{{ t.tradeoff.text }}</text>
    </DgStep>
  </svg>
</template>
