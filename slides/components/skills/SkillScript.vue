<!-- Skills, "A script runs outside the window". Callback of "Three levels" (same window, grey: the instructions block with the skill's description line, the skill tools when window.tools is given, the ticket and the loaded body); the skill's script runs outside the window, and only its output drops in.
  State 01: the grey window. Clicks: 1 the call to the script drops in, the step that asks for it on the left of the body (the step must say "run"), the script appears outside the window (a box with its name and a few grey lines of its code) with its arrow and note (its code stays outside), 2 the output drops in (its real first lines), with the arrow back and its note on the left; the call, its arrow and the step's note turn grey.
  diagram: window { cap, instr, sub, ticket, tools?: [label, sub] }, desc, body, step: [2 lines], call, script, code: [three short lines of the script], outside: [2 lines], output: [lines], back: [2 lines]. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t } = useDg()
const MONO = { fontFamily: 'ui-monospace, Menlo, monospace', fontSize: '13px' }
const rows = computed(() => [{ label: t.value.desc, size: 14 }])
// the skill tools, grey, as on "Three levels"
const tools = computed(() => (t.value.window?.tools ? { label: t.value.window.tools[0], sub: t.value.window.tools[1], h: 38, tone: 'soft', muted: true } : undefined))
// the index of the output slab: 0 instructions, (tools), ticket, body, call, output
const OUT = computed(() => (tools.value ? 5 : 4))
const more = computed(() => [
  { label: t.value.body, h: tools.value ? 44 : 56, tone: 'soft', muted: true },
  { label: t.value.call, h: 22, size: 13, mono: true, at: 1 },
  { h: tools.value ? 54 : 70, at: 2 },
])
</script>

<template>
  <svg class="dg" viewBox="0 0 868 360">
    <SkillWindow :cap="t.window.cap" :instr="t.window.instr" :sub="t.window.sub" :ticket="t.window.ticket" :rows="rows" :row-h="24" :tools="tools" :more="more" muted>
      <template #slab="{ i, box }">
        <!-- the output slab (0 instructions, then the tools when given, the ticket, the body, the call) -->
        <g v-if="i === OUT">
          <text v-for="(l, j) in t.output" :key="j" :x="box.x + 12" :y="box.y + 22 + j * 19" style="font-size:13px">{{ l }}</text>
        </g>
      </template>
      <template #default="{ s, ix }">
        <DgStep v-if="t.step" v-slot="{ now: n }" :at="1" after="done">
          <text x="312" :y="s[ix.more].y + 24" text-anchor="end" class="dg-b" :class="{ 'dg-violet': n }" style="font-size:17px">{{ t.step[0] }}</text>
          <text x="312" :y="s[ix.more].y + 46" text-anchor="end" class="dg-note">{{ t.step[1] }}</text>
          <DgArrow :d="`M318 ${s[ix.more].y + 18} H${s[ix.more].x - 6}`" :tone="n ? 'violet' : 'grey'" />
        </DgStep>
        <DgStep v-slot="{ now: n }" :at="1">
          <DgArrow :d="`M532 ${s[ix.more + 1].y + 11} H612`" :tone="n ? 'violet' : 'grey'" />
          <DgSlab :x="620" :y="s[ix.more + 1].y - 11" :w="220" :h="100" :rx="8" tone="navy">
            <text x="730" :y="s[ix.more + 1].y + 13" text-anchor="middle" class="dg-b" style="font-size:15px">{{ t.script }}</text>
            <text v-for="(l, j) in t.code" :key="j" x="636" :y="s[ix.more + 1].y + 38 + j * 18" :style="{ ...MONO, fill: '#8a88a3' }">{{ l }}</text>
          </DgSlab>
          <text x="620" :y="s[ix.more + 1].y + 116" class="dg-b" :class="{ 'dg-violet': n }" style="font-size:17px">{{ t.outside[0] }}</text>
          <text x="620" :y="s[ix.more + 1].y + 138" class="dg-note">{{ t.outside[1] }}</text>
        </DgStep>
        <DgStep v-slot="{ now: n }" :at="2">
          <DgArrow :d="`M730 ${s[ix.more + 1].y - 13} V${s[ix.more + 2].y + 30} H534`" :tone="n ? 'violet' : 'navy'" />
          <text x="312" :y="s[ix.more + 2].y + 36" text-anchor="end" class="dg-b" :class="{ 'dg-violet': n }" style="font-size:17px">{{ t.back[0] }}</text>
          <text x="312" :y="s[ix.more + 2].y + 58" text-anchor="end" class="dg-note">{{ t.back[1] }}</text>
        </DgStep>
      </template>
    </SkillWindow>
  </svg>
</template>
