<!-- Skills: the trip window (194 x 310, the Introduction's frame), shared by "The instructions grow", "The procedure moves out of the window" and "Five sections, one description".
  Draws the cap, the frame and the floor of the stack: instructions (y 300) and preferences (y 274). The rest of the stack is drawn by the slide.
  Words from the page's frontmatter `diagram:`: window (the cap), instructions, preferences.
  Props: tone: navy (default) | soft (a callback: the floor is context). -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
withDefaults(defineProps<{ tone?: 'navy' | 'soft' }>(), { tone: 'navy' })
const { t } = useDg()
</script>

<template>
  <g>
    <text x="143" y="20" text-anchor="middle" class="dg-cap">{{ t.window }}</text>
    <rect x="46" y="30" width="194" height="310" rx="12" class="dg-window" />
    <DgSlab :x="60" :y="300" :w="166" :h="28" :label="t.instructions" :tone="tone" />
    <DgSlab :x="60" :y="274" :w="166" :h="22" :label="t.preferences" :size="14" :tone="tone" />
  </g>
</template>
