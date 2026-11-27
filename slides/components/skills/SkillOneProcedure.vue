<!-- Skills, "One procedure per ticket". The ticket and the agent on the left (SkillTicket); the window (SkillWindow, same frame as "The instructions grow"): the instructions block now holds one short line per skill instead of five procedures; one procedure enters for this ticket, as tall as a procedure row on "The instructions grow". The method's name and one line under the drawing (the history has a slide of its own since 27 November 2026).
  State 01: the ticket, the agent and the window: the instructions block with one line per skill, the ticket. Clicks: 1 the matching line turns violet (its description matches the ticket), with its note, 2 the tool call and the procedure drop in, with their note, 3 the caption: the method's name and its line.
  diagram: ticket: [3 lines], agent, window { cap, instr, sub, ticket }, descs: [five skill names, the matching one first], match: [2 or 3 lines], call, proc: [label, sub], enters: [2 lines], name, line. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t } = useDg()
const rows = computed(() => (t.value.descs ?? []).map((l: string, i: number) => (i === 0 ? { label: l, hi: 1 } : l)))
const more = computed(() => [
  { label: t.value.call, h: 22, size: 13, mono: true, at: 2 },
  { h: 34, at: 2 },
])
</script>

<template>
  <div>
    <svg class="dg" viewBox="0 0 868 330">
      <SkillTicket :lines="t.ticket" :agent="t.agent" />

      <SkillWindow :h="290" :row-h="20" mono :cap="t.window.cap" :instr="t.window.instr" :sub="t.window.sub" :ticket="t.window.ticket" :rows="rows" :more="more">
        <template #slab="{ i, box }">
          <g v-if="i === 3">
            <text :x="box.x + box.w / 2" :y="box.y + 15" text-anchor="middle" style="font-size:15px">{{ t.proc[0] }}</text>
            <text :x="box.x + box.w / 2" :y="box.y + 29" text-anchor="middle" style="font-size:13px; font-weight:400">{{ t.proc[1] }}</text>
          </g>
        </template>
        <template #default="{ s, rows: r }">
          <DgStep v-slot="{ now }" :at="1">
            <text x="572" :y="r[0].y + 4" class="dg-b" :class="{ 'dg-violet': now }" style="font-size:17px">{{ t.match[0] }}</text>
            <text v-for="(l, j) in t.match.slice(1)" :key="j" x="572" :y="r[0].y + 26 + j * 20" class="dg-note">{{ l }}</text>
          </DgStep>
          <DgStep v-slot="{ now }" :at="2">
            <text x="572" :y="s[3].y + 12" class="dg-b" :class="{ 'dg-violet': now }" style="font-size:17px">{{ t.enters[0] }}</text>
            <text x="572" :y="s[3].y + 34" class="dg-note">{{ t.enters[1] }}</text>
          </DgStep>
        </template>
      </SkillWindow>
    </svg>

    <div v-click="3" style="display: flex; align-items: baseline; gap: 14px; margin-top: 2px">
      <span class="ix-cap">{{ t.name }}</span>
      <span style="font-size: 15px; color: #8a88a3">{{ t.line }}</span>
    </div>
  </div>
</template>
