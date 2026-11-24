<!-- Skills, "One procedure per ticket". The ticket and the agent on the left (SkillTicket); the window (SkillWindow, same frame as "The instructions grow") holds five short skill descriptions instead of five procedures; one procedure enters for this ticket, as tall as on "The instructions grow". The method's name and the history line under the drawing.
  State 01: the ticket, the agent and the window with the five descriptions. Clicks: 1 the broken-item description turns violet (its description matches the ticket), with its note, 2 the tool call and the procedure drop in, with their note, 3 the caption: the method's name and the history line, and the small four moves diagram (DgFourMoves) right of the window, load it just in time lit.
  diagram: ticket: [3 lines], customer, agent, window { cap, base: [instructions, tool list, ticket] }, descs: [five skill names], match: [2 or 3 lines], call, proc: [label, sub], enters: [2 lines], name, history, move: the move's name under the small diagram. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t } = useDg()
const descs = computed(() => (t.value.descs ?? []).map((l: string, i: number) => (i === 0 ? { label: l, hi: 1 } : l)))
const more = computed(() => [
  { label: t.value.call, h: 22, size: 13, mono: true, at: 2 },
  { h: 32, at: 2 },
])
// the procedure slab: after the instructions, the descriptions, the tool list, the ticket and the call
const PROC = computed(() => 4 + (t.value.descs ?? []).length)
</script>

<template>
  <div>
    <svg class="dg" viewBox="0 0 868 330">
      <SkillTicket :lines="t.ticket" :customer="t.customer" :agent="t.agent" />

      <SkillWindow :h="290" :desc-h="18" :cap="t.window.cap" :base="t.window.base" :descs="descs" :more="more">
        <template #slab="{ i, box }">
          <g v-if="i === PROC">
            <text :x="box.x + box.w / 2" :y="box.y + 14" text-anchor="middle" style="font-size:15px">{{ t.proc[0] }}</text>
            <text :x="box.x + box.w / 2" :y="box.y + 27" text-anchor="middle" style="font-size:13px; font-weight:400">{{ t.proc[1] }}</text>
          </g>
        </template>
        <template #default="{ s, ix }">
          <DgStep v-slot="{ now }" :at="1">
            <text x="580" :y="s[ix.descs[0]].y + 4" class="dg-b" :class="{ 'dg-violet': now }" style="font-size:17px">{{ t.match[0] }}</text>
            <text v-for="(l, j) in t.match.slice(1)" :key="j" x="580" :y="s[ix.descs[0]].y + 26 + j * 20" class="dg-note">{{ l }}</text>
          </DgStep>
          <DgStep v-slot="{ now }" :at="2">
            <text x="580" :y="s[ix.more + 1].y + 12" class="dg-b" :class="{ 'dg-violet': now }" style="font-size:17px">{{ t.enters[0] }}</text>
            <text x="580" :y="s[ix.more + 1].y + 34" class="dg-note">{{ t.enters[1] }}</text>
          </DgStep>
          <DgStep :at="3">
            <DgFourMoves small :x="600" :y="118" :s="0.28" lit="load" :names="[t.move, '', '', '']" />
          </DgStep>
        </template>
      </SkillWindow>
    </svg>

    <div v-click="3" style="display: flex; align-items: baseline; gap: 14px; margin-top: 2px">
      <span class="ix-cap">{{ t.name }}</span>
      <span style="font-size: 15px; color: #8a88a3">{{ t.history }}</span>
    </div>
  </div>
</template>
