<!-- Introduction: the context window's stack of slabs, bottom up (instructions, tool list, trip request, search_flights, search result, search_hotels, search result).
  Shared by "Every turn, the model rereads everything" (one stack per turn), "The window has a fixed size" and "Context engineering".
  Words from the page's frontmatter `diagram:`: stack: [7, bottom up]. The two tool-call rows (search_flights, search_hotels) are 13px.
  Props: x, w: the column. base: y of the bottom slab (310; the others sit above it at fixed offsets). n: rows drawn, from the bottom (7).
  tones: one DgSlab tone per row (navy | violet | soft), or one tone for all (soft). -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
type Tone = 'navy' | 'violet' | 'soft'
const p = withDefaults(defineProps<{ x?: number, w?: number, base?: number, n?: number, tones?: Tone | Tone[] }>(), { x: 60, w: 166, base: 310, n: 7, tones: 'soft' })
const { t } = useDg()
// each row: offset of its top from `base`, height, small text (13px)
const ROWS = [{ dy: 0, h: 24 }, { dy: -28, h: 24 }, { dy: -54, h: 22 }, { dy: -76, h: 18, small: true }, { dy: -116, h: 36 }, { dy: -138, h: 18, small: true }, { dy: -208, h: 66 }]
const tone = (i: number) => (Array.isArray(p.tones) ? p.tones[i] : p.tones)
</script>

<template>
  <g>
    <DgSlab v-for="(r, i) in ROWS.slice(0, n)" :key="i" :x="x" :y="base + r.dy" :w="w" :h="r.h" :label="t.stack[i]" :size="r.small ? 13 : undefined" :tone="tone(i)" />
  </g>
</template>
