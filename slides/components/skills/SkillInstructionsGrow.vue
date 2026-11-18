<!-- Skills, the problem ("The instructions grow"). Draws the slide; the words come from the page's frontmatter `diagram:`.
  The trip window from SkillWindow, with the tool list on top. Clicks: 1 the five sections grow under the tool list (violet, grey once the next click is said),
  2 a trip request, with a frame on the sections this trip doesn't need, 3 a short question instead, the frame on all five, the takeaway.
  diagram: window, instructions, preferences, tools, sections: [5, floor up], there, every, notThis, request, question: [2], takeaway. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <SkillWindow />
    <DgSlab :x="60" :y="248" :w="166" :h="22" :label="t.tools" :size="14" :style="{ transform: clicks >= 1 ? 'translateY(-160px)' : 'none', transition: 'transform 0.6s' }" />
    <DgStep :at="1">
      <SkillSections :tone="clicks === 1 ? 'violet' : 'navy'" />
      <path d="M256 114 h8 V328 h-8" class="dg-line" :class="clicks > 1 ? 'g' : 'v'" />
      <text x="280" y="236" class="dg-b" style="font-size:17px" :style="{ fill: clicks > 1 ? '#8a88a3' : '#543edc' }">{{ t.there }}</text>
      <text x="280" y="258" class="dg-note">{{ t.every }}</text>
    </DgStep>
    <DgStep :at="2">
      <g v-if="clicks === 2">
        <rect x="55" y="111.5" width="176" height="65" rx="7" class="dg-frame" />
        <path d="M232 112 L248 98 H272" class="dg-line g" />
        <text x="280" y="103" class="dg-note">{{ t.notThis }}</text>
      </g>
      <DgSlab :x="60" :y="58" :w="166" :h="26" :label="t.request" tone="violet" :style="{ opacity: clicks === 2 ? 1 : 0, transition: 'opacity 0.4s' }" />
    </DgStep>
    <DgStep :at="3">
      <rect x="55" y="111.5" width="176" height="162" rx="7" style="fill:none;stroke:#543edc;stroke-width:1.5;stroke-dasharray:6 5" />
      <DgSlab :x="60" :y="44" :w="166" :h="40" :label="t.question" :size="14" :lh="17" tone="violet" />
      <text x="330" y="180" class="dg-serif dg-violet" style="font-size:28px">{{ t.takeaway }}</text>
    </DgStep>
  </svg>
</template>
