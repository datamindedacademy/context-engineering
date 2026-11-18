<!-- Skills, trust and limits ("The window with a skill"). Draws the slide; the words come from the page's frontmatter `diagram:`.
  0 the context window with the five sections in the instructions, the bracket "read on every turn" over all of it.
  Clicks: 1 the five sections leave, the tool list and the trip request drop down, the skill description comes in, the bracket shrinks,
  the two rules on the left (violet while current, then grey); 2 the two search results fill the freed space, and the pointer to Subagents.
  diagram: rules { description: [2], script: [2] }, window, instructions, preferences, sections: [5, bottom up], tools, request,
  read, skill, small, free, results: [2, bottom up], work, workNote, next. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <g v-click="1">
      <g :style="{ fill: clicks === 1 ? '#543edc' : '#8a88a3', transition: 'fill 0.4s' }">
        <text v-for="(l, i) in t.rules?.description" :key="`d${i}`" x="30" :y="150 + i * 28" class="dg-serif" style="font-size:22px;fill:inherit">{{ l }}</text>
        <text v-for="(l, i) in t.rules?.script" :key="`s${i}`" x="30" :y="232 + i * 28" class="dg-serif" style="font-size:22px;fill:inherit">{{ l }}</text>
      </g>
    </g>
    <text x="397" y="20" text-anchor="middle" class="dg-cap">{{ t.window }}</text>
    <rect x="300" y="30" width="194" height="310" rx="12" class="dg-window" />
    <DgSlab :x="314" :y="300" :w="166" :h="28" :label="t.instructions" :tone="clicks >= 1 ? 'navy' : 'soft'" />
    <DgSlab :x="314" :y="274" :w="166" :h="22" :label="t.preferences" :size="14" :tone="clicks >= 1 ? 'navy' : 'soft'" />
    <g :style="{ opacity: clicks >= 1 ? 0 : 1, transform: clicks >= 1 ? 'translateX(60px)' : 'none', transition: 'opacity 0.6s, transform 0.6s' }">
      <DgSlab v-for="(s, i) in t.sections" :key="s" :x="314" :y="242 - i * 32" :w="166" :h="28" :label="s" :size="14" tone="soft" />
    </g>
    <g :style="{ transform: clicks >= 1 ? 'translateY(134px)' : 'none', transition: 'transform 0.7s 0.3s' }">
      <DgSlab :x="314" :y="88" :w="166" :h="22" :label="t.tools" :size="14" :tone="clicks >= 1 ? 'navy' : 'soft'" />
      <DgSlab :x="314" :y="62" :w="166" :h="22" :label="t.request" :size="14" tone="soft" />
    </g>
    <path d="M510 62 h8 V328 h-8" vector-effect="non-scaling-stroke" class="dg-line" :class="clicks === 1 ? 'v' : 'g'" :style="{ transformBox: 'fill-box', transformOrigin: 'bottom', transform: clicks >= 1 ? 'scaleY(0.4962)' : 'none', transition: 'transform 0.7s 0.3s, stroke 0.4s' }" />
    <text x="534" y="272" class="dg-b" style="font-size:17px" :style="{ fill: clicks === 1 ? '#543edc' : '#8a88a3', transition: 'fill 0.4s' }">{{ t.read }}</text>
    <g v-click="1">
      <DgSlab :x="314" :y="248" :w="166" :h="22" :label="t.skill" :size="14" :tone="clicks === 1 ? 'violet' : 'soft'" />
      <text x="534" y="294" class="dg-note">{{ t.small }}</text>
      <text v-if="clicks === 1" x="397" y="116" text-anchor="middle" class="dg-note">{{ t.free }}</text>
    </g>
    <g v-click="2">
      <DgSlab :x="314" :y="126" :w="166" :h="66" :label="t.results?.[0]" :size="14" tone="violet" />
      <DgSlab :x="314" :y="42" :w="166" :h="80" :label="t.results?.[1]" :size="14" tone="violet" />
      <path d="M510 42 h8 V192 h-8" class="dg-line v" />
      <text x="534" y="114" class="dg-b dg-violet" style="font-size:17px">{{ t.work }}</text>
      <text x="534" y="136" class="dg-note">{{ t.workNote }}</text>
      <text x="848" y="350" text-anchor="end" class="dg-cap dg-violet">{{ t.next }}</text>
    </g>
  </svg>
</template>
