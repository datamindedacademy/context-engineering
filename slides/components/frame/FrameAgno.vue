<!-- Frame, "Agno". Left: the default slot, a real Agent(...) call from the exercises as a code block (the page holds it, inside <FrameAgno>, with blank lines around it, in the sm-code frame). Right: a table from the course's terms to Agno's names, one row per term: the term (bold), Agno's name (monospace, violet), and an optional grey line. HTML, not SVG. No clicks.
  diagram: cols: [2 caps: the course, Agno], logo? (path of the framework's logo, shown at the right of the second cap), rows: [{ term, agno, s? }]. agno and s may hold <code>. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t } = useDg()
</script>

<template>
  <div style="display: grid; grid-template-columns: 1fr 1.08fr; gap: 32px; align-items: start; margin-top: 4px">
    <div class="sm-code sm-sm" style="min-width: 0">
      <slot />
    </div>
    <div style="min-width: 0">
      <div style="display: grid; grid-template-columns: 124px 1fr; gap: 14px; padding-bottom: 6px">
        <span class="sm-cap">{{ t.cols[0] }}</span>
        <span class="sm-cap" style="display: flex; align-items: center; justify-content: space-between">{{ t.cols[1] }}<img v-if="t.logo" :src="t.logo" alt="Agno" style="height: 30px; margin: -8px 0"></span>
      </div>
      <div v-for="(r, i) in t.rows" :key="i" class="fr-agno-row" style="display: grid; grid-template-columns: 124px 1fr; gap: 14px; align-items: baseline; padding: 7px 0; border-top: 1px solid #e4e3ec">
        <b style="font-size: 17px; line-height: 1.3; color: #080635">{{ r.term }}</b>
        <div style="min-width: 0">
          <div style="font-size: 16px; line-height: 1.35; color: #543edc" v-html="r.agno" />
          <div v-if="r.s" style="margin-top: 1px; font-size: 13.5px; line-height: 1.35; color: #8a88a3" v-html="r.s" />
        </div>
      </div>
    </div>
  </div>
</template>

<style>
.fr-agno-row code { font-family: ui-monospace, Menlo, monospace; font-size: 0.92em; background: none; padding: 0; color: inherit; }
</style>
