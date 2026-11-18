<!-- Introduction: the context window of the four moves, shared by "Four moves" and "Your own data, just in time".
  Draws the cap above the window, the window (grey outline, x 344-524, y 50-282) and the three slabs at its floor: instructions, tool list, question.
  Words from the page's frontmatter `diagram:`: window { cap, base: [3, bottom up] }.
  Props: qy, qh: the top and height of the question slab (default 186 and 22). -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
withDefaults(defineProps<{ qy?: number, qh?: number }>(), { qy: 186, qh: 22 })
const { t } = useDg()
</script>

<template>
  <g>
    <text x="434" y="36" text-anchor="middle" class="dg-cap">{{ t.window.cap }}</text>
    <rect x="344" y="50" width="180" height="232" rx="12" class="dg-window" style="stroke:#b4b2c6" />
    <DgSlab :x="356" :y="244" :w="156" :h="28" tone="soft" :label="t.window.base[0]" />
    <DgSlab :x="356" :y="212" :w="156" :h="28" tone="soft" :label="t.window.base[1]" />
    <DgSlab :x="356" :y="qy" :w="156" :h="qh" tone="soft" :label="t.window.base[2]" />
  </g>
</template>
