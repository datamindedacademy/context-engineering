<!-- Introduction, whatever you use ("Give back only what the step needs"). Draws the slide; the words come from the page's frontmatter `diagram:`.
  The window and its base slabs come from IntroMoveFrame (no goal). The tool's result slab shrinks at each click.
  Clicks: 0 about 200 options, no filter, 1 filter and limit (matching rows), 2 concise format (short form, about a third of the tokens),
  3 code adds up, sorts and checks outside the window (only the answer comes in).
  diagram: window, base: [3, bottom up], result: [4, one per click state], tool { name, filter, limit, format }
  (each { cap, before, after }), filtered, share { value, note }, code { label, note }, outside. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, clicks, now } = useDg()
const RY = [60, 132, 150, 156], RH = [120, 48, 30, 24], TY = [125, 161, 170, 173], AY = [120, 156, 165]
// the tool settings: the click where each takes its new value
const settings = computed(() => [{ y: 252, at: 1, ...t.value.tool.filter }, { y: 280, at: 1, ...t.value.tool.limit }, { y: 308, at: 2, ...t.value.tool.format }])
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <IntroMoveFrame />
    <g :class="clicks >= 1 ? 'dg-slab-v' : 'dg-slab-s'">
      <rect x="356" :y="RY[clicks]" width="156" :height="RH[clicks]" rx="5" style="transition: y 0.5s, height 0.5s" />
      <g v-if="clicks === 0"><g v-for="y in [68, 77, 86, 95, 140, 149, 158, 167]" :key="y"><rect x="370" :y="y" width="86" height="4" rx="2" style="fill:#dcdbe8" /><rect x="466" :y="y" width="32" height="4" rx="2" style="fill:#dcdbe8" /></g></g>
      <text x="434" :y="TY[clicks]" text-anchor="middle">{{ t.result[clicks] }}</text>
    </g>
    <rect x="572" y="190" width="280" height="136" rx="8" class="ix-tag" /><rect x="572" y="190" width="4" height="136" class="ix-bar" style="fill:#b4b2c6" />
    <text x="594" y="220" class="dg-b" style="font-size:17px">{{ t.tool.name }}</text>
    <template v-for="s in settings" :key="s.y">
      <text x="594" :y="s.y" class="dg-cap">{{ s.cap }}</text>
      <text x="676" :y="s.y" :class="now(s.at) ? 'dg-b dg-violet' : clicks > s.at ? '' : 'dg-note'">{{ clicks >= s.at ? s.after : s.before }}</text>
    </template>
    <DgArrow v-if="clicks < 3" :d="`M564 250 C 540 250, 548 ${AY[clicks]}, 530 ${AY[clicks]}`" :tone="clicks ? 'violet' : 'grey'" />
    <DgStep :at="1">
      <text x="320" y="104" text-anchor="end" class="dg-b" :style="{ fill: clicks > 1 ? '#8a88a3' : '#543edc' }">{{ t.filtered }}</text>
    </DgStep>
    <DgStep :at="2">
      <text x="214" y="202" text-anchor="end" class="dg-serif" :style="{ fontSize: '34px', fill: now(2) ? '#543edc' : '#8a88a3' }">{{ t.share.value }}</text>
      <text x="320" y="198" text-anchor="end" class="dg-b" :style="{ fill: now(2) ? '#543edc' : '#8a88a3' }">{{ t.share.note }}</text>
    </DgStep>
    <DgStep :at="3">
      <rect x="572" y="60" width="280" height="70" rx="8" class="ix-tag" /><rect x="572" y="60" width="4" height="70" class="ix-bar" style="fill:#080635" />
      <g transform="translate(602 95)" class="dg-line"><path d="M-6 -6 L0 0 L-6 6 M4 6 H12" /></g>
      <text x="628" y="90" class="dg-b" style="font-size:17px">{{ t.code.label }}</text>
      <text x="628" y="112" class="dg-note">{{ t.code.note }}</text>
      <DgArrow d="M712 186 V140" />
      <DgArrow d="M564 95 C 540 95, 548 168, 530 168" tone="violet" />
      <text x="320" y="262" text-anchor="end" class="dg-b dg-violet">{{ t.outside }}</text>
    </DgStep>
  </svg>
</template>
