<!-- Skills, "A skill is a folder". The folder of the exercise's refund skill on disk (a card with the file tree, monospace); on the right one card per part (SKILL.md, scripts, references), one bold line each, level with its part of the tree; then where the folder lives, in a row under the drawing: two tags, the repo with three heads (everyone who works in it) and your home folder with one head (you). No peek at the files and no grey notes since the simplification of 29 November 2026 (in the notes). Since the polish of 29 November 2026 the tree rows are evenly spaced (no gap after SKILL.md), the card is shorter, and each tag of where the folder lives sits under its column above.
  State 01: the card with the folder name. Clicks: 1 SKILL.md (its row violet, its card), 2 scripts/ with its file, 3 references/ with its file, 4 the cap and the two tags of where the folder lives. Each part turns grey once the next click passes.
  diagram: cap, folder, parts: [{ rows: [the folder or file, then its files], main }] (three), where: { cap, places: [{ main }] (two: the repo, the home folder) }. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t } = useDg()
// the tree: y of each part's first row (its files follow LH apart)
const ROW = [86, 138, 220], LH = 30
// where a part's connector starts: after its longest row (16px monospace, about 9.7 px a character)
const start = (rows: string[]) => Math.round(Math.max(...rows.map((r, j) => (j === 0 ? 116 : 150) + r.length * 9.7))) + 12
const MONO = { fontFamily: 'ui-monospace, Menlo, monospace', fontSize: '16px' }
// the cards on the right: one bold line each
const TX = 470, TW = 370, CH = 46
// each card level with its part: the middle of the part's rows
const cards = computed(() => (t.value.parts ?? []).map((p: any, i: number) => {
  const cy = ROW[i] - 5 + ((p.rows ?? []).length - 1) * LH / 2
  return { y: cy - CH / 2, h: CH, cy }
}))
// the row of where the folder lives
// two tags, each under its column above: the tree card (40 to 430) and the cards (TX to TX + TW)
const WY = 322, WH = 46, WX = [40, TX], WW = [390, TW]
</script>

<template>
  <svg class="dg" viewBox="0 0 868 370">
    <text x="60" y="16" class="dg-cap">{{ t.cap }}</text>
    <rect x="40" y="28" width="390" height="248" rx="10" class="ix-card" />
    <text x="64" y="60" class="dg-b" :style="{ ...MONO, fontSize: '17px' }">{{ t.folder }}</text>

    <DgStep v-for="(p, i) in t.parts" :key="i" v-slot="{ now }" :at="i + 1" after="done">
      <path :d="`M76 ${i === 0 ? 72 : ROW[i - 1] + 6} V${ROW[i] - 6} H104`" class="dg-line g" style="stroke-width:1.5" />
      <text v-for="(r, j) in p.rows" :key="j" :x="j === 0 ? 116 : 150" :y="ROW[i] + j * LH" :class="{ 'dg-violet': now, 'dg-b': now && j === 0 }" :style="MONO">{{ r }}</text>
      <path v-for="j in p.rows.length - 1" :key="'b' + j" :d="`M128 ${ROW[i] + 8 + (j - 1) * LH} V${ROW[i] + j * LH - 6} H140`" class="dg-line g" style="stroke-width:1.5" />

      <path :d="`M${start(p.rows)} ${cards[i].cy} H${TX - 8}`" style="stroke-width:1.5" class="dg-line g" />
      <rect :x="TX" :y="cards[i].y" :width="TW" :height="cards[i].h" rx="6" class="ix-tag" />
      <rect :x="TX" :y="cards[i].y" width="4" :height="cards[i].h" class="ix-bar" />
      <text :x="TX + 20" :y="cards[i].y + 29" class="dg-b" style="font-size:17px">{{ p.main }}</text>
    </DgStep>

    <DgStep v-slot="{ now }" :at="t.parts.length + 1" :cap="t.where.cap" :cx="40" :cy="WY - 14">
      <g v-for="(w, k) in t.where.places" :key="k">
        <rect :x="WX[k]" :y="WY" :width="WW[k]" :height="WH" rx="6" class="ix-tag" />
        <rect :x="WX[k]" :y="WY" width="4" :height="WH" class="ix-bar" :style="now ? undefined : { fill: '#080635' }" />
        <text :x="WX[k] + 20" :y="WY + 29" class="dg-b" :class="{ 'dg-violet': now }" style="font-size:17px">{{ w.main }}</text>
        <IxGlyph v-for="h in (k === 0 ? 3 : 1)" :key="h" kind="head" :x="WX[k] + WW[k] - 30 - (h - 1) * 22" :y="WY + 25" :s="0.7" :tone="now ? 'violet' : 'navy'" />
      </g>
    </DgStep>
  </svg>
</template>
