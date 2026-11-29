<!-- Skills, "A script runs outside the window". Callback of "Three levels" (same window, grey: the instructions block with the skill's description line, the skill tools when window.tools is given, the ticket and the loaded body); the skill's script runs outside the window, and only its output drops in.
  State 01: the grey window. Clicks: 1 the call to the script drops in, the step that asks for it on the left of the body (one bold line; the step must say "run"), the script appears outside the window (a box with its name and a few grey lines of its code) with its arrow and its label under it (one bold line: it runs outside), 2 the output drops in (its real first lines), with the arrow back and its label on the left (one bold line); the call, its arrow and the step's label turn grey.
  diagram: window { cap, instr, sub?, ticket, tools?: [label, sub?] }, desc, body, step (one line), call, script, code: [three short lines of the script], outside (one line), output: [lines], back (one line). -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t } = useDg()
const MONO = { fontFamily: 'ui-monospace, Menlo, monospace', fontSize: '13px' }
const rows = computed(() => [{ label: t.value.desc, size: 14 }])
// the skill tools, grey, as on "Three levels"
const tools = computed(() => (t.value.window?.tools ? { label: t.value.window.tools[0], sub: t.value.window.tools[1], h: t.value.window.tools[1] ? 38 : 26, tone: 'soft', muted: true } : undefined))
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
          <text x="312" :y="s[ix.more].y + s[ix.more].h / 2 + 6" text-anchor="end" class="dg-b" :class="{ 'dg-violet': n }" style="font-size:17px">{{ t.step }}</text>
          <DgArrow :d="`M318 ${s[ix.more].y + s[ix.more].h / 2} H${s[ix.more].x - 6}`" :tone="n ? 'violet' : 'grey'" />
        </DgStep>
        <DgStep v-slot="{ now: n }" :at="1">
          <DgArrow :d="`M532 ${s[ix.more + 1].y + 11} H612`" :tone="n ? 'violet' : 'grey'" />
          <DgSlab :x="620" :y="s[ix.more + 1].y - 11" :w="220" :h="100" :rx="8" tone="navy">
            <text x="730" :y="s[ix.more + 1].y + 13" text-anchor="middle" class="dg-b" style="font-size:15px">{{ t.script }}</text>
            <text v-for="(l, j) in t.code" :key="j" x="636" :y="s[ix.more + 1].y + 38 + j * 18" :style="{ ...MONO, fill: '#8a88a3' }">{{ l }}</text>
          </DgSlab>
          <text x="620" :y="s[ix.more + 1].y + 116" class="dg-b" :class="{ 'dg-violet': n }" style="font-size:17px">{{ t.outside }}</text>
        </DgStep>
        <DgStep v-slot="{ now: n }" :at="2">
          <DgArrow :d="`M730 ${s[ix.more + 1].y - 13} V${s[ix.more + 2].y + 30} H534`" :tone="n ? 'violet' : 'navy'" />
          <text x="312" :y="s[ix.more + 2].y + s[ix.more + 2].h / 2 + 6" text-anchor="end" class="dg-b" :class="{ 'dg-violet': n }" style="font-size:17px">{{ t.back }}</text>
        </DgStep>
      </template>
    </SkillWindow>
  </svg>
</template>
