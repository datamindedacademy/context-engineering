<script setup lang="ts">
// Flow arrow or relation line inside <CeDiagram>.
// points: "x,y x,y [x,y]" from the source edge to the target edge.
// The component leaves the 4 px gap at the target and draws the 10 x 10 head.
import { computed } from 'vue'
import { arrowGeometry } from '../utils/ce'
import type { Pt } from '../utils/ce'

const props = withDefaults(defineProps<{
  points: string | Pt[]
  label?: string
  off?: boolean
  relation?: boolean
  side?: 'auto' | 'above' | 'below' | 'left' | 'right'
}>(), { side: 'auto' })

const pts = computed<Pt[]>(() => typeof props.points === 'string'
  ? props.points.trim().split(/\s+/).map(p => p.split(',').map(Number) as Pt)
  : props.points)

const geo = computed(() => arrowGeometry(pts.value))
const raw = computed(() => pts.value.map(p => p.join(',')).join(' '))

// Label beside the midpoint of the longest segment.
const labelPos = computed(() => {
  let best = 0
  let len = -1
  for (let i = 0; i < pts.value.length - 1; i++) {
    const l = Math.hypot(pts.value[i + 1][0] - pts.value[i][0], pts.value[i + 1][1] - pts.value[i][1])
    if (l > len) { len = l; best = i }
  }
  const [x1, y1] = pts.value[best]
  const [x2, y2] = pts.value[best + 1]
  const mx = (x1 + x2) / 2
  const my = (y1 + y2) / 2
  const horizontal = Math.abs(x2 - x1) >= Math.abs(y2 - y1)
  const side = props.side === 'auto' ? (horizontal ? 'above' : 'right') : props.side
  if (side === 'above') return { x: mx, y: my - 9, anchor: 'middle' }
  if (side === 'below') return { x: mx, y: my + 23, anchor: 'middle' }
  if (side === 'left') return { x: mx - 10, y: my + 6, anchor: 'end' }
  return { x: mx + 10, y: my + 6, anchor: 'start' }
})
</script>

<template>
  <g :class="{ off }">
    <polyline v-if="relation" class="ce-d-rel" :points="raw" />
    <template v-else>
      <polyline class="ce-d-line" :points="geo.line" />
      <polygon class="ce-d-head" :points="geo.head" />
    </template>
    <text v-if="label" class="ce-d-note" :x="labelPos.x" :y="labelPos.y" :text-anchor="labelPos.anchor">{{ label }}</text>
  </g>
</template>
