<script setup lang="ts">
// Third-party figure (ART-DIRECTION.md 6). No caption: the citation goes in the
// `.ce-source` footnote row. Inside `.ce-visual` the picture takes the largest
// size that fits the visual band (262 px with a takeaway, 344 px without).
// `width` (max 868) and `height` are upper limits.
import { computed } from 'vue'

const props = defineProps<{ src: string, alt: string, height?: number, width?: number }>()
const style = computed(() => ({
  width: '100%',
  maxWidth: `${Math.min(868, props.width ?? 868)}px`,
  height: props.height ? `min(${props.height}px, var(--ce-band-h, 344px))` : 'var(--ce-band-h, 344px)',
  objectFit: 'contain' as const,
}))
</script>

<template>
  <figure class="ce-figure">
    <img :src="src" :alt="alt" :style="style">
  </figure>
</template>
