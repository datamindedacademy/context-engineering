<!-- RAG, "Test it on your own tickets". Closed tickets as a ready test set: each one gives a question (its ticket) and the expected passage (the policy page its case notes applied); the search runs on each, and you count how often the page comes back in the top few.
  State 01: the stack of closed tickets (three offset cards) with its label. Clicks: 1 the first two column caps and three rows: the ticket (serif, in a tag) and the policy the team used, 2 the third column cap and the result of each row: a drawn tick (navy) or cross (coral) and its rank, 3 the score under the table: the count over all closed tickets (violet) and the kind of ticket that missed (coral).
  diagram: stack: [2 lines], cols: [3 caps], rows: [{ ticket: [lines], page, found (true | false), rank }], score { n, note, miss }. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
// rows: tops and heights from the number of ticket lines
const rows = computed(() => {
  let y = 46
  return (t.value.rows ?? []).map((r: any) => {
    const h = 18 + (Array.isArray(r.ticket) ? r.ticket.length : 1) * 22
    const row = { ...r, y, h }
    y += h + 10
    return row
  })
})
</script>

<template>
  <svg class="dg" viewBox="0 0 868 310">
    <g v-for="k in 3" :key="k"><rect :x="10 + (k - 1) * 8" :y="70 + (k - 1) * 8" width="88" height="64" rx="6" style="fill:#fff; stroke:#b4b2c6; stroke-width:1.5" /></g>
    <g class="dg-line g" style="stroke-width:1.5"><path v-for="k in 3" :key="k" :d="`M${36} ${100 + k * 10} H${92}`" /></g>
    <text v-for="(l, j) in t.stack" :key="j" x="62" :y="182 + j * 20" text-anchor="middle" :class="j === 0 ? 'dg-b' : 'dg-note'">{{ l }}</text>
    <DgArrow d="M124 110 H158" tone="grey" />

    <DgStep :at="1">
      <text x="172" y="30" class="dg-cap">{{ t.cols[0] }}</text>
      <text x="588" y="30" class="dg-cap">{{ t.cols[1] }}</text>
      <g v-for="(r, i) in rows" :key="i">
        <DgTag :x="172" :y="r.y" :w="400" :h="r.h" :lines="r.ticket" serif :size="17" :lh="22" :bold="false" :bar="now(1) ? 'violet' : 'navy'" />
        <text x="588" :y="r.y + r.h / 2 + 5" class="dg-b" style="font-size:15px">{{ r.page }}</text>
      </g>
    </DgStep>

    <DgStep :at="2">
      <text x="800" y="30" text-anchor="middle" class="dg-cap">{{ t.cols[2] }}</text>
      <g v-for="(r, i) in rows" :key="i">
        <path v-if="r.found" :d="`M752 ${r.y + r.h / 2} l7 7 l13 -15`" class="dg-line" :class="{ v: now(2) }" style="stroke-width:3" />
        <path v-else :d="`M753 ${r.y + r.h / 2 - 7} l14 14 M767 ${r.y + r.h / 2 - 7} l-14 14`" class="dg-line" style="stroke:#c2412a; stroke-width:3" />
        <text x="782" :y="r.y + r.h / 2 + 5" :class="r.found ? 'dg-b' : 'dg-b'" :style="{ fontSize: '15px', fill: r.found ? '#080635' : '#c2412a' }">{{ r.rank }}</text>
      </g>
    </DgStep>

    <DgStep :at="3">
      <text x="172" y="276" class="dg-serif" style="font-size:30px; fill:#543edc">{{ t.score.n }}</text>
      <text x="300" y="268" class="dg-b">{{ t.score.note[0] }}</text>
      <text x="300" y="290" class="dg-note">{{ t.score.note[1] }}</text>
      <text x="588" y="276" class="dg-b" style="font-size:17px; fill:#c2412a">{{ t.score.miss }}</text>
    </DgStep>
  </svg>
</template>
