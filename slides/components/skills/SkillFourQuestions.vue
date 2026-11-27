<!-- Skills, "Four questions" (Extras, since 27 November 2026). Mario's form (Subagents, "Four questions decide if work goes to a subagent"; MCP, "Three questions decide if a tool needs a server"): a decision flow left to right. Each question is a diamond; a yes goes down to the place where the know-how belongs, a no moves right. The last no leads to "leave it out". An example in grey under each answer. The takeaway line under the flow.
  State 01: the start pill and the first question with its answer. Clicks: 1 the second question, 2 the third, 3 the fourth with "a skill" (violet) and the last no, 4 the takeaway line (sm-say). The current question is violet.
  diagram: start, yes, no, qs: [{ q: [2 lines], to, ex }] (four), last: { main, note: [2 lines], ex }, say. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t } = useDg()
// centre of question i; the diamonds are 150 wide (60 to 170 high)
const X = (i: number) => 85 + i * 180
const diamond = (i: number) => `${X(i)},60 ${X(i) + 75},115 ${X(i)},170 ${X(i) - 75},115`
</script>

<template>
  <div>
  <svg class="dg" viewBox="0 0 868 300" style="margin-top: 0.3rem">
    <DgSlab :x="5" :y="0" :w="160" :h="30" :rx="15" :label="t.start" :size="14" tone="soft" />
    <DgArrow d="M85 30 V58" tone="grey" />

    <DgStep v-for="(q, i) in t.qs" :key="i" v-slot="{ now: n }" :at="i" :appear="i > 0">
      <template v-if="i > 0">
        <DgArrow :d="`M${X(i) - 105} 115 H${X(i) - 77}`" tone="grey" />
        <text :x="X(i) - 91" y="106" text-anchor="middle" class="dg-note" style="font-size:13px">{{ t.no }}</text>
      </template>
      <polygon :points="diamond(i)" :style="{ fill: '#fff', stroke: n ? '#543edc' : '#080635', strokeWidth: n ? 2 : 1.5, transition: 'stroke 0.4s' }" />
      <text v-for="(l, j) in q.q" :key="j" :x="X(i)" :y="112 + j * 18" text-anchor="middle" class="dg-b" :class="{ 'dg-violet': n }" style="font-size:14px">{{ l }}</text>
      <DgArrow :d="`M${X(i)} 170 V202`" :tone="i === 3 ? 'violet' : 'navy'" />
      <text :x="X(i) + 10" y="192" class="dg-note" style="font-size:13px">{{ t.yes }}</text>
      <DgSlab :x="X(i) - 75" :y="204" :w="150" :h="50" :rx="8" :label="q.to" :size="17" :tone="i === 3 ? 'violet' : 'navy'" />
      <text :x="X(i)" y="282" text-anchor="middle" class="dg-note" style="font-size:14px">{{ q.ex }}</text>
    </DgStep>

    <DgStep :at="3">
      <DgArrow d="M700 115 H726" tone="grey" />
      <text x="713" y="106" text-anchor="middle" class="dg-note" style="font-size:13px">{{ t.no }}</text>
      <DgSlab :x="728" :y="80" :w="136" :h="70" :rx="8" tone="soft" />
      <text x="796" y="106" text-anchor="middle" class="dg-b" style="font-size:16px">{{ t.last.main }}</text>
      <text v-for="(l, j) in t.last.note" :key="j" x="796" :y="124 + j * 16" text-anchor="middle" class="dg-note" style="font-size:13px">{{ l }}</text>
      <text x="796" y="172" text-anchor="middle" class="dg-note" style="font-size:14px">{{ t.last.ex }}</text>
    </DgStep>
  </svg>
  <p v-click="4" class="sm-say" style="margin-top: 6px">{{ t.say }}</p>
  </div>
</template>
