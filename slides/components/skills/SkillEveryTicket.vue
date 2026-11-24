<!-- Skills, "Always needed stays put". The window (SkillWindow, same frame as "One procedure per ticket") with the instructions, the five skill descriptions, the tool list and the ticket. Left: what every ticket needs, bracketed, with an arrow into the instructions. Right: what only some tickets need, a skill on disk, linked by a dashed line to its description.
  State 01: the window. Clicks: 1 the EVERY TICKET tags, their bracket and arrow, the instructions slab outlined violet, 2 the skill on disk (its file and what it holds), dashed to its description (violet), with its note, 3 the question under the drawing. Both sides stay (a contrast that builds up); only the current side is violet.
  diagram: window { cap, base: [instructions, tool list, ticket] }, descs: [five skill names], every: { cap, rows: [three lines] }, some: { cap, file, rows: [two lines], note }, ask. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t } = useDg()
const descs = computed(() => (t.value.descs ?? []).map((l: string, i: number) => (i === 0 ? { label: l, hi: 2 } : l)))
// the three tags on the left: top of each, height
const TAG = [178, 224, 270], TH = 38
const MONO = { fontFamily: 'ui-monospace, Menlo, monospace', fontSize: '15px' }
</script>

<template>
  <div>
    <svg class="dg" viewBox="0 0 868 330">
      <SkillWindow :h="290" :desc-h="18" :cap="t.window.cap" :base="t.window.base" :descs="descs">
        <template #default="{ s, ix }">
          <DgStep v-slot="{ now: n }" :at="1" :cap="t.every.cap" :cx="20" :cy="160">
            <DgTag v-for="(r, i) in t.every.rows" :key="i" :x="20" :y="TAG[i]" :w="250" :h="TH" :lines="r" :size="16" :bar="n ? 'violet' : 'navy'" />
            <path :d="`M282 ${TAG[0]} h8 V${TAG[2] + TH} h-8`" class="dg-line" :class="n ? 'v' : 'g'" />
            <DgArrow :d="`M290 ${s[0].y + s[0].h / 2} H${s[0].x - 6}`" :tone="n ? 'violet' : 'grey'" />
            <rect v-if="n" :x="s[0].x - 3" :y="s[0].y - 3" :width="s[0].w + 6" :height="s[0].h + 6" rx="7" class="dg-line v" />
          </DgStep>
          <DgStep v-slot="{ now: n }" :at="2" :cap="t.some.cap" :cx="584" :cy="160">
            <path :d="`M${s[ix.descs[0]].x + s[ix.descs[0]].w + 4} ${s[ix.descs[0]].y + s[ix.descs[0]].h / 2} H584`" class="dg-line dash" :class="n ? 'v' : 'g'" />
            <rect x="584" y="178" width="266" height="108" rx="8" class="ix-card" :style="n ? { stroke: '#543edc' } : undefined" />
            <text x="602" y="206" class="dg-b" :class="{ 'dg-violet': n }" :style="MONO">{{ t.some.file }}</text>
            <text v-for="(r, i) in t.some.rows" :key="i" x="602" :y="238 + i * 26" style="font-size:16px">{{ r }}</text>
            <text x="584" y="312" class="dg-note">{{ t.some.note }}</text>
          </DgStep>
        </template>
      </SkillWindow>
    </svg>

    <p v-click="3" class="sm-say" style="margin-top: 4px">{{ t.ask }}</p>
  </div>
</template>
