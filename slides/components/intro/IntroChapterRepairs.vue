<!-- Introduction, "Each later chapter repairs one part of this window". The map of the course, the last slide of Part 3 (before What to remember and the example since 30 November 2026). The support agent's full window, in the geometry of "Every order goes in, the reply comes last" (same DgWindow geometry, no reply mark) and four tags around it, one per later chapter, each joined to the part of the window it repairs. Agrees with the deck's final recap (FrameRecap): the same floor slabs, the same slabs per technology (passages, procedure, findings; MCP the tool list) and the same move names per technology.
  State 01: the support agent and its window: instructions, tool list, ticket, the tool call, the order history, and three dashed empty slots on top for what the later chapters bring in (passages, procedure, findings). Clicks: 1 to 4 one tag each, in the order of the course: 1 RAG (left) to the passages slot; 2 MCP (left bottom) to the tool list and the order history (one order, not the history); 3 Skills (right) to the procedure slot; 4 Subagents (right top) to the findings slot. Each tag (h 60, level with its part of the window): the chapter name and its moves by name in the accent colour (violet); no grey lines since the simplification of 29 November 2026 (they are in the notes), no small four moves diagram. The current tag's bar and its part of the window are violet; a done tag's bar turns grey.
  diagram: agent, window { cap, base: [instructions, tool list, ticket], call, history }, slots: [passages, procedure, findings] (bottom up), parts: [{ chapter, moves, to: [targets] }] (four, in the click order; targets: tools | history | passages | procedure | findings). -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()

// which click lights a part of the window: the tag whose `to` names it
const clickOf = (part: string) => {
  const k = (t.value.parts ?? []).findIndex((p: any) => (p.to ?? []).includes(part))
  return k < 0 ? -1 : k + 1
}
const slabs = computed(() => [
  { label: t.value.window.base[0], tone: 'navy' },
  { label: t.value.window.base[1], tone: 'navy', hi: clickOf('tools') },
  { label: t.value.window.base[2], h: 22 },
  { label: t.value.window.call, h: 22, size: 14, mono: true },
  { h: 100, hi: clickOf('history') },
])
// the window's parts (DgWindow default frame 330..540, 30..340): slab centres, left edge 342, right edge 528
const SLOT_H = 22
const slotY = (j: number) => 116 - (j + 1) * SLOT_H - j * 4 // top of slot j, bottom up above the order history (120..220)
const PART_Y: Record<string, number> = { tools: 289, history: 170, passages: slotY(0) + 11, procedure: slotY(1) + 11, findings: slotY(2) + 11 }
// the tags: w 290, h 92; side l joins from x 290, side r from x 578
const W = 290, H = 60
const TAG = [
  { x: 0, y: 52 },    // RAG
  { x: 0, y: 206 },   // MCP
  { x: 578, y: 104 }, // Skills
  { x: 578, y: 22 },  // Subagents
]
const join = (k: number, part: string) => {
  const g = TAG[k], left = g.x === 0
  const y0 = g.y + H / 2, y1 = PART_Y[part]
  const x0 = left ? W : g.x, x1 = left ? 336 : 534
  const mx = (x0 + x1) / 2
  return `M${x0} ${y0} C ${mx} ${y0}, ${mx} ${y1}, ${x1} ${y1}`
}
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <IxGlyph kind="agent" :x="722" :y="296" :s="1.8" />
    <text x="722" y="342" text-anchor="middle" class="dg-b">{{ t.agent }}</text>
    <path d="M690 296 H548" class="dg-line g dash" />

    <DgWindow :slabs="slabs">
      <template #slab="{ i, box }">
        <template v-if="i === 4">
          <text :x="box.x + box.w / 2" :y="box.y + 22" text-anchor="middle" :class="{ 'dg-b': now(clickOf('history')) }" :style="{ fill: now(clickOf('history')) ? '#543edc' : '#5f5b78' }">{{ t.window.history }}</text>
          <rect v-for="r in 5" :key="r" :x="box.x + 14" :y="box.y + 22 + r * 12" :width="box.w - 28" height="6" rx="3" style="fill:#d9d8e3; stroke:none" />
        </template>
      </template>
      <template #default="{ s }">
        <!-- the empty slots on top: what the later chapters bring in -->
        <g v-for="(l, j) in t.slots" :key="'s' + j">
          <rect :x="s[4].x" :y="slotY(j)" :width="s[4].w" :height="SLOT_H" rx="5" :style="{ fill: 'none', stroke: now(clickOf(['passages', 'procedure', 'findings'][j])) ? '#543edc' : '#b4b2c6', strokeWidth: 1.5, strokeDasharray: '4 4', transition: 'stroke 0.4s' }" />
          <text :x="s[4].x + s[4].w / 2" :y="slotY(j) + 16" text-anchor="middle" :class="{ 'dg-b': now(clickOf(['passages', 'procedure', 'findings'][j])) }" :style="{ fontSize: '14px', fill: now(clickOf(['passages', 'procedure', 'findings'][j])) ? '#543edc' : '#8a88a3', transition: 'fill 0.4s' }">{{ l }}</text>
        </g>
      </template>
    </DgWindow>

    <DgStep v-for="(p, k) in t.parts" :key="k" :at="k + 1">
      <path v-for="to in p.to" :key="to" :d="join(k, to)" class="dg-line g" />
      <rect :x="TAG[k].x" :y="TAG[k].y" :width="W" :height="H" rx="6" class="ix-tag" />
      <rect :x="TAG[k].x" :y="TAG[k].y" width="4" :height="H" :style="{ fill: now(k + 1) ? '#543edc' : '#b4b2c6', transition: 'fill 0.4s' }" />
      <text :x="TAG[k].x + 20" :y="TAG[k].y + 25" class="dg-b" style="font-size:18px">{{ p.chapter }}</text>
      <text :x="TAG[k].x + 20" :y="TAG[k].y + 46" class="dg-b dg-violet" style="font-size:15px">{{ p.moves }}</text>
    </DgStep>
  </svg>
</template>
