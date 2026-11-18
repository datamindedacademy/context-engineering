<!-- Skills, trust and limits ("Read a skill before you install it"). Draws the slide; the words come from the page's frontmatter `diagram:`.
  0 someone else's skill in a dashed frame: SKILL.md, its scripts and dependencies. The numbered badges are violet on their click, grey after.
  Clicks: 1 badge 1 on SKILL.md (the doc violet), 2 badge 2 round the scripts and dependencies,
  3 the coral paths: trip.md and the scripts go to an external address, and badge 3 with the rule.
  diagram: frame { cap, note }, skill, scripts, deps, external, doc, find. -->
<script setup lang="ts">
import { useId } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
// the coral arrowhead: DgArrow has no coral tone in this shade (#fc6b51)
const head = `skc-${useId()}`
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <defs>
      <marker :id="head" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#fc6b51" /></marker>
    </defs>
    <rect x="40" y="50" width="520" height="220" rx="16" class="dg-frame" />
    <text x="40" y="36" class="dg-cap">{{ t.frame?.cap }}</text>
    <text x="40" y="294" class="dg-note">{{ t.frame?.note }}</text>
    <IxGlyph kind="doc" :tone="clicks === 1 ? 'violet' : 'navy'" :x="160" :y="160" :s="2.6" />
    <text x="160" y="232" text-anchor="middle" class="dg-b" style="font-size:17px">{{ t.skill }}</text>
    <DgSlab :x="320" :y="110" :w="180" :h="40" :rx="6" :label="t.scripts" />
    <DgSlab :x="320" :y="160" :w="180" :h="40" :rx="6" :label="t.deps" tone="soft" />
    <g v-click="1">
      <circle cx="112" cy="102" r="16" :style="{ fill: clicks === 1 ? '#543edc' : '#b4b2c6' }" />
      <text x="112" y="108" text-anchor="middle" class="dg-b" style="fill:#fff;font-size:17px">1</text>
    </g>
    <g v-click="2">
      <rect x="312" y="102" width="196" height="106" rx="10" :style="{ fill: 'none', stroke: clicks === 2 ? '#543edc' : '#b4b2c6', strokeWidth: 2 }" />
      <circle cx="312" cy="102" r="16" :style="{ fill: clicks === 2 ? '#543edc' : '#b4b2c6' }" />
      <text x="312" y="108" text-anchor="middle" class="dg-b" style="fill:#fff;font-size:17px">2</text>
    </g>
    <g v-click="3">
      <circle cx="740" cy="170" r="34" style="fill:#fff0ec;stroke:#fc6b51;stroke-width:2" />
      <path d="M706 170 H774 M740 136 C 722 154, 722 186, 740 204 M740 136 C 758 154, 758 186, 740 204" style="fill:none;stroke:#fc6b51;stroke-width:1.5" />
      <text x="740" y="232" text-anchor="middle" class="dg-b" style="font-size:17px;fill:#c2412a">{{ t.external }}</text>
      <path d="M176 104 C 200 0, 640 0, 712 146" class="dg-line dash" style="stroke:#fc6b51" :marker-end="`url(#${head})`" />
      <path d="M500 180 H698" class="dg-line dash" style="stroke:#fc6b51" :marker-end="`url(#${head})`" />
      <DgSlab :x="392" :y="19" :w="68" :h="24" :label="t.doc" :size="14" tone="coral" />
      <circle cx="700" cy="270" r="16" style="fill:#543edc" />
      <text x="700" y="276" text-anchor="middle" class="dg-b" style="fill:#fff;font-size:17px">3</text>
      <text x="726" y="276" class="dg-b dg-violet" style="font-size:17px">{{ t.find }}</text>
    </g>
  </svg>
</template>
