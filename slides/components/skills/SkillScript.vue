<!-- Skills, "A script runs outside the window". Callback of "Three levels" (same window, grey: the instructions, the skill's description, the tool list, the ticket and the loaded body); the skill's script runs outside the window, and only its output drops in.
  State 01: the grey window. Clicks: 1 the call to the script drops in, the script appears outside the window (a box with its name and a few grey lines of its code) with its arrow and note (its code stays outside), 2 the output drops in (its real first lines), with the arrow back and its note on the left; the call and its arrow turn grey.
  diagram: window { cap, base: [instructions, tool list, ticket] }, desc, body, call, script, code: [three short lines of the script], outside: [2 lines], output: [lines], back: [2 lines]. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t } = useDg()
const MONO = { fontFamily: 'ui-monospace, Menlo, monospace', fontSize: '13px' }
const descs = computed(() => [{ label: t.value.desc, mono: false, size: 14 }])
const more = computed(() => [
  { label: t.value.body, h: 56, tone: 'soft', muted: true },
  { label: t.value.call, h: 22, size: 13, mono: true, at: 1 },
  { h: 88, at: 2 },
])
</script>

<template>
  <svg class="dg" viewBox="0 0 868 360">
    <SkillWindow :cap="t.window.cap" :base="t.window.base" :descs="descs" :desc-h="22" :more="more" muted>
      <template #slab="{ i, box }">
        <!-- slab 6: the output (0 instructions, 1 description, 2 tool list, 3 ticket, 4 body, 5 call) -->
        <g v-if="i === 6">
          <text v-for="(l, j) in t.output" :key="j" :x="box.x + 12" :y="box.y + 22 + j * 19" style="font-size:13px">{{ l }}</text>
        </g>
      </template>
      <template #default="{ s, ix }">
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
