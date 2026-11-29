<!-- Skills, "A skill enters the window in three levels". The three levels as three moments of the same window, side by side, in the form of the Introduction's "The whole window is reread every turn" (IntroWholeWindow): LEVEL 1 the window as every ticket starts (the instructions with the skill's description line, the skill tools, the ticket), LEVEL 2 the same window once a ticket matches (the SKILL.md body drops in), LEVEL 3 when a step needs more (a reference drops in on top). Under each window its moment, one bold line. The parts on disk are not drawn: each slab names its part. Redesigned 30 November 2026 from the approved draft.
  State 01: the LEVEL 1 window. Clicks: 1 its description line and the skill tools turn violet and "always" appears under it; 2 the LEVEL 2 window, the body drops in (violet at its click), "on a match"; 3 the LEVEL 3 window, the reference drops in, "when a step needs it". The line under the current window is violet, earlier lines navy.
  diagram: window { instr, ticket, tools: [label] }, levels: [{ slab, cap, main }] (three: description, SKILL.md body, a reference). -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
const L = computed(() => t.value.levels ?? [])
const X = [40, 334, 628], Y = 40, W = 200, H = 270
const rows = (n: number) => [{ label: L.value[0]?.slab, size: 14, ...(n === 0 ? { hi: 1 } : {}) }]
const tools = (n: number) => ({ label: t.value.window.tools[0], ...(n === 0 ? { hi: 1 } : {}) })
const body = (n: number) => ({ label: L.value[1]?.slab, h: 88, ...(n === 1 ? { at: 2 } : {}) })
const more = (n: number) => (n === 0 ? [] : n === 1 ? [body(1)] : [body(2), { label: L.value[2]?.slab, h: 40, at: 3 }])
</script>

<template>
  <svg class="dg" viewBox="0 0 868 346" style="margin-top: 38px">
    <template v-for="n in [0, 1, 2]" :key="n">
      <DgStep :at="n + 1" :appear="n > 0">
        <SkillWindow :x="X[n]" :y="Y" :w="W" :h="H" :cap="L[n]?.cap" :instr="t.window.instr" :ticket="t.window.ticket" :rows="rows(n)" :row-h="24" :tools="tools(n)" :more="more(n)" />
      </DgStep>
      <DgStep :at="n + 1">
        <text :x="X[n] + W / 2" :y="Y + H + 30" text-anchor="middle" class="dg-b" :class="{ 'dg-violet': now(n + 1) }" style="font-size:18px">{{ L[n]?.main }}</text>
      </DgStep>
    </template>
  </svg>
</template>
