<!-- Frame, "Agno". Left: the default slot, a real Agent(...) call from the exercises as a code block (the page holds it, inside <FrameAgno>, with blank lines around it, in the sm-code frame); the page marks the lines that the table names (a Slidev line highlight, ```python {8,9}): those lines stay full ink, the others fade (opacity 0.45). Right: a table from the course's terms to Agno's names, one row per term: the term (bold) and Agno's name (monospace where it is code). A row with inCode is the one whose line is marked in the code: it sits on a pale violet band, its name violet, so the eye goes from the row to the line. No grey sub lines since 29 November 2026 (they are in the notes). HTML, not SVG. No clicks.
  diagram: cols: [2 caps: the course, Agno], logo? (path of the framework's logo, shown at the right of the second cap), rows: [{ term, agno, inCode? }]. agno may hold <code>. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t } = useDg()
</script>

<template>
  <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 36px; align-items: start; margin-top: 4px">
    <div class="sm-code sm-sm fr-agno-code" style="min-width: 0">
      <slot />
    </div>
    <div style="min-width: 0">
      <div style="display: grid; grid-template-columns: 136px 1fr; gap: 14px; padding: 0 12px 8px">
        <span class="sm-cap">{{ t.cols[0] }}</span>
        <span class="sm-cap" style="display: flex; align-items: center; justify-content: space-between">{{ t.cols[1] }}<img v-if="t.logo" :src="t.logo" alt="Agno" style="height: 30px; margin: -8px 0"></span>
      </div>
      <div v-for="(r, i) in t.rows" :key="i" class="fr-agno-row" :style="{ background: r.inCode ? '#ece9fc' : undefined, borderRadius: r.inCode ? '6px' : undefined, borderTop: r.inCode || t.rows[i - 1]?.inCode ? '1px solid transparent' : '1px solid #e4e3ec' }"
        style="display: grid; grid-template-columns: 136px 1fr; gap: 14px; align-items: baseline; padding: 11px 12px">
        <b style="font-size: 18px; line-height: 1.3; color: #080635">{{ r.term }}</b>
        <div style="font-size: 17px; line-height: 1.35" :style="{ color: r.inCode ? '#543edc' : '#080635', fontWeight: r.inCode ? 700 : 400 }" v-html="r.agno" />
      </div>
    </div>
  </div>
</template>

<style>
.fr-agno-row code { font-family: ui-monospace, Menlo, monospace; font-size: 0.92em; background: none; padding: 0; color: inherit; }
.fr-agno-code .slidev-code .slidev-code-dishonored { opacity: 0.45; }
</style>
