<!-- Skills (draft v2), "A skill is a folder with a SKILL.md". The folder as a tree on the left, what each part is on the right, and where the folder lives at the far right (a small choice group, as on the RAG chunking slide).
  State 01: the folder and SKILL.md, the one required file (violet). Clicks: 1 the three optional parts, one row each; 2 where the folder lives.
  diagram: folder, required (cap), optional (cap), parts: [{ name, main }] (four: SKILL.md first, then the optional folders), where { cap, places: [2 labels] }. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
const MONO = 'ui-monospace, Menlo, monospace'
const RY = [104, 190, 242, 294]
</script>

<template>
  <svg class="dg" viewBox="0 0 868 340">
    <SkvFolder :x="20" :y="14" :w="48" :h="38" />
    <text x="82" y="42" class="dg-b" :style="{ fontSize: '19px', fontFamily: MONO }">{{ t.folder }}</text>
    <path :d="`M44 58 V${now(0) ? RY[0] : RY[3]}`" class="dg-line g" />

    <!-- SKILL.md, required -->
    <path :d="`M44 ${RY[0]} H78`" class="dg-line g" />
    <SkvDoc :x="84" :y="RY[0] - 24" :w="38" :h="48" :lines="4" :tone="now(0) ? 'violet' : 'navy'" />
    <text x="136" :y="RY[0] + 6" class="dg-b" :style="{ fontSize: '17px', fontFamily: MONO, fill: now(0) ? '#543edc' : '#080635' }">{{ t.parts[0].name }}</text>
    <text x="330" :y="RY[0] - 30" class="dg-cap" :class="{ 'dg-violet': now(0) }">{{ t.required }}</text>
    <DgTag :x="330" :y="RY[0] - 20" :w="300" :h="40" :lines="t.parts[0].main" :size="16" />

    <!-- the optional parts -->
    <g v-click="1">
      <text x="330" :y="RY[1] - 30" class="dg-cap" :class="{ 'dg-violet': now(1) }">{{ t.optional }}</text>
      <g v-for="k in 3" :key="k">
        <path :d="`M44 ${RY[k]} H78`" class="dg-line g" />
        <SkvFolder :x="82" :y="RY[k] - 17" :w="42" :h="32" :tone="now(1) ? 'violet' : 'navy'" />
        <text x="136" :y="RY[k] + 6" :style="{ fontSize: '17px', fontFamily: MONO }">{{ t.parts[k].name }}</text>
        <DgTag :x="330" :y="RY[k] - 20" :w="300" :h="40" :lines="t.parts[k].main" :size="16" :bar="now(1) ? 'violet' : 'navy'" :bold="false" />
      </g>
    </g>

    <!-- where the folder lives -->
    <g v-click="2">
      <path d="M654 60 V320" style="stroke:#d6d5e2; stroke-width:1.5; stroke-dasharray:5 5" />
      <text x="676" y="74" class="dg-cap" :class="{ 'dg-violet': now(2) }">{{ t.where.cap }}</text>
      <IxGlyph v-for="k in 3" :key="k" kind="head" :x="668 + k * 20" :y="112" :s="0.85" :tone="now(2) ? 'violet' : 'navy'" />
      <text x="676" y="150" style="font-size:16px" :style="{ fill: now(2) ? '#543edc' : '#080635' }">{{ t.where.places[0] }}</text>
      <IxGlyph kind="head" :x="688" :y="212" :s="0.85" :tone="now(2) ? 'violet' : 'navy'" />
      <text x="676" y="250" style="font-size:16px" :style="{ fill: now(2) ? '#543edc' : '#080635' }">{{ t.where.places[1] }}</text>
    </g>
  </svg>
</template>
