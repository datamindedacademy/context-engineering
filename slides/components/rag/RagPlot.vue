<!-- RAG, the plot of the embedding slides ("An embedding turns a text into a vector", "Texts with a similar meaning have similar vectors"): a Cartesian plane, the x axis and the y axis crossing at zero like a plus, each with an arrow, tick marks and tick values, and texts as points. The two numbers of a point are the two PCA directions of the exercise notebook (step 2), so the plot is the one the room draws in the notebook. Use it inside <svg class="dg">.
  x, y, w, h: the plot area (zero is in its middle). points: [{ label, vx, vy, side: 'r' | 'l', dy (moves the label up or down), tone: navy | violet | grey, guides (dashed lines to both axes), coords (the two numbers after the label) }]. plain: true hides the tick values (the tick marks stay). bare: true draws no axes at all, only a pale panel (for a drawing of an idea, where the numbers do not matter). Each label has a white outline, so it stays readable over an axis. The ranges are fixed and symmetric: x from -0.5 to 0.5, y from -0.4 to 0.4. Anything between the tags is drawn over the plot; the slot gets px and py, the functions from a value to a position. -->
<script setup lang="ts">
const p = defineProps<{ x: number, y: number, w: number, h: number, points: { label: string, vx: number, vy: number, side?: 'r' | 'l', dy?: number, tone?: 'navy' | 'violet' | 'grey', guides?: boolean, coords?: boolean }[], plain?: boolean, bare?: boolean }>()
const XR = [-0.5, 0.5], YR = [-0.4, 0.4]
const px = (v: number) => p.x + ((v - XR[0]) / (XR[1] - XR[0])) * p.w
const py = (v: number) => p.y + ((YR[1] - v) / (YR[1] - YR[0])) * p.h
const INK = { navy: '#080635', violet: '#543edc', grey: '#b4b2c6' }
const XT = [-0.4, -0.2, 0.2, 0.4], YT = [-0.2, 0.2]
const f = (v: number) => v.toFixed(2).replace('-', '−')
const f1 = (v: number) => v.toFixed(1).replace('-', '−')
</script>

<template>
  <g>
    <rect v-if="bare" :x="x" :y="y" :width="w" :height="h" rx="12" style="fill:#f3f3f7" />
    <!-- the two axes, crossing at zero -->
    <g v-if="!bare">
    <DgArrow :d="`M${x} ${py(0)} H${x + w}`" :width="1.6" />
    <DgArrow :d="`M${px(0)} ${y + h} V${y}`" :width="1.6" />
    <text :x="x + w - 2" :y="py(0) - 10" text-anchor="end" class="dg-b" style="font-size:15px">x</text>
    <text :x="px(0) + 10" :y="y + 10" class="dg-b" style="font-size:15px">y</text>
    <!-- the tick marks and their values -->
    <g v-for="v in XT" :key="'x' + v">
      <path :d="`M${px(v)} ${py(0) - 4} V${py(0) + 4}`" style="stroke:#080635; stroke-width:1.4" />
      <text v-if="!plain" :x="px(v)" :y="py(0) + 19" text-anchor="middle" style="font-size:12px; fill:#8a88a3">{{ f1(v) }}</text>
    </g>
    <g v-for="v in YT" :key="'y' + v">
      <path :d="`M${px(0) - 4} ${py(v)} H${px(0) + 4}`" style="stroke:#080635; stroke-width:1.4" />
      <text v-if="!plain" :x="px(0) + 9" :y="py(v) + 4" style="font-size:12px; fill:#8a88a3">{{ f1(v) }}</text>
    </g>
    </g>

    <slot :px="px" :py="py" />

    <!-- the points -->
    <g v-for="(q, i) in points" :key="i">
      <path v-if="q.guides" :d="`M${px(q.vx)} ${py(0)} V${py(q.vy)} H${px(0)}`" :style="{ fill: 'none', stroke: INK[q.tone ?? 'navy'], strokeWidth: 1.2, strokeDasharray: '4 4' }" />
      <circle :cx="px(q.vx)" :cy="py(q.vy)" r="5.5" :style="{ fill: INK[q.tone ?? 'navy'], transition: 'fill 0.4s' }" />
      <text :x="q.side === 'l' ? px(q.vx) - 10 : px(q.vx) + 10" :y="py(q.vy) + 5 + (q.dy ?? 0)" :text-anchor="q.side === 'l' ? 'end' : 'start'"
        :style="{ paintOrder: 'stroke', stroke: '#fff', strokeWidth: 4, strokeLinejoin: 'round', fontSize: '15px', fontWeight: q.coords ? 700 : 400, fill: q.tone === 'violet' ? INK.violet : q.tone === 'grey' ? '#8a88a3' : INK.navy }">
        {{ q.label }}<tspan v-if="q.coords" style="font-weight:400; font-size:13px"> ({{ f(q.vx) }}, {{ f(q.vy) }})</tspan>
      </text>
    </g>
  </g>
</template>
