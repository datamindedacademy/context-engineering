<script setup lang="ts">
// The RAG pipeline anchor. Fixed geometry on 868 px, the same on every slide.
// Box grammar from design/ART-DIRECTION.md 6: white boxes with a navy stroke;
// `step` = the boxes of this step at full strength; `active` = the one box in
// the accent; every other box is inactive (line-off stroke, muted label).
import { computed } from 'vue'
import { arrowGeometry } from '../utils/ce'
import type { Pt } from '../utils/ce'

const props = withDefaults(defineProps<{
  active?: string | string[]
  step?: string[]
  markers?: Record<string, number>
  variant?: 'default' | 'hybrid'
  omit?: string[]
  labels?: Record<string, string>
}>(), {
  active: () => [],
  step: () => [],
  markers: () => ({}),
  variant: 'default',
  omit: () => [],
  labels: () => ({}),
})

const W = 868
const BW = 106
const BH = 52
const STEP = (W - BW) / 6
const Y1 = 34
const Y2 = Y1 + BH + 52
const Y3 = Y2 + BH + 14
const colX = (c: number) => (c - 1) * STEP

const hybrid = computed(() => props.variant === 'hybrid')

const NAMES: Record<string, string> = {
  documents: 'Docs', parse: 'Parse', chunk: 'Chunk', embedDocs: 'Embed', store: 'Store',
  question: 'Question', embedQuery: 'Embed', search: 'Search', rerank: 'Rerank',
  merge: 'Merge', keyword: 'Keyword', generate: 'Generate',
}
const GROUPS: Record<string, string[]> = {
  index: ['documents', 'parse', 'chunk', 'embedDocs', 'store'],
  query: ['question', 'embedQuery', 'search', 'keyword', 'merge', 'rerank', 'generate'],
}

const expand = (list: string | string[]) => new Set(([] as string[]).concat(list).flatMap(a => GROUPS[a] ?? [a]))
const activeSet = computed(() => expand(props.active))
const stepSet = computed(() => expand(props.step))
const anyFocus = computed(() => activeSet.value.size + stepSet.value.size > 0)

const boxes = computed(() => {
  const defs: { name: string, col: number, y: number, dashed?: boolean }[] = [
    { name: 'documents', col: 1, y: Y1 },
    { name: 'parse', col: 2, y: Y1 },
    { name: 'chunk', col: 3, y: Y1 },
    { name: 'embedDocs', col: 4, y: Y1 },
    { name: 'store', col: 5, y: Y1 },
    { name: 'question', col: 3, y: Y2 },
    { name: 'embedQuery', col: 4, y: Y2 },
    { name: 'search', col: 5, y: Y2 },
    hybrid.value ? { name: 'merge', col: 6, y: Y2 } : { name: 'rerank', col: 6, y: Y2, dashed: true },
    { name: 'generate', col: 7, y: Y2 },
  ]
  if (hybrid.value) defs.push({ name: 'keyword', col: 5, y: Y3 })
  return defs.filter(d => !props.omit.includes(d.name)).map((d) => {
    const state = activeSet.value.has(d.name) ? 'active' : stepSet.value.has(d.name) || !anyFocus.value ? 'idle' : 'off'
    return {
      ...d, state,
      x: colX(d.col),
      cx: colX(d.col) + BW / 2,
      label: props.labels[d.name] ?? NAMES[d.name],
      marker: props.markers[d.name],
    }
  })
})
const box = (name: string) => boxes.value.find(b => b.name === name)

const arrows = computed(() => {
  const res: { line: string, head: string, off: boolean }[] = []
  const link = (a: string | undefined, b: string | undefined, pts: (pa: any, pb: any) => Pt[]) => {
    const pa = a ? box(a) : undefined
    const pb = b ? box(b) : undefined
    if ((a && !pa) || (b && !pb)) return
    const off = pa?.state === 'off' || pb?.state === 'off'
    res.push({ ...arrowGeometry(pts(pa, pb)), off })
  }
  const row = (names: string[]) => {
    const present = names.filter(n => box(n))
    for (let i = 0; i < present.length - 1; i++)
      link(present[i], present[i + 1], (a, b) => [[a.x + BW, a.y + BH / 2], [b.x, b.y + BH / 2]])
  }
  row(GROUPS.index)
  row(['question', 'embedQuery', 'search', hybrid.value ? 'merge' : 'rerank', 'generate'])
  link('store', 'search', (a, b) => [[a.cx, a.y + BH], [b.cx, b.y]])
  if (hybrid.value) {
    link('question', 'keyword', (a, b) => [[a.cx, a.y + BH], [a.cx, b.y + BH / 2], [b.x, b.y + BH / 2]])
    link('keyword', 'merge', (a, b) => [[a.x + BW, a.y + BH / 2], [b.cx, a.y + BH / 2], [b.cx, b.y + BH]])
  }
  link('generate', undefined, a => [[a.cx, a.y + BH], [a.cx, a.y + BH + 26]])
  return res
})

const sameModel = computed(() => {
  const a = box('embedDocs')
  const b = box('embedQuery')
  return a && b ? { x: a.cx, y1: a.y + BH + 3, y2: b.y - 3 } : null
})
const storeSearch = computed(() => box('store') && box('search'))
const gen = computed(() => box('generate'))

// The query lane label sits left of row 2 (columns 1 and 2 are empty there).
const H = computed(() => hybrid.value ? Y3 + BH + 4 : Y2 + BH + 32)
</script>

<template>
  <svg class="ce-svg ce-rag" :width="W" :height="H" :viewBox="`0 0 ${W} ${H}`" role="img" aria-label="RAG pipeline: index row and query row">
    <text class="ce-d-lane" x="0" y="16">Index · once, when documents change</text>
    <text class="ce-d-lane" x="0" :y="Y2 + BH / 2 + 6">Query · on every question</text>

    <g v-for="(a, i) in arrows" :key="`a${i}`" :class="{ off: a.off }">
      <polyline class="ce-d-line" :points="a.line" />
      <polygon class="ce-d-head" :points="a.head" />
    </g>

    <template v-if="sameModel">
      <line class="ce-d-rel" :x1="sameModel.x" :x2="sameModel.x" :y1="sameModel.y1" :y2="sameModel.y2" />
      <text class="ce-d-note" :x="sameModel.x - 10" :y="(sameModel.y1 + sameModel.y2) / 2 + 6" text-anchor="end">same model</text>
    </template>
    <text v-if="storeSearch" class="ce-d-note" :x="colX(5) + BW / 2 + 10" :y="Y1 + BH + 30">nearest chunks</text>
    <text v-if="gen" class="ce-d-note" :x="hybrid ? W : gen.cx - 12" :y="hybrid ? Y2 + BH + 50 : Y2 + BH + 24" text-anchor="end">answer + sources</text>

    <g v-for="b in boxes" :key="b.name" :class="b.state">
      <rect class="ce-d-box" :class="{ dashed: b.dashed }" :x="b.x + 1" :y="b.y + 1" :width="BW - 2" :height="BH - 2" rx="8" />
      <text class="ce-d-text" :x="b.cx" :y="b.y + BH / 2 + 1">{{ b.label }}</text>
    </g>
    <g v-for="b in boxes.filter(b => b.marker)" :key="`m${b.name}`" class="ce-d-mark">
      <circle :cx="b.x + BW - 1" :cy="b.y + 1" r="14" />
      <text :x="b.x + BW - 1" :y="b.y + 2">{{ b.marker }}</text>
    </g>
  </svg>
</template>
