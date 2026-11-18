<!-- Introduction, move 4 ("Isolate it in a separate window"). Draws the slide; the words come from the page's frontmatter `diagram:`.
  The goal, the window and its base slabs come from IntroMoveFrame.
  Clicks: 0 the empty frame where all that reading would go, 1 the second agent with its brief, 2 its window fills with reviews,
  3 only a short result comes back, 4 the second agent knows only its brief, 5 the token cost.
  diagram: goal { cap, lines: [2] }, window, base: [5, bottom up], reading, brief, agent, full, knows, short, result { cap, line }, cost { value, note }. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, clicks, now } = useDg()
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <IntroMoveFrame />
    <g v-if="clicks === 0">
      <rect x="356" y="60" width="156" height="54" rx="5" class="dg-frame" />
      <text x="434" y="92" text-anchor="middle" class="dg-note">{{ t.reading }}</text>
    </g>
    <DgStep :at="1">
      <DgArrow d="M532 250 H640" :tone="now(1) ? 'violet' : 'grey'" dash />
      <rect x="650" y="180" width="130" height="102" rx="12" class="dg-window" :style="{ stroke: clicks <= 2 ? '#543edc' : '#b4b2c6' }" />
      <g :class="now(1) || now(4) ? 'dg-slab-v' : 'dg-slab-s'"><rect x="662" y="252" width="106" height="20" rx="4" /><text x="715" y="266.5" text-anchor="middle" style="font-size:13px">{{ t.brief }}</text></g>
      <IxGlyph kind="agent" :tone="now(1) ? 'violet' : 'grey'" :x="806" :y="232" :s="1.1" />
      <text x="715" y="308" text-anchor="middle" :class="now(1) ? 'dg-cap dg-violet' : 'dg-cap'">{{ t.agent }}</text>
    </DgStep>
    <DgStep :at="2">
      <g :class="now(2) ? 'dg-slab-v' : 'dg-slab-s'"><rect v-for="y in [238, 224, 210, 196, 182]" :key="y" x="662" :y="y" width="106" height="11" rx="3" /></g>
      <text x="715" y="330" text-anchor="middle" class="dg-note" :style="{ fill: now(2) || now(4) ? '#543edc' : '#8a88a3' }">{{ clicks >= 4 ? t.knows : t.full }}</text>
    </DgStep>
    <DgStep :at="3">
      <DgArrow d="M700 178 C 700 120, 620 108, 536 108" :tone="now(3) ? 'violet' : 'grey'" />
      <g :class="now(3) ? 'dg-slab-v' : 'dg-slab-s'"><rect x="356" y="100" width="156" height="16" rx="4" /><text x="434" y="112.5" text-anchor="middle" style="font-size:13px">{{ t.short }}</text></g>
      <text x="434" y="308" text-anchor="middle" class="dg-cap" :class="{ 'dg-violet': now(3) }">{{ t.result.cap }}</text>
      <text x="434" y="332" text-anchor="middle" class="dg-b" :style="{ fill: now(3) ? '#543edc' : '#080635', fontSize: '17px' }">{{ t.result.line }}</text>
    </DgStep>
    <DgStep :at="5">
      <text x="24" y="232" class="dg-serif dg-violet" style="font-size:60px">{{ t.cost.value }}</text>
      <text x="24" y="262" class="dg-b">{{ t.cost.note }}</text>
    </DgStep>
  </svg>
</template>
