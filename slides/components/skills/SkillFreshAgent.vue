<!-- Skills, writing a skill ("A fresh agent tests the skill"). Draws the slide; the words come from the page's frontmatter `diagram:`.
  0 agent X and its window: instructions, a skill for writing skills, the whole conversation.
  Clicks: 1 the draft skill and one test prompt go to agent Y, in its own window (instructions, the two violet slabs), 2 the takeaway between the windows.
  diagram: instructions, x { cap, skill: [2], conversation: [2] }, hand { label, note }, y { cap, draft: [2], prompt: [2] }, takeaway: [2]. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t } = useDg()
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <IxGlyph kind="agent" :x="205" :y="30" :s="1.6" />
    <rect x="110" y="60" width="190" height="250" rx="12" class="dg-window" />
    <DgSlab :x="122" :y="268" :w="166" :h="30" :label="t.instructions" />
    <DgSlab :x="122" :y="214" :w="166" :h="48" :label="t.x?.skill" :size="14" :lh="18" />
    <!-- plain SVG: DgSlab centres these two lines 2 px higher -->
    <g class="dg-slab-s"><rect x="122" y="88" width="166" height="120" rx="5" /><text v-for="(l, i) in t.x?.conversation" :key="i" x="205" :y="145 + i * 20" text-anchor="middle">{{ l }}</text></g>
    <text x="205" y="334" text-anchor="middle" class="dg-cap">{{ t.x?.cap }}</text>
    <g v-click="1">
      <DgArrow d="M300 120 H554" />
      <text x="427" y="96" text-anchor="middle">{{ t.hand?.label }}</text>
      <text x="427" y="112" text-anchor="middle" class="dg-note">{{ t.hand?.note }}</text>
      <IxGlyph kind="agent" :x="663" :y="30" :s="1.6" />
      <rect x="568" y="60" width="190" height="250" rx="12" class="dg-window" />
      <DgSlab :x="580" :y="268" :w="166" :h="30" :label="t.instructions" />
      <DgSlab :x="580" :y="218" :w="166" :h="44" :label="t.y?.draft" :size="14" :lh="18" tone="violet" />
      <DgSlab :x="580" :y="168" :w="166" :h="44" :label="t.y?.prompt" :size="14" :lh="18" tone="violet" />
      <text x="663" y="334" text-anchor="middle" class="dg-cap">{{ t.y?.cap }}</text>
    </g>
    <g v-click="2">
      <text v-for="(l, i) in t.takeaway" :key="i" x="434" :y="212 + i * 28" text-anchor="middle" class="dg-serif dg-violet" style="font-size:22px">{{ l }}</text>
    </g>
  </svg>
</template>
