<!-- Skills, "A skill is a folder". The folder of the broken-item skill on disk (a card with the file tree, monospace), one tag per part on the right (SKILL.md, scripts, references), then where the folder lives, in a row under the drawing.
  State 01: the card with the folder name. Clicks: 1 SKILL.md (its row violet, its tag), 2 scripts/ with its file, 3 references/ with its files (a part with a pill gets the dashed WHAT IF pill beside its folder name: made up for the slide), 4 the cap and two tags of where the folder lives. Each part turns grey once the next click passes.
  diagram: cap, folder, parts: [{ rows: [the folder or file, then its files], main, note, pill? }] (three), where: { cap, places: [{ main, note }] (two) }. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t } = useDg()
// the tree: y of each part's first row (its files follow LH apart), the centre of each part's tag
const ROW = [100, 142, 204], LH = 30, TAG = [100, 157, 234], TX = 470, TW = 370, TH = 52
// where a part's connector starts: after its longest row (17px monospace, about 10.3 px a character)
const start = (rows: string[]) => Math.round(Math.max(...rows.map((r, j) => (j === 0 ? 116 : 150) + r.length * 10.3))) + 14
const MONO = { fontFamily: 'ui-monospace, Menlo, monospace', fontSize: '17px' }
// the row of where the folder lives
const WY = 332, WW = 390, WH = 52, WX = [40, 450]
</script>

<template>
  <svg class="dg" viewBox="0 0 868 386">
    <text x="60" y="16" class="dg-cap">{{ t.cap }}</text>
    <rect x="40" y="28" width="360" height="262" rx="10" class="ix-card" />
    <text x="64" y="64" class="dg-b" :style="MONO">{{ t.folder }}</text>

    <DgStep v-for="(p, i) in t.parts" :key="i" v-slot="{ now }" :at="i + 1" after="done">
      <path :d="`M76 ${i === 0 ? 76 : ROW[i - 1] + 6} V${ROW[i] - 6} H104`" class="dg-line g" style="stroke-width:1.5" />
      <text v-for="(r, j) in p.rows" :key="j" :x="j === 0 ? 116 : 150" :y="ROW[i] + j * LH" :class="{ 'dg-violet': now, 'dg-b': now && j === 0 }" :style="MONO">{{ r }}</text>
      <path v-for="j in p.rows.length - 1" :key="'b' + j" :d="`M128 ${ROW[i] + 8 + (j - 1) * LH} V${ROW[i] + j * LH - 6} H140`" class="dg-line g" style="stroke-width:1.5" />
      <g v-if="p.pill" class="ix-pill">
        <rect :x="start([p.rows[0]]) - 2" :y="ROW[i] - 16" width="78" height="22" rx="11" />
        <text :x="start([p.rows[0]]) + 37" :y="ROW[i] - 1" text-anchor="middle">{{ p.pill }}</text>
      </g>

      <path :d="`M${start(p.rows)} ${TAG[i]} H${TX - 8}`" style="stroke-width:1.5" class="dg-line g" />
      <rect :x="TX" :y="TAG[i] - TH / 2" :width="TW" :height="TH" rx="6" class="ix-tag" />
      <rect :x="TX" :y="TAG[i] - TH / 2" width="4" :height="TH" class="ix-bar" />
      <text :x="TX + 20" :y="TAG[i] - 4" class="dg-b" style="font-size:17px">{{ p.main }}</text>
      <text :x="TX + 20" :y="TAG[i] + 17" class="dg-note">{{ p.note }}</text>
    </DgStep>

    <DgStep v-slot="{ now }" :at="t.parts.length + 1" :cap="t.where.cap" :cx="40" :cy="WY - 14">
      <g v-for="(w, k) in t.where.places" :key="k">
        <rect :x="WX[k]" :y="WY" :width="WW" :height="WH" rx="6" class="ix-tag" />
        <rect :x="WX[k]" :y="WY" width="4" :height="WH" class="ix-bar" :style="now ? undefined : { fill: '#080635' }" />
        <text :x="WX[k] + 20" :y="WY + 22" class="dg-b" :class="{ 'dg-violet': now }" style="font-size:17px">{{ w.main }}</text>
        <text :x="WX[k] + 20" :y="WY + 42" class="dg-note">{{ w.note }}</text>
      </g>
    </DgStep>
  </svg>
</template>
