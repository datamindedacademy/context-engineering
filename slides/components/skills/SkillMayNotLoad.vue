<!-- Skills, "A skill may not load". The cracked-vacuum ticket and the agent on the left (SkillTicket); the window (SkillWindow, same frame as "One procedure per ticket"): the instructions block with one line per skill, the ticket, and no skill loaded. Right, below: the skill on disk with its steps 4 and 5 (the limits), not loaded. The refund call drops in with nothing to stop it; the refund tool's refusal drops in on top: the check that holds is in code, drawn as the Introduction's code box with an arrow into the refusal.
  State 01: the ticket, the agent and the window (no line violet). Clicks: 1 the skill on disk (cap, file, steps), dashed to its line in the instructions, 2 the refund call drops in coral (the danger), with one coral line, 3 the refusal drops in (one word), with the code box, its arrow into the refusal and one bold line. The skill card, the call and its line turn grey once the next click passes. No grey notes since the simplification of 29 November 2026 (in the notes).
  diagram: ticket: [lines], agent, window { cap, instr, sub, ticket }, descs: [five skill names, the refund one first], skill: { cap, file, step: [2 lines] }, call, danger, result, code (the code box's label), held (each one string). -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t } = useDg()
const more = computed(() => [
  { label: t.value.call, h: 22, size: 13, mono: true, at: 2 },
  { h: 30, at: 3 },
])
// the slab of the call and of the refusal: after the instructions block and the ticket
const CALL = 2, RES = 3
const MONO = { fontFamily: 'ui-monospace, Menlo, monospace', fontSize: '15px' }
const MONO_S = { fontFamily: 'ui-monospace, Menlo, monospace', fontSize: '13px' }
</script>

<template>
  <svg class="dg" viewBox="0 0 868 330">
    <SkillTicket :lines="t.ticket" :agent="t.agent" :y="74" />

    <SkillWindow :h="290" :row-h="20" mono :cap="t.window.cap" :instr="t.window.instr" :sub="t.window.sub" :ticket="t.window.ticket" :rows="t.descs" :more="more">
      <template #slab="{ i, box, now: sn }">
        <!-- the call is the danger while it is new: coral, not violet -->
        <g v-if="i === CALL && sn" class="dg-slab-c">
          <rect :x="box.x" :y="box.y" :width="box.w" :height="box.h" rx="5" />
          <text :x="box.x + box.w / 2" :y="Math.round(box.y + box.h / 2 + 13 * 0.35)" text-anchor="middle" :style="MONO_S">{{ t.call }}</text>
        </g>
        <g v-if="i === RES">
          <text :x="box.x + box.w / 2" :y="box.y + 21" text-anchor="middle" style="font-size:15px">{{ t.result }}</text>
        </g>
      </template>
      <template #default="{ s, rows: r, ix }">
        <DgStep v-slot="{ now: n }" :at="1" after="done" :cap="t.skill.cap" :cx="580" :cy="178">
          <path :d="`M${r[0].x + r[0].w + 4} ${r[0].y + r[0].h / 2} H580`" class="dg-line g dash" />
          <rect x="580" y="190" width="270" height="104" rx="8" class="ix-card" :style="{ strokeDasharray: '6 5', ...(n ? { stroke: '#543edc' } : {}) }" />
          <text x="598" y="218" class="dg-b" :class="{ 'dg-violet': n }" :style="MONO">{{ t.skill.file }}</text>
          <text v-for="(l, j) in t.skill.step" :key="j" x="598" :y="248 + j * 24" style="font-size:16px">{{ l }}</text>
        </DgStep>
        <DgStep v-slot="{ now: n }" :at="2" after="done">
          <text x="580" :y="s[ix.more].y + 17" class="dg-b" :style="{ fontSize: '17px', fill: n ? '#c2412a' : undefined }">{{ t.danger }}</text>
        </DgStep>
        <DgStep v-slot="{ now: n }" :at="3">
          <DgArrow :d="`M576 ${s[RES].y + s[RES].h / 2} H${s[RES].x + s[RES].w + 4}`" :tone="n ? 'violet' : 'navy'" />
          <DgSlab :x="580" :y="s[RES].y + s[RES].h / 2 - 15" :w="62" :h="30" :label="t.code" bold :tone="n ? 'violet' : 'navy'" />
          <text x="658" :y="s[RES].y + s[RES].h / 2 + 6" class="dg-b" :class="{ 'dg-violet': n }" style="font-size:17px">{{ t.held }}</text>
        </DgStep>
      </template>
    </SkillWindow>
  </svg>
</template>
