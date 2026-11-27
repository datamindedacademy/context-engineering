<!-- RAG, "Paste it all in". The same ticket (RagTicket, grey); every policy and every past case pasted into the instructions, as the exercise does (EX 2): the instructions slab grows and holds the documents, drawn the way "The prompt instead" (RagPromptOrIndex) draws a page inside the instructions. The passage that answers is one row among many. The window is not full: the documents fit, they bury the answer. Same window geometry as "The generic reply" and "One search" (y 26, h 262). State 01: the ticket column and the window with the instructions, the tool list and the ticket. Clicks: 1 the instructions slab grows; inside it, under its label, two white blocks of grey rows: the policies and the past cases; a grey bracket beside the slab with the size (two lines: the size bold, what it holds grey); 2 one row of the policies turns violet: the passage that answers, with its note (two lines).
  diagram: ticket: [3 lines], customer, agent, window { cap, base: [instructions, tool list, ticket], policies, cases }, size: [2 lines, the second one grey], passage: [2 lines]. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, clicks, now, past } = useDg()
const full = computed(() => clicks.value >= 1)
const slabs = computed(() => [
  { h: full.value ? 172 : 26, tone: 'navy', hi: 1 },
  { label: t.value.window.base[1], tone: 'navy' },
  { label: t.value.window.base[2], h: 22 },
])
// the two blocks inside the instructions: top offset, height, rows; the passage that answers is row HIT of the policies
const BLOCKS = [{ dy: 28, h: 58, rows: 3 }, { dy: 92, h: 72, rows: 5 }]
const HIT = 2
const on2 = computed(() => now(2) || past(2))
const hitY = (box: any) => box.y + BLOCKS[0].dy + 22 + HIT * 11
</script>

<template>
  <svg class="dg" viewBox="0 0 868 296">
    <RagTicket muted />
    <DgWindow :y="26" :h="262" :cap="t.window.cap" :slabs="slabs">
      <template #slab="{ i, box }">
        <g v-if="i === 0">
          <text :x="box.x + box.w / 2" :y="box.y + 18" text-anchor="middle">{{ t.window.base[0] }}</text>
          <g v-if="full">
            <g v-for="(b, k) in BLOCKS" :key="k">
              <rect :x="box.x + 8" :y="box.y + b.dy" :width="box.w - 16" :height="b.h" rx="4" style="fill:#fff; stroke:#b4b2c6; stroke-width:1" />
              <text :x="box.x + 16" :y="box.y + b.dy + 15" style="font-size:13px">{{ k === 0 ? t.window.policies : t.window.cases }}</text>
              <template v-for="r in b.rows" :key="r">
                <g v-if="k === 0 && r - 1 === HIT && on2" class="dg-slab-v">
                  <rect :x="box.x + 12" :y="box.y + b.dy + 19 + (r - 1) * 11" :width="box.w - 24" height="11" rx="3" />
                </g>
                <rect v-else :x="box.x + 16" :y="box.y + b.dy + 22 + (r - 1) * 11" :width="box.w - 32" height="5" rx="2.5" style="fill:#d9d8e3; stroke:none" />
              </template>
            </g>
          </g>
        </g>
      </template>
      <template #default="{ s }">
        <DgStep :at="1">
          <path :d="`M556 ${s[0].y} h8 V${s[0].y + s[0].h} h-8`" class="dg-line g" />
          <text x="580" :y="s[0].y + 16" class="dg-b" style="font-size:17px">{{ t.size[0] }}</text>
          <text x="580" :y="s[0].y + 38" class="dg-note">{{ t.size[1] }}</text>
        </DgStep>
        <DgStep :at="2">
          <path :d="`M532 ${hitY(s[0])} H572`" class="dg-line" :class="now(2) ? 'v' : 'g'" />
          <text x="580" :y="hitY(s[0]) + 6" class="dg-b" :class="{ 'dg-violet': now(2) }" style="font-size:17px">{{ t.passage[0] }}</text>
          <text x="580" :y="hitY(s[0]) + 28" class="dg-note">{{ t.passage[1] }}</text>
        </DgStep>
      </template>
    </DgWindow>
  </svg>
</template>
