<!-- Skills, "Three levels". Generic: the parts of a skill on the left (its description, its body, its references and scripts), each level with its window slab, not in file order (without disk.folder no folder card is drawn, so the column does not read as a file), the window in the middle (SkillWindow: the instructions block with the skill's one line, the skill tools, and the ticket), and each level entering the window at its own time; the level caps on the right.
  State 01: the skill on disk and the window with the instructions (the skill's description line inside) and the ticket. Clicks: 1 level 1 (the description, on disk and in the window, and the skill tools, violet: they are there from the start), 2 level 2 (the body drops in on a match), 3 level 3 (a reference drops in when a step needs it). Each level's arrow and cap turn grey once the next click passes.
  diagram: disk: { cap, folder? }, window { cap, instr, sub?, ticket, tools: [label, sub?] }, levels: [{ disk, mono?, slab, cap, main, note? }] (three: description, body, references and scripts; disk: one line or [line, sub line]; mono: the disk line in monospace). The cap, main and note of each level are centred on its slab. The slide gives no sub lines and no notes: one cap and one bold line per level. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
const L = computed(() => t.value.levels ?? [])
const rows = computed(() => [{ label: L.value[0]?.slab, hi: 1, size: 14 }])
// the cap of a level's text, so that the block (cap, main, note?) is centred on its slab
const capY = (b: { y: number, h: number }, lv: any) => Math.round(b.y + b.h / 2 - (lv.note ? 17 : 6))
const diskLines = (lv: any) => (Array.isArray(lv.disk) ? lv.disk : [lv.disk])
const MONO = 'ui-monospace, Menlo, monospace'
// the skill tools: their definitions sit in the window on every call, like the description
const tools = computed(() => (t.value.window?.tools ? { label: t.value.window.tools[0], sub: t.value.window.tools[1], h: t.value.window.tools[1] ? 38 : 26, hi: 1 } : undefined))
const more = computed(() => [
  { label: L.value[1]?.slab, h: 88, at: 2 },
  { label: L.value[2]?.slab, h: 40, at: 3 },
])
</script>

<template>
  <svg class="dg" viewBox="0 0 868 360">
    <SkillWindow :cap="t.window.cap" :instr="t.window.instr" :sub="t.window.sub" :ticket="t.window.ticket" :rows="rows" :row-h="24" :tools="tools" :more="more">
      <template #default="{ s, rows: r, ix }">
        <text x="56" y="20" class="dg-cap">{{ t.disk.cap }}</text>
        <template v-if="t.disk.folder">
          <rect x="40" y="30" width="250" height="310" rx="10" class="ix-card" />
          <text x="58" y="62" class="dg-b" style="font-family: ui-monospace, Menlo, monospace; font-size:15px">{{ t.disk.folder }}</text>
        </template>

        <g v-for="(lv, i) in L" :key="i">
          <template v-for="b in [i === 0 ? r[0] : s[ix.more + i - 1]]" :key="b.y">
          <DgSlab :x="56" :y="b.y" :w="218" :h="b.h" :tone="now(i + 1) ? 'violet' : 'paper'">
            <text v-for="(l, j) in diskLines(lv)" :key="j" :x="165" :y="Math.round(b.y + (b.h - (diskLines(lv).length - 1) * 20) / 2 + 5 + j * 20)" text-anchor="middle"
              :style="j === 0 ? { fontSize: '14px', ...(lv.mono ? { fontFamily: MONO } : {}) } : { fontSize: '13px', fontWeight: 400 }">{{ l }}</text>
          </DgSlab>
          <DgStep v-slot="{ now: n }" :at="i + 1" after="done">
            <DgArrow :d="`M278 ${b.y + b.h / 2} H${b.x - 6}`" :tone="n ? 'violet' : 'grey'" />
            <text x="572" :y="capY(b, lv)" class="dg-cap" :class="{ 'dg-violet': n }">{{ lv.cap }}</text>
            <text x="572" :y="capY(b, lv) + 22" class="dg-b" style="font-size:17px">{{ lv.main }}</text>
            <text v-if="lv.note" x="572" :y="capY(b, lv) + 44" class="dg-note">{{ lv.note }}</text>
          </DgStep>
          </template>
        </g>
      </template>
    </SkillWindow>
  </svg>
</template>
