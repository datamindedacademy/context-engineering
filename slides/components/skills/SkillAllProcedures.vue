<!-- Skills, "The instructions grow". The ticket and the agent on the left (SkillTicket); the window (SkillWindow) with all five procedures pasted into the instructions (a bracket on the left marks them as part of the instructions), read on every turn; the ticket needs one. The window is nearly full.
  State 01: the ticket, the agent and the window with the instructions and the five procedures, the bracket. Clicks: 1 the broken-item procedure turns violet, with its note, 2 a bracket over the other four, with its note (read on every turn).
  diagram: ticket: [3 lines], customer, agent, window { cap, base: [instructions, tool list, ticket] }, procs: [five names], procSub (the second line of every procedure slab), pasted (the cap of the instructions bracket), needed: [2 lines], others: [2 lines]. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
// the procedure slabs carry no label: the slab slot draws the name and the sub line
const procs = computed(() => (t.value.procs ?? []).map((_: string, i: number) => (i === 0 ? { hi: 1 } : {})))
</script>

<template>
  <svg class="dg" viewBox="0 0 868 340">
    <SkillTicket :lines="t.ticket" :customer="t.customer" :agent="t.agent" :to="282" />

    <SkillWindow :h="290" :proc-h="32" :cap="t.window.cap" :base="t.window.base" :procs="procs">
      <template #slab="{ i, box }">
        <g v-if="i >= 1 && i <= (t.procs ?? []).length">
          <text :x="box.x + box.w / 2" :y="box.y + 14" text-anchor="middle" style="font-size:15px">{{ t.procs[i - 1] }}</text>
          <text :x="box.x + box.w / 2" :y="box.y + 27" text-anchor="middle" style="font-size:13px; font-weight:400">{{ t.procSub }}</text>
        </g>
      </template>
      <template #default="{ s, ix }">
        <path :d="`M324 ${s[0].y + s[0].h} h-8 V${s[ix.procs[4]].y} h8`" class="dg-line" />
        <text :x="304" :y="Math.round((s[0].y + s[0].h + s[ix.procs[4]].y) / 2)" text-anchor="middle" class="dg-cap"
          :transform="`rotate(-90 304 ${Math.round((s[0].y + s[0].h + s[ix.procs[4]].y) / 2)})`">{{ t.pasted }}</text>
        <DgStep v-slot="{ now: n }" :at="1">
          <text x="580" :y="s[ix.procs[0]].y + 12" class="dg-b" :class="{ 'dg-violet': n }" style="font-size:17px">{{ t.needed[0] }}</text>
          <text x="580" :y="s[ix.procs[0]].y + 34" class="dg-note">{{ t.needed[1] }}</text>
        </DgStep>
        <DgStep :at="2">
          <path :d="`M556 ${s[ix.procs[4]].y} h8 V${s[ix.procs[1]].y + s[ix.procs[1]].h} h-8`" class="dg-line" :class="now(2) ? 'v' : 'g'" />
          <text x="580" :y="Math.round((s[ix.procs[4]].y + s[ix.procs[1]].y + s[ix.procs[1]].h) / 2) - 4" class="dg-b" :class="{ 'dg-violet': now(2) }" style="font-size:17px">{{ t.others[0] }}</text>
          <text x="580" :y="Math.round((s[ix.procs[4]].y + s[ix.procs[1]].y + s[ix.procs[1]].h) / 2) + 18" class="dg-note">{{ t.others[1] }}</text>
        </DgStep>
      </template>
    </SkillWindow>
  </svg>
</template>
