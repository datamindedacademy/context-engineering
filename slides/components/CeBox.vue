<script setup lang="ts">
// One diagram box inside <CeDiagram>. x, y = top-left corner.
// States (design/ART-DIRECTION.md 6): idle (white fill, navy stroke),
// active (the one accent box), off (inactive: line-off stroke, muted label),
// faded (a content part that is not the point: --ce-faded fill, muted label).
// `kind` fills the box with a content-kind colour: only for objects that are that content.
import { computed } from 'vue'
import { KIND_FILL, KIND_TEXT } from '../utils/ce'

const props = withDefaults(defineProps<{
  x: number
  y: number
  w?: number
  h?: number
  label: string
  state?: 'idle' | 'active' | 'off' | 'faded'
  dashed?: boolean
  marker?: number | string
  kind?: string
}>(), { w: 140, h: 52, state: 'idle' })

const lines = computed(() => props.label.split('\n'))
const kindStyle = computed(() => props.kind && props.state === 'idle' ? { fill: KIND_FILL[props.kind], stroke: KIND_FILL[props.kind] } : undefined)
const textStyle = computed(() => props.kind && props.state === 'idle' && KIND_TEXT[props.kind] ? { fill: KIND_TEXT[props.kind] } : undefined)
</script>

<template>
  <g :class="state">
    <rect class="ce-d-box" :class="{ dashed }" :style="kindStyle" :x="x + 1" :y="y + 1" :width="w - 2" :height="h - 2" rx="8" />
    <text class="ce-d-text" :style="textStyle" :x="x + w / 2" :y="y + h / 2 + 1 - (lines.length - 1) * 12">
      <tspan v-for="(l, i) in lines" :key="i" :x="x + w / 2" :dy="i === 0 ? 0 : 24">{{ l }}</tspan>
    </text>
  </g>
  <g v-if="marker != null" class="ce-d-mark">
    <circle :cx="x + w - 1" :cy="y + 1" r="14" />
    <text :x="x + w - 1" :y="y + 2">{{ marker }}</text>
  </g>
</template>
