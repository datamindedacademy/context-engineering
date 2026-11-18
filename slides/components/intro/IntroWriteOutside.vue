<!-- Introduction, move 2 ("Write it outside the window"). Draws the slide; the words come from the page's frontmatter `diagram:`.
  The goal, the window and its base slabs come from IntroMoveFrame.
  Clicks: 1 the plan and decisions go to the notes file (the turn slabs move down), 2 the part for this step comes back,
  3 the notes go into the next conversation, and the result.
  diagram: goal { cap, lines: [2] }, window, base: [3, bottom up], turn: [2, bottom up], plan, notes { label, lines: [2] }, step,
  next { cap, base, notes }, result { cap, line }. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, clicks, now } = useDg()
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <IntroMoveFrame />
    <g :style="{ transform: clicks >= 1 ? 'translateY(24px)' : 'none', transition: 'transform 0.5s 0.3s' }">
      <DgSlab :x="356" :y="134" :w="156" :h="22" :label="t.turn[0]" tone="soft" />
      <DgSlab :x="356" :y="100" :w="156" :h="30" :label="t.turn[1]" tone="soft" />
    </g>
    <g class="dg-slab-v" :style="{ transform: clicks >= 1 ? 'translate(166px, 30px)' : 'none', opacity: clicks >= 1 ? 0 : 1, transition: 'transform 0.6s, opacity 0.6s' }"><rect x="356" y="160" width="156" height="20" rx="4" /><text x="434" y="174.5" text-anchor="middle" style="font-size:13px">{{ t.plan }}</text></g>
    <DgStep :at="1">
      <DgArrow d="M530 170 C 552 170, 556 198, 574 198" :tone="now(1) ? 'violet' : 'grey'" />
      <IxGlyph kind="doc" :tone="now(1) ? 'violet' : 'grey'" :x="600" :y="200" :s="1.8" />
      <text x="600" y="250" text-anchor="middle" class="dg-b" :style="{ fill: now(1) ? '#543edc' : '#8a88a3', fontSize: '17px' }">{{ t.notes.label }}</text>
      <text v-for="(l, i) in t.notes.lines" :key="i" x="600" :y="270 + i * 18" text-anchor="middle" class="dg-note">{{ l }}</text>
    </DgStep>
    <DgStep :at="2">
      <DgArrow d="M594 174 C 580 120, 566 111, 536 111" :tone="now(2) ? 'violet' : 'grey'" />
      <g :class="now(2) ? 'dg-slab-v' : 'dg-slab-s'"><rect x="356" y="102" width="156" height="18" rx="4" /><text x="434" y="115.5" text-anchor="middle" style="font-size:13px">{{ t.step }}</text></g>
    </DgStep>
    <DgStep :at="3">
      <DgArrow d="M622 204 C 660 204, 676 233, 704 233" tone="violet" />
      <text x="767" y="152" text-anchor="middle" class="dg-cap dg-violet">{{ t.next.cap }}</text>
      <rect x="712" y="166" width="110" height="116" rx="10" class="dg-window" style="stroke:#543edc" />
      <g class="dg-slab-s"><rect x="722" y="250" width="90" height="22" rx="4" /><text x="767" y="265.5" text-anchor="middle" style="font-size:13px">{{ t.next.base }}</text></g>
      <g class="dg-slab-v"><rect x="722" y="222" width="90" height="22" rx="4" /><text x="767" y="237.5" text-anchor="middle" style="font-size:13px">{{ t.next.notes }}</text></g>
      <text x="434" y="308" text-anchor="middle" class="dg-cap dg-violet">{{ t.result.cap }}</text>
      <text x="434" y="332" text-anchor="middle" class="dg-b dg-violet" style="font-size:17px">{{ t.result.line }}</text>
    </DgStep>
  </svg>
</template>
