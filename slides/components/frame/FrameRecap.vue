<!-- Frame, Conclusions, "Each technology controls one part of the window". The final recap: one context window (DgWindow) that fills from the floor up over the course, and the four technologies beside it, one row each, with an arrow to the part of the window it controls. Each row: its name (serif), what it puts in the window, and its moves by name in the accent colour (violet, bold).
  State 01: the window with the floor slabs (instructions, tool list, ticket). Clicks, in chapter order: 1 RAG (its slab drops in), 2 MCP (the tool list turns violet), 3 Skills (its slab drops in), 4 Subagents (its slab drops in). The row and the slab of the current click are violet; done rows turn navy with a grey arrow. The rows sit top-down in the order of their slabs (Subagents at the top, MCP at the bottom), so no arrow crosses another. The line under the drawing is the page's (a <p v-click> after the component).
  diagram: window { cap, base: [instructions, tool list, ticket] }, techs: [{ name, slab (its slab's label; '' for the tool list), line, moves (the moves' names, one line) }] (four, in chapter order: RAG, MCP, Skills, Subagents). -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()

// the window: frame x 40..250, y 30..322; slabs bottom up (DgWindow: 8 up from the floor, 4 apart)
const WX = 40, WY = 30, WW = 210, WH = 292
const slabs = computed(() => {
  const [instr, tools, ticket] = t.value.window.base
  const tech = t.value.techs
  return [
    { label: instr, tone: 'navy' },
    { label: tools, tone: 'navy', hi: 2 },
    { label: ticket },
    { label: tech[0].slab, h: 28, at: 1 },
    { label: tech[2].slab, h: 28, at: 3 },
    { label: tech[3].slab, h: 28, at: 4 },
  ]
})
// slab centres (y), computed as DgWindow stacks them: instructions 301, tool list 271, ticket 241, passages 210, procedure 178, findings 146
const SLAB_Y = [210, 271, 178, 146] // per tech, chapter order: RAG, MCP, Skills, Subagents
// rows top-down in slab order: Subagents, Skills, RAG, MCP
const ROW_Y = [206, 286, 126, 46] // row centre per tech, chapter order
const X0 = 300 // the row's left edge (the arrow ends here)
const tone = (k: number) => (now(k + 1) ? 'violet' : 'grey') as 'violet' | 'grey'
const ink = (k: number) => (now(k + 1) ? '#543edc' : '#080635')
</script>

<template>
  <svg class="dg" viewBox="0 0 868 330">
    <DgWindow :x="WX" :y="WY" :w="WW" :h="WH" :cap="t.window.cap" :slabs="slabs" />

    <DgStep v-for="(tc, k) in t.techs" :key="k" :at="k + 1">
      <DgArrow :d="`M${WX + WW + 6} ${SLAB_Y[k]} C ${WX + WW + 30} ${SLAB_Y[k]}, ${X0 - 24} ${ROW_Y[k]}, ${X0} ${ROW_Y[k]}`" :tone="tone(k)" />
      <text :x="X0 + 14" :y="ROW_Y[k] - 10" class="dg-serif" :style="{ fontSize: '22px', fill: ink(k), transition: 'fill 0.4s' }">{{ tc.name }}</text>
      <text :x="X0 + 14" :y="ROW_Y[k] + 13" style="font-size: 16px">{{ tc.line }}</text>
      <text :x="X0 + 14" :y="ROW_Y[k] + 34" class="dg-b dg-violet" style="font-size: 14px">{{ tc.moves }}</text>
    </DgStep>
  </svg>
</template>
