<!-- Introduction, "The whole order history". The support agent's first ticket; the orders tool returns the whole order history into the window; the ticket needs one order.
  Clicks: 1 the tool call and the order history drop in (a tall slab of rows), with the bracket and its size, 2 one row turns violet (the order the ticket needs), with its note in violet, 3 the rest stays for every later turn (a note under the needed one, at the foot of the bracket).
  diagram: ticket: [2 lines], customer, agent, window { cap, base: [instructions, tool list, ticket], call, history }, size: [2 lines], needed: [2 lines], rest: [2 lines]. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, now, past } = useDg()
const slabs = computed(() => [
  { label: t.value.window.base[0], tone: 'navy' },
  { label: t.value.window.base[1], tone: 'navy' },
  { label: t.value.window.base[2], h: 22 },
  { label: t.value.window.call, h: 22, size: 14, mono: true, at: 1 },
  { h: 176, at: 1 },
])
const ROWS = 11, HIT = 7
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <text v-for="(l, i) in t.ticket" :key="i" x="160" :y="96 + i * 26" text-anchor="middle" class="dg-serif" style="font-size:21px">{{ l }}</text>
    <text x="160" y="160" text-anchor="middle" class="dg-note">{{ t.customer }}</text>
    <IxGlyph kind="agent" :x="160" :y="226" :s="2.6" />
    <text x="160" y="286" text-anchor="middle" class="dg-b">{{ t.agent }}</text>
    <path d="M200 226 H316" class="dg-line g dash" />

    <DgWindow :slabs="slabs">
      <template #slab="{ i, box }">
        <g v-if="i === 4">
          <text :x="box.x + box.w / 2" :y="box.y + 24" text-anchor="middle" :class="{ 'dg-b': now(1) }">{{ t.window.history }}</text>
          <template v-for="r in ROWS" :key="r">
            <g v-if="r === HIT && (now(2) || past(2))" class="dg-slab-v">
              <rect :x="box.x + 10" :y="box.y + 27 + r * 12" :width="box.w - 20" height="14" rx="3" />
            </g>
            <rect v-else :x="box.x + 14" :y="box.y + 31 + r * 12" :width="box.w - 28" height="6" rx="3" style="fill:#d9d8e3; stroke:none" />
          </template>
        </g>
      </template>
      <template #default="{ s }">
        <DgStep :at="1">
          <path :d="`M556 ${s[4].y} h8 V${s[4].y + s[4].h} h-8`" class="dg-line g" />
          <text x="580" :y="s[4].y + 46" class="dg-b" style="font-size:17px">{{ t.size[0] }}</text>
          <text x="580" :y="s[4].y + 68" class="dg-note">{{ t.size[1] }}</text>
        </DgStep>
        <DgStep :at="2">
          <text x="580" :y="s[4].y + 32 + HIT * 12" class="dg-b dg-violet" style="font-size:17px">{{ t.needed[0] }}</text>
          <text x="580" :y="s[4].y + 54 + HIT * 12" class="dg-note">{{ t.needed[1] }}</text>
        </DgStep>
        <DgStep :at="3">
          <text x="580" :y="s[4].y + s[4].h" class="dg-b" style="font-size:17px">{{ t.rest[0] }}</text>
          <text x="580" :y="s[4].y + s[4].h + 22" class="dg-note">{{ t.rest[1] }}</text>
        </DgStep>
      </template>
    </DgWindow>
  </svg>
</template>
