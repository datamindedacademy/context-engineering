<!-- Skills, "The front matter". The real first lines of the exercise's refund SKILL.md on a card (monospace), and on the right the fields: what the standard requires, what it allows, and what one coding agent adds.
  State 01: the card (front matter navy, the body grey). Clicks: 1 a violet bracket and the cap FRONT MATTER beside the lines between the two "---", 2 the key name and the description lines turn violet (the description stays violet to the end), with the group of required fields and a line from each field to its tag, 3 the standard's optional fields, 4 one coding agent's extra fields (both navy: the description stays the focus). Groups turn grey once the next click passes.
  diagram: cap (the file's path above the card, monospace), front: [the lines of the front matter], body: [the first lines of the body], fm (the bracket's cap), groups: [{ cap, tags: [{ main, note?, mono? }] }] (one per click from 2; main: one string or one per line). -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
const LH = 21, TOP = 70, CX = 40, CW = 450, RX = 530, RW = 300
const MONO = { fontFamily: 'ui-monospace, Menlo, monospace', fontSize: '14px' }
// the file: the front matter between two lines of dashes (drawn here: a "---" line in YAML frontmatter breaks the page), then the body
const DASH = '-'.repeat(3)
const lines = computed<string[]>(() => [DASH, ...(t.value.front ?? []), DASH, ...(t.value.body ?? [])])
// the description: from its key to the closing dashes
const descStart = computed(() => lines.value.findIndex((l) => l.startsWith('description:')))
const inDesc = (i: number) => descStart.value >= 0 && i >= descStart.value && i < fmEnd.value
const fmEnd = computed(() => (t.value.front ?? []).length + 1)
const keyOf = (l: string) => (/^(name|description):/.exec(l) ?? [])[1] ?? ''
const keyed = (l: string) => /^(name|description):/.test(l)
// the lines of the two keys, each linked to its tag in the first group (name, then description)
const linked = computed(() => ['name:', 'description:'].map((k) => lines.value.findIndex((l) => l.startsWith(k))).filter((i) => i >= 0))
const tagMid = (j: number) => { const tg = layout.value[0]?.tags[j]; return tg ? Math.round(tg.y + tg.h / 2) : 0 }
// right column: each group a cap and its tags, stacked
const layout = computed(() => {
  let y = 40
  return (t.value.groups ?? []).map((g: any) => {
    const cap = y
    y += 12
    const tags = g.tags.map((tg: any) => {
      const main = Array.isArray(tg.main) ? tg.main : [tg.main]
      const h = 16 + main.length * 18 + (tg.note ? 18 : 0)
      const box = { y, h, main }
      y += h + 4
      return box
    })
    y += 20
    return { cap, tags }
  })
})
</script>

<template>
  <svg class="dg" viewBox="0 0 868 350">
    <text :x="CX + 20" y="34" class="dg-note" :style="MONO">{{ t.cap }}</text>
    <rect :x="CX" y="44" :width="CW" :height="lines.length * LH + 40" rx="10" class="ix-card" />
    <text v-for="(l, i) in lines" :key="i" :x="CX + 22" :y="TOP + i * LH" 
      :class="{ 'dg-violet': clicks >= 2 && inDesc(i) }" :style="{ ...MONO, whiteSpace: 'pre', ...(i > fmEnd || l === DASH ? { fill: '#8a88a3' } : {}) }"><tspan v-if="keyed(l)" :class="{ 'dg-violet': clicks === 2 || (clicks >= 2 && inDesc(i)), 'dg-b': true }">{{ keyOf(l) }}:</tspan>{{ keyed(l) ? l.slice(keyOf(l).length + 1) : l }}</text>

    <DgStep v-slot="{ now: n }" :at="1">
      <path :d="`M${CX - 10} ${TOP - 14} h-8 V${TOP + fmEnd * LH + 6} h8`" class="dg-line" :class="n ? 'v' : 'g'" />
      <text :x="CX - 24" :y="Math.round(TOP + fmEnd * LH / 2)" text-anchor="middle" class="dg-cap" :class="{ 'dg-violet': n }"
        :transform="`rotate(-90 ${CX - 24} ${Math.round(TOP + fmEnd * LH / 2)})`">{{ t.fm }}</text>
    </DgStep>

    <DgStep v-slot="{ now: n }" :at="2">
      <path v-for="(li, j) in linked" :key="j" :d="`M${CX + CW + 6} ${TOP + li * LH - 5} C ${CX + CW + 22} ${TOP + li * LH - 5}, ${RX - 22} ${tagMid(j)}, ${RX - 6} ${tagMid(j)}`"
        class="dg-line" :class="n ? 'v' : 'g'" style="stroke-width:1.5" />
    </DgStep>

    <DgStep v-for="(g, k) in t.groups" :key="k" v-slot="{ now: n }" :at="k + 2" after="done">
      <text :x="RX" :y="layout[k].cap" class="dg-cap" :class="{ 'dg-violet': n && k === 0 }" :style="n && k > 0 ? { fill: '#080635' } : undefined">{{ g.cap }}</text>
      <g v-for="(tg, j) in g.tags" :key="j">
        <rect :x="RX" :y="layout[k].tags[j].y" :width="RW" :height="layout[k].tags[j].h" rx="6" class="ix-tag" />
        <rect :x="RX" :y="layout[k].tags[j].y" width="4" :height="layout[k].tags[j].h" class="ix-bar" :style="n && k > 0 ? { fill: '#080635' } : undefined" />
        <text v-for="(m, q) in layout[k].tags[j].main" :key="q" :x="RX + 18" :y="layout[k].tags[j].y + 22 + q * 18" class="dg-b"
          :style="tg.mono ? { ...MONO, fontSize: '15px' } : { fontSize: '16px' }">{{ m }}</text>
        <text v-if="tg.note" :x="RX + 18" :y="layout[k].tags[j].y + 22 + layout[k].tags[j].main.length * 18" class="dg-note">{{ tg.note }}</text>
      </g>
    </DgStep>
  </svg>
</template>
