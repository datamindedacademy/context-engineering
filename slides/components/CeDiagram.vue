<script setup lang="ts">
// SVG canvas for house diagrams (ART-DIRECTION 5.1).
// 1 unit = 1 px: the viewBox width equals the rendered width.
withDefaults(defineProps<{ height: number, width?: number, label?: string }>(), { width: 868 })
</script>

<template>
  <svg class="ce-svg ce-diagram" :width="width" :height="height" :viewBox="`0 0 ${width} ${height}`" role="img" :aria-label="label || 'Diagram'">
    <slot />
  </svg>
</template>
