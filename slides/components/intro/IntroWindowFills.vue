<!-- Introduction, "After many exchanges, everything is in the window". Draws the slide; the words come from the page's frontmatter `diagram:`.
  The window on the left fills from the floor up; the model reads it on the right.
  Clicks: 0 turn 3, 1 many turns later (the stack grows, a violet bracket), 2 the earlier search results (violet, dim once said), 3 the limit (the next result does not fit, coral).
  diagram: cap: [2] (before click 1, from click 1), base: [3, bottom up], calls: [2, bottom up], result, model, grow { head, note }, old { head, note: [2] }, limit { next, head, note: [2] }. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <rect x="46" y="30" width="194" height="310" rx="12" class="dg-window" />
    <DgArrow d="M250 262 H594" tone="grey" />
    <text x="143" y="362" text-anchor="middle" class="dg-cap" :class="{ 'dg-violet': clicks === 1 }">{{ clicks === 0 ? t.cap[0] : t.cap[1] }}</text>
    <DgSlab :x="60" :y="310" :w="166" :h="24" tone="soft" :label="t.base[0]" />
    <DgSlab :x="60" :y="282" :w="166" :h="24" tone="soft" :label="t.base[1]" />
    <DgSlab :x="60" :y="256" :w="166" :h="22" tone="soft" :label="t.base[2]" />
    <DgSlab :x="60" :y="234" :w="166" :h="18" tone="soft" :size="13" :label="t.calls[0]" />
    <DgSlab :x="60" :y="172" :w="166" :h="18" tone="soft" :size="13" :label="t.calls[1]" />
    <DgSlab :x="60" :y="194" :w="166" :h="36" :tone="clicks === 2 ? 'violet' : 'soft'" :label="t.result" />
    <DgSlab :x="60" :y="102" :w="166" :h="66" :tone="clicks === 2 ? 'violet' : 'soft'" :label="t.result" />
    <IxGlyph kind="agent" :x="632" :y="262" :s="2.6" />
    <text x="632" y="322" text-anchor="middle" class="dg-b">{{ t.model }}</text>
    <g v-click="1">
      <g :class="clicks === 2 ? 'dg-slab-v' : 'dg-slab-s'"><rect v-for="i in 7" :key="i" x="60" :y="92 - 9 * (i - 1)" width="166" height="6" rx="3" /></g>
      <g :style="{ opacity: clicks > 1 ? 0 : 1, transition: 'opacity 0.4s' }">
        <path d="M256 38 h8 V98 h-8" class="dg-line v" />
        <text x="280" y="64" class="dg-b dg-violet" style="font-size:17px">{{ t.grow.head }}</text>
        <text x="280" y="86" class="dg-note">{{ t.grow.note }}</text>
      </g>
    </g>
    <g v-click="2">
      <g :class="{ 'dg-dim': clicks > 2 }">
        <path d="M256 38 h8 V230 h-8" class="dg-line" :class="clicks > 2 ? 'g' : 'v'" />
        <text x="280" y="112" class="dg-b" style="font-size:17px" :style="{ fill: clicks > 2 ? '#8a88a3' : '#543edc' }">{{ t.old.head }}</text>
        <text v-for="(l, i) in t.old.note" :key="i" x="280" :y="134 + i * 20" class="dg-note">{{ l }}</text>
      </g>
    </g>
    <g v-click="3">
      <path d="M58 30 H228" style="stroke:#fc6b51;stroke-width:4;stroke-linecap:round" />
      <DgSlab :x="53" :y="6" :w="180" :h="28" tone="coral" :label="t.limit.next" transform="rotate(-5 143 20)" />
      <path d="M246 26 H448" style="fill:none;stroke:#fc6b51;stroke-width:2;stroke-linecap:round" />
      <text x="460" y="32" class="dg-b" style="font-size:17px;fill:#c2412a">{{ t.limit.head }}</text>
      <text v-for="(l, i) in t.limit.note" :key="i" x="460" :y="54 + i * 22" class="dg-note">{{ l }}</text>
    </g>
  </svg>
</template>
