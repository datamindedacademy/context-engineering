<script setup lang="ts">
// 2D embedding map. Coordinates are 0..1, y grows upward.
// The query point is the one accent of the slide. Arrows to the nearest chunks
// are navy flow arrows; the other chunks are inactive (line-off, muted).
import { computed, ref } from 'vue'
import { arrowGeometry } from '../utils/ce'

interface Point { label: string, x: number, y: number, anchor?: 'r' | 'l' | 't' | 'b', strong?: boolean }
interface Cluster { label: string, x: number, y: number }
interface Query { label: string, x: number, y: number, text?: string, anchor?: 'r' | 'l' | 't' | 'b' }

const props = withDefaults(defineProps<{
  points: Point[]
  clusters?: Cluster[]
  query?: Query
  queries?: Query[]
  k?: number
  stage?: 'points' | 'query' | 'topk'
  ring?: boolean
  list?: boolean
  scores?: boolean
  width?: number
  height?: number
}>(), { clusters: () => [], k: 3, stage: 'topk', ring: false, list: true, scores: true, width: 868, height: 320 })

const all = computed(() => props.queries?.length ? props.queries : props.query ? [props.query] : [])
const sel = ref(0)
const q = computed(() => all.value[sel.value])

const SIDE = 300
const plotW = computed(() => props.list ? props.width - SIDE - 24 : props.width)
const PAD = 22
const px = (x: number) => PAD + x * (plotW.value - 2 * PAD)
const py = (y: number) => props.height - PAD - y * (props.height - 2 * PAD)

const showQuery = computed(() => !!q.value && props.stage !== 'points')
const showTop = computed(() => !!q.value && props.stage === 'topk')

const ranked = computed(() => {
  if (!q.value) return []
  const qx = px(q.value.x)
  const qy = py(q.value.y)
  const diag = Math.hypot(plotW.value, props.height)
  return props.points
    .map((p, i) => ({ p, i, d: Math.hypot(px(p.x) - qx, py(p.y) - qy) }))
    .sort((a, b) => a.d - b.d)
    .map((r, rank) => ({ ...r, rank, score: Math.max(0, 1 - r.d / diag * 1.6) }))
})
const top = computed(() => ranked.value.slice(0, props.k))
const topIdx = computed(() => new Set(top.value.map(t => t.i)))

function labelAt(x: number, y: number, a: string) {
  return a === 'l' ? { x: x - 14, y: y + 6, anchor: 'end' }
    : a === 't' ? { x, y: y - 15, anchor: 'middle' }
      : a === 'b' ? { x, y: y + 28, anchor: 'middle' }
        : { x: x + 14, y: y + 6, anchor: 'start' }
}
const qLab = computed(() => q.value ? labelAt(px(q.value.x), py(q.value.y), q.value.anchor ?? 't') : null)

const pts = computed(() => props.points.map((p, i) => {
  const x = px(p.x)
  const y = py(p.y)
  const lab = labelAt(x, y, p.anchor ?? 'r')
  const isTop = showTop.value && topIdx.value.has(i)
  const state = !showTop.value ? 'idle' : isTop ? 'top' : 'rest'
  return { p, x, y, lab, state }
}))

const arrows = computed(() => {
  if (!showTop.value || !q.value) return []
  const qx = px(q.value.x)
  const qy = py(q.value.y)
  return top.value.filter(t => t.d > 36).map((t) => {
    const tx = px(t.p.x)
    const ty = py(t.p.y)
    const ux = (tx - qx) / t.d
    const uy = (ty - qy) / t.d
    return arrowGeometry([[qx + ux * 13, qy + uy * 13], [tx - ux * 9, ty - uy * 9]], 2, 10)
  })
})
const ringR = computed(() => top.value.length ? top.value[top.value.length - 1].d + 16 : 0)
</script>

<template>
  <div class="ce-emap" :style="{ width: `${width}px` }">
    <svg class="ce-svg" :width="plotW" :height="height" :viewBox="`0 0 ${plotW} ${height}`" role="img" aria-label="Embedding map">
      <polyline class="ce-e-axis" :points="`1,0 1,${height - 1} ${plotW},${height - 1}`" />
      <text v-for="(c, i) in clusters" :key="`c${i}`" class="ce-d-lane" :x="px(c.x)" :y="py(c.y)" text-anchor="middle">{{ c.label }}</text>
      <circle v-if="showTop && ring && q" class="ce-e-ring" :cx="px(q.x)" :cy="py(q.y)" :r="ringR" />
      <g v-for="(a, i) in arrows" :key="`a${i}`">
        <polyline class="ce-e-line" :points="a.line" />
        <polygon class="ce-e-head" :points="a.head" />
      </g>
      <g v-for="(p, i) in pts" :key="`p${i}`" :class="['ce-e-pt', p.state, { strong: p.p.strong }]">
        <circle :cx="p.x" :cy="p.y" r="7" />
        <text :x="p.lab.x" :y="p.lab.y" :text-anchor="p.lab.anchor">{{ p.p.label }}</text>
      </g>
      <g v-if="q" class="ce-e-query ce-d-fade" :class="{ 'ce-d-hidden': !showQuery }">
        <circle :cx="px(q.x)" :cy="py(q.y)" r="9" />
        <text :x="qLab!.x" :y="qLab!.y" :text-anchor="qLab!.anchor">{{ q.label }}</text>
      </g>
    </svg>
    <div v-if="list" class="ce-e-side" :style="{ width: `${SIDE}px` }">
      <template v-if="q">
        <div class="ce-e-h">Question</div>
        <div v-if="all.length > 1" class="ce-e-btns">
          <button v-for="(qq, i) in all" :key="i" :class="{ on: i === sel }" @click="sel = i">{{ qq.label }}</button>
        </div>
        <div v-if="q.text" class="ce-e-q">{{ q.text }}</div>
        <div class="ce-d-fade" :class="{ 'ce-d-hidden': !showTop }">
          <div class="ce-e-h">Nearest {{ k }} chunks</div>
          <ol class="ce-e-list">
            <li v-for="t in top" :key="t.i"><span>{{ t.p.label }}</span><i v-if="scores">{{ t.score.toFixed(2) }}</i></li>
          </ol>
        </div>
      </template>
    </div>
  </div>
</template>

<style scoped>
.ce-emap { display: flex; gap: 24px; align-items: flex-start; }
.ce-e-axis { fill: none; stroke: var(--ce-line-off); stroke-width: 2; }
.ce-e-pt circle { fill: var(--ce-ink); stroke: var(--ce-ink); stroke-width: 2; transition: fill .3s, stroke .3s; }
.ce-e-pt text { font-size: 18.4px; font-weight: 400; fill: var(--ce-ink); paint-order: stroke; stroke: var(--ce-bg); stroke-width: 7px; stroke-linejoin: round; transition: fill .3s; }
.ce-e-pt.top text, .ce-e-pt.strong text { font-weight: 700; }
.ce-e-pt.rest circle { fill: var(--ce-white); stroke: var(--ce-line-off); }
.ce-e-pt.rest text { fill: var(--ce-muted); }
.ce-e-pt.rest.strong text { fill: var(--ce-ink); }
.ce-e-pt.rest.strong circle { stroke: var(--ce-ink); }
.ce-e-query circle { fill: var(--ce-accent); }
.ce-e-query text { font-size: 18.4px; font-weight: 700; fill: var(--ce-accent); paint-order: stroke; stroke: var(--ce-bg); stroke-width: 4px; stroke-linejoin: round; }
.ce-e-line { fill: none; stroke: var(--ce-ink); stroke-width: 2; }
.ce-e-head { fill: var(--ce-ink); }
.ce-e-ring { fill: none; stroke: var(--ce-line-off); stroke-width: 2; stroke-dasharray: 5 5; }
.ce-e-side { flex: 0 0 auto; }
.ce-e-h { font-size: 20px; font-weight: 600; color: var(--ce-muted); margin: 0 0 6px; }
.ce-e-q { font-size: 22px; line-height: 1.3; margin-bottom: 16px; }
.ce-e-btns { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 12px; }
.ce-e-btns button {
  font-size: 20px; font-weight: 600; line-height: 1.2;
  padding: 6px 14px; border-radius: 6px;
  border: 2px solid var(--ce-ink); background: var(--ce-white); color: var(--ce-ink);
}
.ce-e-btns button.on { background: var(--ce-ink); color: var(--ce-white); }
.ce-e-list { list-style: decimal; padding-left: 26px !important; margin: 0; }
.ce-e-list li { font-size: 20px !important; line-height: 1.3 !important; margin-bottom: 6px !important; }
.ce-e-list li span { font-weight: 600; }
.ce-e-list li i { font-style: normal; font-size: 18.4px; color: var(--ce-muted); margin-left: 10px; }
@media (prefers-reduced-motion: reduce) {
  .ce-e-pt circle, .ce-e-pt text { transition: none; }
}
</style>
