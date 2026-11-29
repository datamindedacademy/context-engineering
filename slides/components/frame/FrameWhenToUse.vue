<!-- Frame, Conclusions, "When to use what". One table, one row per technology (RAG, MCP, Skills, Subagents): use it when, not when (and what to use instead), what it costs. The table form of the four chapter flowcharts, with the alternatives named. HTML, not SVG. Since the polish of 29 November 2026 the rows have more room (15px padding).
  State 01: the column caps and the first row. Clicks: 1 to 3 one row each. The name of the row of the current click is violet, then navy. The test line under the table is the page's (a <p v-click> after the component).
  diagram: cols: [4 caps: technology, use it when, not when, what it costs], rows: [{ name, use: [lines], not: [lines], cost: [lines] }] (two short lines per column at most, each a plain claim). A line may hold <b> (the alternative in "not when"). -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, now, clicks } = useDg()
const KEYS = ['use', 'not', 'cost'] as const
</script>

<template>
  <div class="fr-when" style="margin-top: 0">
    <div style="display: grid; grid-template-columns: 112px 1fr 1.15fr 1fr; gap: 22px; padding-bottom: 6px">
      <span v-for="(c, i) in t.cols" :key="i" class="sm-cap">{{ c }}</span>
    </div>
    <div v-for="(r, i) in t.rows" :key="i" :style="{ opacity: clicks >= i ? 1 : 0, transition: 'opacity 0.4s' }" style="display: grid; grid-template-columns: 112px 1fr 1.15fr 1fr; gap: 22px; align-items: start; padding: 15px 0; border-top: 1px solid #e4e3ec">
      <b :style="{ fontFamily: `'El Messiri', Georgia, serif`, fontSize: '21px', lineHeight: 1.1, paddingTop: '1px', color: now(i) ? '#543edc' : '#080635', transition: 'color 0.4s' }">{{ r.name }}</b>
      <div v-for="k in KEYS" :key="k" style="min-width: 0">
        <div v-for="(l, j) in r[k]" :key="j" style="font-size: 15.5px; line-height: 1.35; white-space: nowrap; color: #080635" v-html="l" />
      </div>
    </div>
  </div>
</template>
