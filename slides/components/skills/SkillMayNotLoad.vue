<!-- Skills, "A skill may not load". The cracked-vacuum ticket and the agent on the left (SkillTicket); the window (SkillWindow, same frame as "One procedure per ticket") with the five descriptions and no skill loaded. Right, below: the skill on disk with its step 6 (the refund limit), not loaded. The refund call drops in with nothing to stop it; the refund tool's refusal drops in on top: the check that holds is in code.
  State 01: the ticket, the agent and the window (no description violet). Clicks: 1 the skill on disk (cap, file, step 6), dashed to its description, 2 the refund call drops in coral (the danger), with its note, 3 the refusal drops in, with its note (the check in code). The skill card, the call and its note turn grey once the next click passes.
  diagram: ticket: [lines], customer, agent, window { cap, base: [instructions, tool list, ticket] }, descs: [five skill names], skill: { cap, file, step: [2 lines] }, call, danger: [2 lines], result: [label, sub], held: [2 lines]. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t } = useDg()
const more = computed(() => [
  { label: t.value.call, h: 22, size: 13, mono: true, at: 2 },
  { h: 34, at: 3 },
])
// the slab of the call and of the refusal: after the instructions, the descriptions, the tool list and the ticket
const CALL = computed(() => 3 + (t.value.descs ?? []).length)
const RES = computed(() => CALL.value + 1)
const MONO = { fontFamily: 'ui-monospace, Menlo, monospace', fontSize: '15px' }
const MONO_S = { fontFamily: 'ui-monospace, Menlo, monospace', fontSize: '13px' }
</script>

<template>
  <svg class="dg" viewBox="0 0 868 330">
    <SkillTicket :lines="t.ticket" :customer="t.customer" :agent="t.agent" :y="62" />

    <SkillWindow :h="290" :desc-h="18" :cap="t.window.cap" :base="t.window.base" :descs="t.descs" :more="more">
      <template #slab="{ i, box, now: sn }">
        <!-- the call is the danger while it is new: coral, not violet -->
        <g v-if="i === CALL && sn" class="dg-slab-c">
          <rect :x="box.x" :y="box.y" :width="box.w" :height="box.h" rx="5" />
          <text :x="box.x + box.w / 2" :y="Math.round(box.y + box.h / 2 + 13 * 0.35)" text-anchor="middle" :style="MONO_S">{{ t.call }}</text>
        </g>
        <g v-if="i === RES">
          <text :x="box.x + box.w / 2" :y="box.y + 15" text-anchor="middle" style="font-size:15px">{{ t.result[0] }}</text>
          <text :x="box.x + box.w / 2" :y="box.y + 29" text-anchor="middle" style="font-size:13px; font-weight:400">{{ t.result[1] }}</text>
        </g>
      </template>
      <template #default="{ s, ix }">
        <DgStep v-slot="{ now: n }" :at="1" after="done" :cap="t.skill.cap" :cx="580" :cy="186">
          <path :d="`M${s[ix.descs[0]].x + s[ix.descs[0]].w + 4} ${s[ix.descs[0]].y + s[ix.descs[0]].h / 2} H580`" class="dg-line g dash" />
          <rect x="580" y="198" width="270" height="104" rx="8" class="ix-card" :style="{ strokeDasharray: '6 5', ...(n ? { stroke: '#543edc' } : {}) }" />
          <text x="598" y="226" class="dg-b" :class="{ 'dg-violet': n }" :style="MONO">{{ t.skill.file }}</text>
          <text v-for="(l, j) in t.skill.step" :key="j" x="598" :y="256 + j * 24" style="font-size:16px">{{ l }}</text>
        </DgStep>
        <DgStep v-slot="{ now: n }" :at="2" after="done">
          <text x="580" :y="s[ix.more].y + 18" class="dg-b" :style="{ fontSize: '17px', fill: n ? '#c2412a' : undefined }">{{ t.danger[0] }}</text>
          <text x="580" :y="s[ix.more].y + 40" class="dg-note">{{ t.danger[1] }}</text>
        </DgStep>
        <DgStep v-slot="{ now: n }" :at="3">
          <text x="580" :y="s[RES].y + 4" class="dg-b" :class="{ 'dg-violet': n }" style="font-size:17px">{{ t.held[0] }}</text>
          <text x="580" :y="s[RES].y + 24" class="dg-note">{{ t.held[1] }}</text>
        </DgStep>
      </template>
    </SkillWindow>
  </svg>
</template>
