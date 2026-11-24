<!-- Introduction, "Back to the ticket". A callback of the wrong reply (IntroReplyLast, same parts, all grey): the full window with the call, the order history and its outlined look-alike rows, and the reply marked at the top; beside it the repaired window, small, where the reply uses the right order.
  State 01: the full window of the wrong reply, grey, with its note. Clicks: 1 the repaired window, as the four moves slide left it (the ticket, the case notes that hold the order, and the side task's result) and a bracket over its free space, 2 the reply drops in, violet, with the order it uses.
  diagram: window { cap, base: [instructions, tool list, ticket] }, call, history, wrong: [2 note lines], notes: [label, sub], side (the side task's result), free, reply, right: [2 lines]. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
const full = computed(() => [
  { label: t.value.window.base[0], tone: 'soft', muted: true },
  { label: t.value.window.base[1], tone: 'soft', muted: true },
  { label: t.value.window.base[2], h: 22, muted: true },
  { label: t.value.call, h: 22, size: 14, mono: true, muted: true },
  { h: 156 },
])
const small = computed(() => [
  { label: t.value.window.base[0], tone: 'navy' },
  { label: t.value.window.base[1], tone: 'navy' },
  { label: t.value.window.base[2], h: 22 },
  { label: t.value.notes[0], sub: t.value.notes[1], h: 40 },
  { label: t.value.side, h: 26, size: 14 },
  { label: t.value.reply, h: 30, at: 2 },
])
// rows of the order history, as in IntroReplyLast: plain rows, and four outlined rows (the needed order and three look-alikes)
const ROWS = 9, OUTLINED = [2, 4, 6, 9]
const rowY = (y: number, r: number) => y + 27 + r * 12
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <DgWindow :x="60" :y="40" :w="210" :h="290" :cap="t.window.cap" muted :slabs="full">
      <template #slab="{ i, box }">
        <g v-if="i === 4">
          <text :x="box.x + box.w / 2" :y="box.y + 22" text-anchor="middle" style="fill:#8a88a3">{{ t.history }}</text>
          <template v-for="r in ROWS" :key="r">
            <DgSlab v-if="OUTLINED.includes(r)" :x="box.x + 10" :y="rowY(box.y, r)" :w="box.w - 20" :h="14" :rx="3" tone="paper" />
            <rect v-else :x="box.x + 14" :y="box.y + 31 + r * 12" :width="box.w - 28" height="6" rx="3" style="fill:#d9d8e3; stroke:none" />
          </template>
        </g>
      </template>
    </DgWindow>
    <path d="M72 40 H258" style="stroke:#b4b2c6; stroke-width:4; stroke-linecap:round; fill:none" />
    <path d="M264 40 H280" class="dg-line g" style="stroke-width:1.5" />
    <text x="286" y="45" class="dg-note">{{ t.reply }}</text>
    <text x="165" y="356" text-anchor="middle" class="dg-note">{{ t.wrong[0] }}</text>
    <text x="165" y="376" text-anchor="middle" class="dg-note">{{ t.wrong[1] }}</text>

    <DgStep :at="1">
      <DgWindow :x="380" :y="40" :w="210" :h="290" :cap="t.window.cap" :slabs="small">
        <template #default="{ s }">
          <path :d="`M606 52 h8 V${s[5].y - 6} h-8`" class="dg-line" :class="now(1) ? 'v' : 'g'" />
          <text x="628" :y="Math.round((52 + s[5].y - 6) / 2) + 6" :class="now(1) ? 'dg-b dg-violet' : 'dg-note'" style="font-size:17px">{{ t.free }}</text>
          <DgStep :at="2">
            <text x="628" :y="s[5].y + 12" class="dg-b dg-violet" style="font-size:17px">{{ t.right[0] }}</text>
            <text x="628" :y="s[5].y + 34" class="dg-note">{{ t.right[1] }}</text>
          </DgStep>
        </template>
      </DgWindow>
    </DgStep>
  </svg>
</template>
