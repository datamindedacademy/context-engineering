<!-- Introduction: the traveller's documents, a 3 x 3 pile of doc glyphs left of the window (x 104-176, y 176-252, scale 1.2).
  Shared by "Four moves" and "Your own data, just in time". No words.
  Props: lit: the docs drawn violet, by index (0-8, row by row from the top left: 0 1 2 is the top row); every other doc is grey. -->
<script setup lang="ts">
withDefaults(defineProps<{ lit?: number[] }>(), { lit: () => [] })
const DOCS = [[104, 176], [140, 176], [176, 176], [104, 214], [140, 214], [176, 214], [104, 252], [140, 252], [176, 252]]
</script>

<template>
  <g>
    <IxGlyph v-for="(d, i) in DOCS" :key="i" kind="doc" :tone="lit.includes(i) ? 'violet' : 'grey'" :x="d[0]" :y="d[1]" :s="1.2" />
  </g>
</template>
