<script setup lang="ts">
// The budget picture as a Heads-up meter (design/ART-DIRECTION.md 2.3 to 2.8).
// Full width, fixed geometry: the same position and size on every slide.
// See BUILD-NOTES.md for the props and the scheme.
import { computed } from 'vue'
import { arrowGeometry, KIND_FILL, KIND_TEXT, monoWidth, textWidth } from '../utils/ce'
import type { Pt } from '../utils/ce'

interface Seg {
  id?: string
  kind: string
  label?: string
  count?: string
  tokens?: number
  flex?: number
  part?: 'fixed' | 'growing'
  at?: number
  outside?: boolean | string
}
interface Item {
  label: string
  into?: string
  x?: number
  arrow?: 'in' | 'out' | 'both' | 'none'
  arrowLabel?: string | string[]
  shape?: 'box' | 'file' | 'store'
  off?: boolean
  at?: number
  note?: string
  labelSide?: 'left' | 'right'
}

// The canonical seven parts. Labels use kind words where the full term does
// not fit inside the part at 24 px.
const BUDGET: Seg[] = [
  { id: 'system', kind: 'instructions', label: 'System\nprompt', flex: 1.05, part: 'fixed' },
  { id: 'tools', kind: 'tools', label: 'Tools', flex: 0.85, part: 'fixed' },
  { id: 'instructions', kind: 'instructions', label: 'Instruction\nfiles', flex: 1.25, part: 'fixed' },
  { id: 'skills', kind: 'skills', label: 'Skills', flex: 0.85, part: 'fixed' },
  { id: 'messages', kind: 'user', label: 'Messages', flex: 1.2, part: 'growing' },
  { id: 'results', kind: 'results', label: 'Tool results\n+ docs', flex: 1.5, part: 'growing' },
  { id: 'free', kind: 'free', label: 'Free', flex: 1.3 },
]

const props = withDefaults(defineProps<{
  segments?: Seg[]
  preset?: 'budget'
  add?: Seg[]
  set?: Record<string, Partial<Seg>>
  compact?: string | string[]
  partLabels?: Record<string, string>
  title?: string
  capacity?: number
  capacityText?: string
  highlight?: string | string[]
  clicks?: number
  build?: 'parts' | 'segments'
  items?: Item[]
  pair?: boolean
  ghost?: number
  ghostAt?: number
  ghostFrom?: string
  ring?: boolean
}>(), {
  clicks: 99,
  pair: false,
  ghostAt: 0,
  ring: true,
})

const W = 868
const GAP = 3
const PAD = 14
const FS = 24
const LH = 29
const meterH = computed(() => props.pair ? 96 : 150)
const meterY = computed(() => props.pair ? 28 : 74)
const H = computed(() => props.pair ? 124 : 262)
const headY = computed(() => meterY.value - (props.pair ? 8 : 16))

const fmt = (n: number) => n >= 1000 ? `${Math.round(n / 100) / 10}k`.replace('.0k', 'k') : `${n}`

const compactParts = computed(() => props.compact ? ([] as string[]).concat(props.compact) : [])

const segs = computed<Seg[]>(() => {
  let list: Seg[] = props.segments ? props.segments.map(s => ({ ...s })) : BUDGET.map(s => ({ ...s }))
  list.forEach((s) => {
    const patch = s.id ? props.set?.[s.id] : undefined
    if (patch) Object.assign(s, patch)
  })
  // compact: the parts of a group merge into one faded part ("Fixed part").
  for (const p of compactParts.value) {
    const idx = list.map((s, i) => (s.part === p ? i : -1)).filter(i => i >= 0)
    if (!idx.length) continue
    const names: Record<string, string> = { fixed: 'Fixed part', growing: 'Growing part', ...(props.partLabels ?? {}) }
    const flex = idx.reduce((sum, i) => sum + (list[i].flex ?? 1), 0) * 0.45
    const merged: Seg = { id: p, kind: 'other', label: names[p] ?? p, flex, part: p as Seg['part'], at: list[idx[0]].at }
    list = [...list.slice(0, idx[0]), merged, ...list.filter((_, i) => i > idx[0] && !idx.includes(i))]
  }
  if (props.add?.length) {
    const fi = list.findIndex(s => s.kind === 'free')
    const extra = props.add.reduce((sum, s) => sum + (s.flex ?? s.tokens ?? 1), 0)
    if (fi >= 0) {
      const free = list[fi]
      if (free.flex != null) free.flex = Math.max(0.3, free.flex - extra)
      list.splice(fi, 0, ...props.add.map(s => ({ part: 'growing' as const, ...s })))
    }
    else {
      list = list.concat(props.add)
    }
  }
  if (props.capacity && !list.some(s => s.kind === 'free')) {
    const used = list.reduce((sum, s) => sum + (s.tokens ?? 0), 0)
    if (used < props.capacity)
      list.push({ id: 'free', kind: 'free', label: `${fmt(props.capacity - used)} free`, tokens: props.capacity - used })
  }
  if (props.build === 'parts')
    list.forEach((s) => { s.at ??= s.part === 'fixed' ? 0 : s.part === 'growing' ? 1 : 2 })
  else if (props.build === 'segments')
    list.forEach((s, i) => { s.at ??= i })
  return list
})

const headRight = computed(() => {
  if (props.capacityText) return props.capacityText
  if (!props.capacity) return ''
  const used = segs.value.filter(s => s.kind !== 'free').reduce((sum, s) => sum + (s.tokens ?? 0), 0)
  return `${Math.round(used / props.capacity * 100)}% full`
})

const hl = computed(() => props.highlight == null || props.highlight === '' ? [] : ([] as string[]).concat(props.highlight))
// An id wins: "instructions" means the part with that id, not every part of that kind.
const isHl = (s: Seg) => hl.value.some(h => segs.value.some(o => o.id === h)
  ? h === s.id
  : h === s.kind || h === s.part || h === s.label)
const anyHl = computed(() => hl.value.length > 0)

const lines = (s: Seg) => (s.label ?? '').split('\n')
const labelNeed = (s: Seg) => {
  if (!s.label || s.outside === true) return 0
  const nameW = Math.max(...lines(s).map(l => s.kind === 'free' ? textWidth(l, 20, 600) : textWidth(l, FS, 600)))
  const countW = s.count ? monoWidth(s.count, 30) : 0
  return Math.max(nameW, countW) + 2 * PAD
}

// Horizontal layout: weights, then widen parts until their label fits.
const layout = computed(() => {
  const n = segs.value.length
  const inner = W - GAP * (n - 1)
  const weights = segs.value.map(s => Math.max(0.0001, s.flex ?? s.tokens ?? 1))
  const total = weights.reduce((a, b) => a + b, 0)
  let widths = weights.map(w => w / total * inner)
  const MIN = 10
  widths = widths.map(w => Math.max(MIN, w))
  const orig = [...widths]
  const flexMode = segs.value.some(s => s.flex != null)
  const need = segs.value.map(s => (flexMode && s.flex != null ? labelNeed(s) : 0))
  const needSum = () => need.reduce((a, b) => a + Math.max(b, MIN), 0)
  // Not enough room for every label: the free-space label goes first, then
  // the labels of the narrowest parts.
  while (needSum() > inner) {
    let drop = need.findIndex((v, i) => v > 0 && segs.value[i].kind === 'free')
    if (drop < 0) need.forEach((v, i) => { if (v > 0 && (drop < 0 || widths[i] < widths[drop])) drop = i })
    if (drop < 0) break
    need[drop] = 0
  }
  if (need.some(v => v > 0)) {
    for (let pass = 0; pass < 6; pass++) {
      const lack = widths.reduce((a, w, i) => a + Math.max(0, need[i] - w), 0)
      if (lack < 0.5) break
      // A part without a label keeps at least 60 % of its width; free space gives first.
      const floor = (i: number) => need[i] > 0 ? need[i] : segs.value[i].kind === 'free' ? MIN : Math.max(MIN, orig[i] * 0.6)
      const slack = widths.map((w, i) => Math.max(0, w - floor(i)) * (segs.value[i].kind === 'free' ? 3 : 1))
      const slackSum = slack.reduce((a, b) => a + b, 0)
      if (slackSum <= 0) break
      const take = Math.min(1, lack / slackSum)
      widths = widths.map((w, i) => w < need[i] ? need[i] : w - Math.min(w - floor(i), slack[i] * take))
      const sum = widths.reduce((a, b) => a + b, 0)
      widths = widths.map(w => w / sum * inner)
    }
  }
  let x = 0
  return segs.value.map((s, i) => {
    const seg = { s, i, x, w: widths[i], cx: x + widths[i] / 2 }
    x += widths[i] + GAP
    return seg
  })
})

const shown = (at?: number) => (at ?? 0) <= props.clicks

const hlCount = computed(() => segs.value.filter(s => s.kind !== 'free' && isHl(s)).length)
const view = computed(() => layout.value.map((g) => {
  const s = g.s
  const free = s.kind === 'free'
  const merged = s.kind === 'other'
  const strong = !free && !merged && (!anyHl.value || isHl(s))
  const ls = lines(s)
  const fits = !!s.label && s.outside !== true && g.w >= labelNeed(s) - 0.5
  return {
    ...g, free, strong,
    ring: props.ring && hlCount.value === 1 && isHl(s) && !free,
    lines: ls,
    fits,
    visible: shown(s.at),
    fill: free ? 'none' : strong ? (KIND_FILL[s.kind] ?? 'var(--ce-faded)') : 'var(--ce-faded)',
    color: free ? 'var(--ce-muted)' : strong ? (KIND_TEXT[s.kind] ?? 'var(--ce-ink)') : 'var(--ce-muted)',
    mono: free && /^\d/.test(s.label ?? ''),
  }
}))

// Text block inside a part: name lines, then the count. Centred vertically.
const textTop = (v: { lines: string[], s: Seg }) => {
  const h = v.lines.length * LH + (v.s.count ? 36 : 0)
  return meterY.value + meterH.value / 2 - h / 2
}

// The one outside label: above the meter, joined by one straight line.
const outsideLabel = computed(() => {
  const v = view.value.find(o => o.s.outside)
  if (!v) return null
  const text = typeof v.s.outside === 'string' ? v.s.outside : (v.s.label ?? '').replace('\n', ' ')
  const tw = textWidth(text, 20, 600)
  const right = v.cx + 10 + tw > W
  return {
    v, text,
    x: right ? v.cx - 10 : v.cx + 10,
    anchor: right ? 'end' : 'start',
    y: headY.value,
    y1: headY.value - 16,
    y2: meterY.value - 2,
  }
})

// The ghost runs from the start of `ghostFrom` (or the meter start) to the old extent.
const ghostX = computed(() => {
  const g = props.ghostFrom ? layout.value.find(o => o.s.id === props.ghostFrom) : undefined
  return g ? g.x : 0
})
const ghostW = computed(() => props.ghost != null ? Math.max(0, Math.min(1, props.ghost)) * W - ghostX.value : 0)

// Items: things outside the window, in the row above the meter (hero only).
const ITEM_Y = 4
const ITEM_H = 44
const itemsView = computed(() => (props.items ?? []).map((it) => {
  const w = Math.max(96, textWidth(it.label, 20, 600) + 32)
  const target = it.into
    ? view.value.find(g => g.s.id === it.into) ?? view.value.find(g => g.s.label === it.into || g.s.kind === it.into)
    : undefined
  const tx = target ? target.cx : undefined
  const cx = Math.max(w / 2 + 1, Math.min(W - w / 2 - 1, it.x ?? tx ?? W / 2))
  const x = cx - w / 2
  const y = ITEM_Y
  const boxBottom = y + ITEM_H
  const mode = it.off ? 'none' : (it.arrow ?? (target ? 'in' : 'none'))
  const arrows: { line: string, head: string }[] = []
  const labels: { x: number, y: number, text: string, anchor: string }[] = []
  const al = ([] as string[]).concat(it.arrowLabel ?? [])
  const top = meterY.value
  if (target && tx != null && mode !== 'none') {
    const straight = Math.abs(cx - tx) <= w / 2 - 14
    const base = straight ? tx : cx
    const bendY = (boxBottom + top) / 2
    const path = (ax: number, bx: number): Pt[] => straight
      ? [[ax, boxBottom], [ax, top]]
      : [[ax, boxBottom], [ax, bendY], [bx, bendY], [bx, top]]
    const midY = (boxBottom + top) / 2 + 6
    if (mode === 'both') {
      arrows.push(arrowGeometry(path(base - 12, tx - 12).reverse() as Pt[], 3, 9))
      arrows.push(arrowGeometry(path(base + 12, tx + 12), 3, 9))
      if (al[0]) labels.push({ x: base - 24, y: midY, text: al[0], anchor: 'end' })
      if (al[1]) labels.push({ x: base + 24, y: midY, text: al[1], anchor: 'start' })
    }
    else {
      const pts = path(base, tx)
      arrows.push(arrowGeometry(mode === 'out' ? pts.reverse() as Pt[] : pts, 3, 9))
      if (al[0]) {
        const right = it.labelSide !== 'left' && base + 12 + textWidth(al[0], 18.4, 400) <= W
        labels.push({ x: right ? base + 12 : base - 12, y: midY, text: al[0], anchor: right ? 'start' : 'end' })
      }
    }
  }
  const noteW = it.note ? textWidth(it.note, 18.4, 400) : 0
  const noteRight = x + w + 10 + noteW <= W
  return {
    it, x, y, w, cx, arrows, labels,
    noteX: noteRight ? x + w + 10 : x - 10,
    noteAnchor: noteRight ? 'start' : 'end',
    visible: shown(it.at),
    stroke: it.off ? 'var(--ce-line-off)' : 'var(--ce-ink)',
    color: it.off ? 'var(--ce-muted)' : 'var(--ce-ink)',
  }
}))

function filePath(x: number, y: number, w: number) {
  const f = 12
  const h = ITEM_H
  return `M${x + 6},${y} H${x + w - f} L${x + w},${y + f} V${y + h - 6} a6,6 0 0 1 -6,6 H${x + 6} a6,6 0 0 1 -6,-6 V${y + 6} a6,6 0 0 1 6,-6 Z M${x + w - f},${y} V${y + f} H${x + w}`
}
function storePath(x: number, y: number, w: number) {
  const r = 7
  const h = ITEM_H
  return `M${x},${y + r} a${w / 2},${r} 0 0 1 ${w},0 V${y + h - r} a${w / 2},${r} 0 0 1 ${-w},0 Z M${x},${y + r} a${w / 2},${r} 0 0 0 ${w},0`
}
const rx = (w: number) => Math.min(10, w / 2)
</script>

<template>
  <svg
    class="ce-svg ce-meter" :class="{ pair }"
    :width="W" :height="H" :viewBox="`0 0 ${W} ${H}`"
    role="img" :aria-label="title || 'Context window'"
  >
    <!-- header: diagram name, then a muted note -->
    <text v-if="title || headRight" x="0" :y="headY" class="ce-m-head">
      <tspan v-if="title" class="ce-m-title">{{ title }}</tspan>
      <tspan v-if="title && headRight" class="ce-m-cap"> · </tspan>
      <tspan v-if="headRight" class="ce-m-cap">{{ headRight }}</tspan>
    </text>

    <!-- capacity: the track -->
    <rect x="0" :y="meterY" :width="W" :height="meterH" rx="14" class="ce-m-track" />

    <!-- parts -->
    <g v-for="v in view" :key="`s${v.i}`" class="ce-d-fade" :class="{ 'ce-d-hidden': !v.visible }">
      <rect
        v-if="!v.free" class="ce-m-part" :x="v.x" :y="meterY" :width="Math.max(1, v.w)" :height="meterH"
        :rx="rx(v.w)" :style="{ fill: v.fill }"
      />
      <rect
        v-if="v.ring" class="ce-m-ring"
        :x="v.x - 1.25" :y="meterY - 1.25" :width="v.w + 2.5" :height="meterH + 2.5" :rx="rx(v.w) + 1.25"
      />
      <template v-if="v.fits">
        <text
          v-if="v.free" class="ce-m-free" :class="{ mono: v.mono }" :style="{ fill: v.color }"
          :x="v.cx" :y="meterY + meterH / 2"
        >{{ v.lines.join(' ') }}</text>
        <template v-else>
          <text class="ce-m-name" :style="{ fill: v.color }" :x="v.x + PAD" :y="textTop(v)">
            <tspan v-for="(l, li) in v.lines" :key="li" :x="v.x + PAD" :dy="li === 0 ? 0 : LH">{{ l }}</tspan>
          </text>
          <text
            v-if="v.s.count" class="ce-m-count" :style="{ fill: v.color }"
            :x="v.x + PAD" :y="textTop(v) + v.lines.length * LH + 4"
          >{{ v.s.count }}</text>
        </template>
      </template>
    </g>

    <!-- ghost: the old extent as an outline -->
    <rect
      v-if="ghost != null" class="ce-m-ghost ce-d-fade" :class="{ 'ce-d-hidden': clicks < ghostAt }"
      :x="ghostX + 1" :y="meterY + 1" :width="Math.max(2, ghostW - 2)" :height="meterH - 2" rx="10"
    />

    <!-- the one outside label -->
    <g v-if="outsideLabel" class="ce-d-fade" :class="{ 'ce-d-hidden': !outsideLabel.v.visible }">
      <line class="ce-m-leader" :x1="outsideLabel.v.cx" :x2="outsideLabel.v.cx" :y1="outsideLabel.y1" :y2="outsideLabel.y2" />
      <text class="ce-m-out" :x="outsideLabel.x" :y="outsideLabel.y" :text-anchor="outsideLabel.anchor">{{ outsideLabel.text }}</text>
    </g>

    <!-- items outside the window, above the meter -->
    <g v-for="(v, i) in itemsView" :key="`i${i}`" class="ce-d-fade" :class="{ 'ce-d-hidden': !v.visible }">
      <g v-for="(a, ai) in v.arrows" :key="ai">
        <polyline class="ce-d-line" :points="a.line" />
        <polygon class="ce-d-head" :points="a.head" />
      </g>
      <text v-for="(l, li) in v.labels" :key="`l${li}`" class="ce-d-note" :x="l.x" :y="l.y" :text-anchor="l.anchor">{{ l.text }}</text>
      <path v-if="v.it.shape === 'file'" :d="filePath(v.x, v.y, v.w)" class="ce-m-item" :style="{ stroke: v.stroke }" />
      <path v-else-if="v.it.shape === 'store'" :d="storePath(v.x, v.y, v.w)" class="ce-m-item" :style="{ stroke: v.stroke }" />
      <rect v-else :x="v.x" :y="v.y" :width="v.w" :height="ITEM_H" rx="8" class="ce-m-item" :style="{ stroke: v.stroke }" />
      <text class="ce-m-itemtext" :x="v.cx" :y="v.y + ITEM_H / 2 + (v.it.shape === 'store' ? 4 : 1)" :style="{ fill: v.color }">{{ v.it.label }}</text>
      <text v-if="v.it.note" class="ce-d-note" :x="v.noteX" :y="v.y + ITEM_H / 2 + 6" :text-anchor="v.noteAnchor">{{ v.it.note }}</text>
    </g>
  </svg>
</template>

<style scoped>
.ce-m-head { font-size: 20px; dominant-baseline: auto; }
.ce-m-title { font-weight: 600; fill: var(--ce-ink); }
.ce-m-cap { font-weight: 400; fill: var(--ce-muted); }
.ce-m-track { fill: var(--ce-track); }
.ce-m-part { transition: fill var(--ce-dur-fade); }
.ce-m-ring { fill: none; stroke: var(--ce-focus); stroke-width: var(--ce-focus-w); }
.ce-m-name { font-size: 24px; font-weight: 600; dominant-baseline: hanging; transition: fill var(--ce-dur-fade); }
.ce-m-count { font-family: var(--ce-font-num); font-size: 30px; font-weight: 700; dominant-baseline: hanging; }
.ce-m-free { font-size: 20px; font-weight: 600; text-anchor: middle; dominant-baseline: central; }
.ce-m-free.mono { font-family: var(--ce-font-num); font-weight: 500; }
.ce-m-ghost { fill: none; stroke: var(--ce-line-off); stroke-width: 2; }
.ce-m-leader { stroke: var(--ce-ink); stroke-width: 2; }
.ce-m-out { font-size: 20px; font-weight: 600; fill: var(--ce-ink); }
.ce-m-item { fill: var(--ce-white); stroke-width: 2; stroke-linejoin: round; }
.ce-m-itemtext { font-size: 20px; font-weight: 600; text-anchor: middle; dominant-baseline: central; }
@media (prefers-reduced-motion: reduce) {
  .ce-m-part, .ce-m-name { transition: none; }
}
</style>
