<!-- Skills, method ("A skill is a folder"). Draws the slide; the words come from the page's frontmatter `diagram:`.
  The folder trip-planning/ as a tree, with a tag per kind of content on the right. Clicks: 1 SKILL.md, 2 the three resources, 3 scripts/ and budget_check.py.
  The file of the current click is violet; a tag turns grey once the next click is said.
  diagram: folder, skill { file, tag }, resources { files: [3], notes: [3], tag }, scripts { folder, file, note, tag }. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
// the rows of the three resources (y of the doc glyph; the text sits 6 lower)
const RES = [150, 196, 244]
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <path d="M40 46 V40 a4 4 0 0 1 4 -4 H58 L64 42 H84 a4 4 0 0 1 4 4 V64 a4 4 0 0 1 -4 4 H44 a4 4 0 0 1 -4 -4 Z" style="fill:#e8e8f0;stroke:#080635;stroke-width:2;stroke-linejoin:round" />
    <text x="102" y="60" class="dg-b" style="font-size:19px">{{ t.folder }}</text>
    <DgStep :at="1">
      <path d="M64 76 V104 H90" class="dg-line g" />
      <IxGlyph kind="doc" :tone="clicks === 1 ? 'violet' : 'navy'" :x="112" :y="104" :s="1.1" />
      <text x="134" y="110" class="dg-b" style="font-size:17px">{{ t.skill.file }}</text>
      <g :class="{ 'ix-done': clicks > 1 }">
        <DgTag :x="610" :y="84" :w="240" :h="40" :rx="6" :lines="t.skill.tag" :px="18" />
      </g>
    </DgStep>
    <DgStep :at="2">
      <path d="M64 104 V244 M64 150 H90 M64 196 H90 M64 244 H90" class="dg-line g" />
      <IxGlyph v-for="y in RES" :key="y" kind="doc" :tone="clicks === 2 ? 'violet' : 'navy'" :x="112" :y="y" :s="1.1" />
      <text v-for="(y, i) in RES" :key="y" x="134" :y="y + 6" class="dg-b" style="font-size:17px">{{ t.resources.files[i] }}</text>
      <text v-for="(y, i) in RES" :key="y" x="330" :y="y + 6" class="dg-note">{{ t.resources.notes[i] }}</text>
      <path d="M590 138 h8 V256 h-8" class="dg-line g" />
      <g :class="{ 'ix-done': clicks > 2 }">
        <DgTag :x="610" :y="177" :w="240" :h="40" :rx="6" :lines="t.resources.tag" :px="18" />
      </g>
    </DgStep>
    <DgStep :at="3">
      <path d="M64 244 V292 H90" class="dg-line g" />
      <rect x="98" y="280" width="28" height="24" rx="4" :style="{ fill: '#fff', stroke: clicks === 3 ? '#543edc' : '#080635', strokeWidth: 2 }" />
      <path d="M105 288 L110 292 L105 296 M114 297 H120" :style="{ fill: 'none', stroke: clicks === 3 ? '#543edc' : '#080635', strokeWidth: 1.6, strokeLinecap: 'round' }" />
      <text x="134" y="298" class="dg-b" style="font-size:17px">{{ t.scripts.folder }}</text>
      <path d="M112 306 V322 H130" class="dg-line g" />
      <text x="138" y="327" class="dg-b" style="font-size:15px">{{ t.scripts.file }}</text>
      <text x="330" y="327" class="dg-note">{{ t.scripts.note }}</text>
      <DgTag :x="610" :y="278" :w="240" :h="40" :rx="6" :lines="t.scripts.tag" :px="18" />
    </DgStep>
  </svg>
</template>
