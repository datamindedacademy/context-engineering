<!-- Skills, "One procedure per ticket". The ticket and the agent on the left (SkillTicket); the window (SkillWindow, same frame as "The instructions grow"): the instructions block now holds one short line per skill instead of five procedures; one procedure enters for this ticket, as tall as a procedure row on "The instructions grow". The method's name and one line under the drawing (the history has a slide of its own since 27 November 2026).
  State 01: the ticket, the agent and the window: the instructions block with one line per skill, the ticket. Clicks: 1 the matching line turns violet (its description matches the ticket), with its label (one bold line), 2 the tool call and the procedure drop in, with their label (one bold line), 3 the caption: the method's name and its line.
  diagram: ticket: [3 lines], agent, window { cap, instr, sub, ticket }, descs: [five skill names, the matching one first], match (one line), call, proc (the procedure slab's label), enters (one line), name, line. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t } = useDg()
const rows = computed(() => (t.value.descs ?? []).map((l: string, i: number) => (i === 0 ? { label: l, hi: 1 } : l)))
const more = computed(() => [
  { label: t.value.call, h: 22, size: 13, mono: true, at: 2 },
  { label: t.value.proc, h: 30, at: 2 },
])
</script>

<template>
  <div>
    <svg class="dg" viewBox="0 0 868 330">
      <SkillTicket :lines="t.ticket" :agent="t.agent" />

      <SkillWindow :h="290" :row-h="20" mono :cap="t.window.cap" :instr="t.window.instr" :sub="t.window.sub" :ticket="t.window.ticket" :rows="rows" :more="more">
        <template #default="{ s, rows: r }">
          <DgStep v-slot="{ now }" :at="1">
            <text x="572" :y="r[0].y + r[0].h / 2 + 6" class="dg-b" :class="{ 'dg-violet': now }" style="font-size:17px">{{ t.match }}</text>
          </DgStep>
          <DgStep v-slot="{ now }" :at="2">
            <text x="572" :y="s[3].y + s[3].h / 2 + 6" class="dg-b" :class="{ 'dg-violet': now }" style="font-size:17px">{{ t.enters }}</text>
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
