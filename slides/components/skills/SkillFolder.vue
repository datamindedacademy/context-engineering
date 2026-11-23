<!-- Skills, "A skill is a folder". The real folder of the broken-item skill on disk (a card with the file tree, monospace), and one tag per part on the right: SKILL.md, scripts, references.
  State 01: the card with the folder name. Clicks: 1 SKILL.md (its row violet, its tag), 2 scripts/ with refund_facts.py, 3 references/ (dashed: this skill has none). Each part turns grey once the next click passes.
  diagram: cap, folder, parts: [{ rows: [names], main, note, none? }] (three; none: a note when the folder has no such part). -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t } = useDg()
// the tree rows: y of each part's first row, its tag's centre
const ROW = [134, 192, 278], TAG = [134, 206, 278], TX = 470, TW = 370, TH = 56
// where a part's connector starts: after its longest row (17px monospace, about 10.3 px a character)
const start = (rows: string[]) => Math.round(Math.max(...rows.map((r, j) => (j === 0 ? 116 : 150) + r.length * 10.3))) + 14
const MONO = { fontFamily: 'ui-monospace, Menlo, monospace', fontSize: '17px' }
</script>

<template>
  <svg class="dg" viewBox="0 0 868 360">
    <text x="60" y="28" class="dg-cap">{{ t.cap }}</text>
    <rect x="40" y="44" width="360" height="290" rx="10" class="ix-card" />
    <text x="64" y="88" class="dg-b" :style="MONO">{{ t.folder }}</text>

    <DgStep v-for="(p, i) in t.parts" :key="i" v-slot="{ now }" :at="i + 1" after="done">
      <path :d="`M76 ${i === 0 ? 100 : ROW[i - 1] + 6} V${ROW[i] - 6} H104`" class="dg-line g" style="stroke-width:1.5" />
      <text v-for="(r, j) in p.rows" :key="j" :x="j === 0 ? 116 : 150" :y="ROW[i] + j * 32" :class="{ 'dg-violet': now, 'dg-b': now && j === 0 }"
        :style="{ ...MONO, ...(p.none && !now ? { fill: '#8a88a3' } : {}) }">{{ r }}</text>
      <path v-if="p.rows.length > 1" :d="`M128 ${ROW[i] + 8} V${ROW[i] + 26} H140`" class="dg-line g" style="stroke-width:1.5" />
      <text v-if="p.none" x="116" :y="ROW[i] + 26" class="dg-note">{{ p.none }}</text>

      <path :d="`M${start(p.rows)} ${TAG[i]} H${TX - 8}`" :style="{ strokeWidth: 1.5, ...(p.none ? { strokeDasharray: '5 4' } : {}) }" class="dg-line g" />
      <rect :x="TX" :y="TAG[i] - TH / 2" :width="TW" :height="TH" rx="6" class="ix-tag" />
      <rect :x="TX" :y="TAG[i] - TH / 2" width="4" :height="TH" class="ix-bar" />
      <text :x="TX + 20" :y="TAG[i] - 4" class="dg-b" style="font-size:17px">{{ p.main }}</text>
      <text :x="TX + 20" :y="TAG[i] + 18" class="dg-note">{{ p.note }}</text>
    </DgStep>
  </svg>
</template>
