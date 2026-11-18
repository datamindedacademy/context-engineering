<!-- RAG, "Why not put it all in". Draws the slide; the words come from the page's frontmatter `diagram:`.
  Clicks: 1 the hotel and map reviews (violet, grey once the next one is said), 2 all the travel documents on top, past the window, 3 the rule of thumb.
  diagram: window: [2], base: [5, bottom up], reviews: [2, bottom up], reviewsNote: [2], docs, docsNote: [2], rule: [2], above. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t } = useDg()
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <rect x="110" y="80" width="220" height="258" rx="12" class="dg-window" />
    <text v-for="(l, i) in t.window" :key="i" x="98" :y="316 + i * 18" text-anchor="end" class="dg-cap">{{ l }}</text>
    <DgSlab v-for="(l, i) in t.base" :key="i" :x="122" :y="302 - i * 28" :w="196" :h="24" :label="l" tone="soft" />

    <DgStep :at="1" v-slot="{ past }">
      <DgSlab v-for="(l, i) in t.reviews" :key="i" :x="122" :y="158 - i * 32" :w="196" :h="28" :label="l" :tone="past ? 'soft' : 'violet'" />
      <DgArrow d="M346 128 h8 V184 h-8" :tone="past ? 'grey' : 'violet'" :head="false" />
      <text v-for="(l, i) in t.reviewsNote" :key="i" x="370" :y="150 + i * 20" class="dg-note">{{ l }}</text>
    </DgStep>

    <DgStep :at="2" v-slot="{ past }">
      <!-- the label sits high in the box, above the window's top edge, so it is drawn by hand -->
      <g :class="past ? 'dg-slab-s' : 'dg-slab-v'">
        <rect x="122" y="2" width="196" height="118" rx="5" /><text x="220" y="52" text-anchor="middle">{{ t.docs }}</text>
      </g>
      <rect x="110" y="80" width="220" height="258" rx="12" class="dg-window" style="fill:none" />
      <DgArrow d="M346 4 h8 V118 h-8" :tone="past ? 'grey' : 'violet'" :head="false" />
      <text v-for="(l, i) in t.docsNote" :key="i" x="370" :y="38 + i * 20" class="dg-note">{{ l }}</text>
    </DgStep>

    <DgStep :at="3">
      <text v-for="(l, i) in t.rule" :key="i" x="560" :y="206 + i * 32" class="dg-serif dg-violet">{{ l }}</text>
      <text x="560" y="278" class="dg-serif" style="fill:#8a88a3">{{ t.above }}</text>
    </DgStep>
  </svg>
</template>
