<!-- Skills, "What to remember about skills". Mario's form (Subagents and MCP, "What to remember about ..."): four columns in frames, one takeaway each with a small drawing from the chapter: the folder ("A skill is a folder"), the window with the short list and one procedure loaded ("One procedure per ticket"), the front matter of SKILL.md ("The front matter", Part 2), the four questions with a skill at the end ("Four questions").
  State 01: the first column. Clicks: 1 to 3 one more column each. The current column's frame and words are violet.
  diagram: cols: [[3 lines]] (four takeaways), folder: [the folder name, then its three parts]. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t } = useDg()
const X0 = (i: number) => 4 + i * 218
// centre of diamond k (1 to 4) in the fourth column
const FX = (k: number) => 760 + (k - 2.5) * 44
const MONO = { fontFamily: 'ui-monospace, Menlo, monospace' }
</script>

<template>
  <svg class="dg" viewBox="0 0 868 300" style="margin-top: 3.3rem">
    <DgStep v-for="(lab, i) in t.cols" :key="i" v-slot="{ now: n }" :at="i" :appear="i > 0">
      <rect :x="X0(i)" y="6" width="204" height="288" rx="14" class="dg-frame" :style="{ stroke: n ? '#543edc' : '#b4b2c6', strokeDasharray: 'none', transition: 'stroke 0.4s' }" />
      <text v-for="(l, j) in lab" :key="j" :x="X0(i) + 102" :y="234 - (lab.length - 2) * 12 + j * 24" text-anchor="middle" class="dg-b" :class="{ 'dg-violet': n }" style="font-size:16px">{{ l }}</text>

      <!-- 1: the skill on disk -->
      <g v-if="i === 0">
        <rect x="32" y="38" width="150" height="140" rx="8" class="ix-card" />
        <text x="48" y="66" class="dg-b" :style="{ ...MONO, fontSize: '14px' }">{{ t.folder[0] }}</text>
        <path d="M58 74 V158 M58 98 H68 M58 128 H68 M58 158 H68" class="dg-line g" style="stroke-width:1.5" />
        <text v-for="(f, j) in t.folder.slice(1)" :key="j" x="74" :y="103 + j * 30" :class="{ 'dg-b': j === 0, 'dg-violet': j === 0 }" :style="{ ...MONO, fontSize: '14px' }">{{ f }}</text>
      </g>

      <!-- 2: the window, the short list, one procedure loaded -->
      <g v-else-if="i === 1">
        <rect x="270" y="34" width="84" height="150" rx="8" class="dg-window" />
        <g class="dg-slab">
          <rect x="278" y="164" width="68" height="12" rx="2" />
          <rect v-for="k in 5" :key="k" x="278" :y="160 - k * 8" width="68" height="5" rx="1.5" />
          <rect x="278" y="106" width="68" height="10" rx="2" />
        </g>
        <g class="dg-slab-s"><rect x="278" y="92" width="68" height="10" rx="2" /></g>
        <g class="dg-slab-v"><rect x="278" y="58" width="68" height="30" rx="3" /></g>
        <IxGlyph kind="doc" :x="396" :y="56" :s="1" tone="violet" />
        <DgArrow d="M384 64 C 370 70, 366 73, 352 73" tone="violet" />
      </g>

      <!-- 3: the front matter says what and when; the body stays short -->
      <g v-else-if="i === 2">
        <rect x="468" y="38" width="150" height="140" rx="8" class="ix-card" />
        <text x="484" y="62" class="dg-note" :style="{ ...MONO, fontSize: '13px' }">---</text>
        <text x="484" y="84" class="dg-b dg-violet" :style="{ ...MONO, fontSize: '13px' }">name:</text>
        <text x="484" y="106" class="dg-b dg-violet" :style="{ ...MONO, fontSize: '13px' }">description:</text>
        <text x="484" y="128" class="dg-note" :style="{ ...MONO, fontSize: '13px' }">---</text>
        <rect x="484" y="142" width="104" height="6" rx="3" style="fill:#d9d6e8" />
        <rect x="484" y="156" width="72" height="6" rx="3" style="fill:#d9d6e8" />
      </g>

      <!-- 4: the four questions; the last yes ends in a skill (centred in the frame, cx 760) -->
      <g v-else>
        <g v-for="k in 4" :key="k">
          <polygon :points="`${FX(k)},72 ${FX(k) + 16},89 ${FX(k)},106 ${FX(k) - 16},89`" style="fill:#fff; stroke:#080635; stroke-width:1.5" />
          <DgArrow v-if="k < 4" :d="`M${FX(k) + 17} 89 H${FX(k) + 27}`" tone="grey" :width="1.5" />
          <DgArrow :d="`M${FX(k)} 106 V124`" :tone="k === 4 ? 'violet' : 'grey'" :width="1.5" />
          <DgSlab :x="FX(k) - 13" :y="126" :w="26" :h="17" :rx="3" :tone="k === 4 ? 'violet' : 'navy'" />
        </g>
      </g>
    </DgStep>
  </svg>
</template>
