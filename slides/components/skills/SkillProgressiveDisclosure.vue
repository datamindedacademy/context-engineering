<!-- Skills, method ("Progressive disclosure"). Draws the slide; the words come from the page's frontmatter `diagram:`.
  Left: the files of trip-planning/ on disk. Middle: a smaller trip window (180 x 300) with its stack. Right: the level of each part.
  Before any click: level 1, the skill description, is lit. Clicks: 1 SKILL.md enters the window (level 2), 2 itinerary-format.md (level 3),
  3 multi-city.md and children.md turn grey: never loaded. The level of the current click is violet; earlier ones turn soft and grey.
  The four 20-high slabs of the stack are plain SVG: DgSlab puts 13px text 1 px low in them.
  diagram: disk, files { format, skill, multi, children, script }, window, stack { instructions, preferences, description, tools, request },
  level1 { cap, note }, level2 { cap, notes: [2] }, level3 { cap, notes: [2] }, never { head, note }. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
const grey = (on: boolean) => ({ fill: on ? '#8a88a3' : '#080635', transition: 'fill 0.4s' })
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <text x="20" y="74" class="dg-cap">{{ t.disk }}</text>
    <IxGlyph kind="doc" :tone="clicks === 2 ? 'violet' : 'navy'" :x="40" :y="132" :s="1.3" />
    <text x="62" y="137" class="dg-b">{{ t.files.format }}</text>
    <IxGlyph kind="doc" :tone="clicks === 1 ? 'violet' : 'navy'" :x="40" :y="181" :s="1.3" />
    <text x="62" y="186" class="dg-b">{{ t.files.skill }}</text>
    <IxGlyph kind="doc" :tone="clicks >= 3 ? 'grey' : 'navy'" :x="40" :y="232" :s="1.3" />
    <text x="62" y="237" class="dg-b" :style="grey(clicks >= 3)">{{ t.files.multi }}</text>
    <IxGlyph kind="doc" :tone="clicks >= 3 ? 'grey' : 'navy'" :x="40" :y="276" :s="1.3" />
    <text x="62" y="281" class="dg-b" :style="grey(clicks >= 3)">{{ t.files.children }}</text>
    <rect x="28" y="310" width="28" height="24" rx="4" style="fill:#fff;stroke:#b4b2c6;stroke-width:2" />
    <path d="M35 318 L40 322 L35 326 M44 327 H50" style="fill:none;stroke:#b4b2c6;stroke-width:1.6;stroke-linecap:round" />
    <text x="62" y="327" class="dg-b" style="fill:#8a88a3">{{ t.files.script }}</text>

    <text x="440" y="30" text-anchor="middle" class="dg-cap">{{ t.window }}</text>
    <rect x="350" y="40" width="180" height="300" rx="12" class="dg-window" />
    <g class="dg-slab"><rect x="362" y="302" width="156" height="26" rx="5" /><text x="440" y="320" text-anchor="middle" style="font-size:14px">{{ t.stack.instructions }}</text><rect x="362" y="278" width="156" height="20" rx="5" /><text x="440" y="292" text-anchor="middle" style="font-size:13px">{{ t.stack.preferences }}</text></g>
    <g :class="clicks === 0 ? 'dg-slab-v' : 'dg-slab'"><rect x="362" y="254" width="156" height="20" rx="5" /><text x="440" y="268" text-anchor="middle" style="font-size:13px">{{ t.stack.description }}</text></g>
    <g class="dg-slab"><rect x="362" y="230" width="156" height="20" rx="5" /><text x="440" y="244" text-anchor="middle" style="font-size:13px">{{ t.stack.tools }}</text></g>
    <g class="dg-slab-s"><rect x="362" y="206" width="156" height="20" rx="5" /><text x="440" y="220" text-anchor="middle" style="font-size:13px">{{ t.stack.request }}</text></g>
    <text x="554" y="268" :class="clicks === 0 ? 'dg-cap dg-violet' : 'dg-cap'">{{ t.level1.cap }}</text>
    <text x="630" y="268" class="dg-note">{{ t.level1.note }}</text>

    <DgStep :at="1" :cap="t.level2.cap" :cx="554" :cy="178" v-slot="{ now: on }">
      <DgArrow d="M140 181 H342" :tone="on ? 'violet' : 'grey'" />
      <DgSlab :x="362" :y="160" :w="156" :h="42" :label="t.files.skill" :tone="on ? 'violet' : 'soft'" />
      <text v-for="(l, i) in t.level2.notes" :key="i" x="630" :y="178 + i * 20" class="dg-note">{{ l }}</text>
    </DgStep>
    <DgStep :at="2" :cap="t.level3.cap" :cx="554" :cy="130" v-slot="{ now: on }">
      <DgArrow d="M222 132 H342" :tone="on ? 'violet' : 'grey'" />
      <DgSlab :x="362" :y="114" :w="156" :h="40" :label="t.files.format" :size="14" :tone="on ? 'violet' : 'soft'" />
      <text v-for="(l, i) in t.level3.notes" :key="i" x="630" :y="130 + i * 20" class="dg-note">{{ l }}</text>
    </DgStep>
    <DgStep :at="3">
      <path d="M178 222 h8 V290 h-8" class="dg-line v" />
      <text x="198" y="252" class="dg-b dg-violet">{{ t.never.head }}</text>
      <text x="198" y="272" class="dg-note">{{ t.never.note }}</text>
    </DgStep>
  </svg>
</template>
