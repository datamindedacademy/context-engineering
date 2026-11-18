<!-- Skills: the five sections of the procedure in the trip window (y 242 to 114, 32 apart, floor up), shared by "The instructions grow", "The procedure moves out of the window" and "Five sections, one description".
  Words from the page's frontmatter `diagram:`: sections: [5, floor up].
  Props: tone: navy (default) | violet | soft. A style on the component (a move or a fade) applies to the five together. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
withDefaults(defineProps<{ tone?: 'navy' | 'violet' | 'soft' }>(), { tone: 'navy' })
const { t } = useDg()
</script>

<template>
  <g>
    <DgSlab v-for="(l, i) in t.sections" :key="i" :x="60" :y="242 - i * 32" :w="166" :h="28" :label="l" :size="14" :tone="tone" />
  </g>
</template>
