<!-- Skills, "The instructions grow". The ticket and the agent on the left (SkillTicket); the window (SkillWindow) with the ticket and the instructions, drawn as one block that holds the five procedures. The ticket needs one; the other four are read on every turn anyway.
  State 01: the ticket, the agent and the window: the instructions block with its five procedure rows, the ticket. Clicks: 1 the row of the procedure this ticket needs (the first) turns violet, with its note, 2 a bracket beside the other four rows, with its note (read on every turn anyway).
  diagram: ticket: [3 lines], agent, window { cap, instr, sub, ticket }, procs: [five names, the one this ticket needs first], needed: [2 lines], others: [2 lines]. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
const rows = computed(() => (t.value.procs ?? []).map((l: string, i: number) => (i === 0 ? { label: l, hi: 1 } : l)))
</script>

<template>
  <svg class="dg" viewBox="0 0 868 340">
    <SkillTicket :lines="t.ticket" :agent="t.agent" :to="316" />

    <SkillWindow :h="290" :row-h="30" :cap="t.window.cap" :instr="t.window.instr" :sub="t.window.sub" :ticket="t.window.ticket" :rows="rows">
      <template #default="{ rows: r }">
        <DgStep v-slot="{ now: n }" :at="1">
          <text x="572" :y="r[0].y + 12" class="dg-b" :class="{ 'dg-violet': n }" style="font-size:17px">{{ t.needed[0] }}</text>
          <text x="572" :y="r[0].y + 34" class="dg-note">{{ t.needed[1] }}</text>
        </DgStep>
        <DgStep :at="2">
          <path :d="`M550 ${r[1].y} h8 V${r[4].y + r[4].h} h-8`" class="dg-line" :class="now(2) ? 'v' : 'g'" />
          <text x="572" :y="Math.round((r[1].y + r[4].y + r[4].h) / 2) - 4" class="dg-b" :class="{ 'dg-violet': now(2) }" style="font-size:17px">{{ t.others[0] }}</text>
          <text x="572" :y="Math.round((r[1].y + r[4].y + r[4].h) / 2) + 18" class="dg-note">{{ t.others[1] }}</text>
        </DgStep>
      </template>
    </SkillWindow>
  </svg>
</template>
