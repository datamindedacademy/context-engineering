<!-- Introduction, whatever you use ("Measure your own setup"). Draws the slide; the words come from the page's frontmatter `diagram:`.
  Clicks: 0 the quote (hidden from click 1), 1 their tasks: no docs against a docs index, 2 your tasks: before and after, still unknown,
  3 the test set and its four measures, 4 the rule (clicks 1 to 3 turn grey).
  diagram: quote, axis, theirs { bars: [2 x { value, label }], label }, yours { ask, bars: [2], label }, tasks, before, after, measures: [4], rule: [2]. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, clicks, now } = useDg()
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <g v-click.hide="1">
      <text x="434" y="180" text-anchor="middle" class="dg-serif" style="font-size:30px">{{ t.quote }}</text>
    </g>
    <g :class="{ 'ix-done': clicks >= 4 }">
      <g v-click="1">
        <text x="40" y="40" class="dg-note">{{ t.axis }}</text>
        <path d="M40 260 H410" class="dg-line g" />
        <rect x="60" y="170" width="60" height="90" rx="4" style="fill:#b4b2c6" />
        <rect x="140" y="90" width="60" height="170" rx="4" :style="{ fill: now(1) ? '#543edc' : '#b4b2c6', transition: 'fill 0.4s' }" />
        <text x="90" y="158" text-anchor="middle" class="dg-serif" style="font-size:26px;fill:#8a88a3">{{ t.theirs.bars[0].value }}</text>
        <text x="170" y="78" text-anchor="middle" class="dg-serif" :style="{ fontSize: '26px', fill: now(1) ? '#543edc' : '#8a88a3' }">{{ t.theirs.bars[1].value }}</text>
        <text x="90" y="282" text-anchor="middle" class="dg-note">{{ t.theirs.bars[0].label }}</text>
        <text x="170" y="282" text-anchor="middle" class="dg-note">{{ t.theirs.bars[1].label }}</text>
        <text x="130" y="304" text-anchor="middle" class="dg-b">{{ t.theirs.label }}</text>
      </g>
      <g v-click="2">
        <g v-for="x in [250, 330]" :key="x">
          <rect :x="x" y="90" width="60" height="170" rx="4" :style="{ fill: 'none', stroke: now(2) ? '#543edc' : '#b4b2c6', strokeWidth: 1.5, strokeDasharray: '6 5' }" />
          <text :x="x + 30" y="186" text-anchor="middle" class="dg-serif" :style="{ fontSize: '30px', fill: now(2) ? '#543edc' : '#8a88a3' }">{{ t.yours.ask }}</text>
        </g>
        <text x="280" y="282" text-anchor="middle" class="dg-note">{{ t.yours.bars[0] }}</text>
        <text x="360" y="282" text-anchor="middle" class="dg-note">{{ t.yours.bars[1] }}</text>
        <text x="320" y="304" text-anchor="middle" :class="now(2) ? 'dg-b dg-violet' : 'dg-b'">{{ t.yours.label }}</text>
      </g>
      <g v-click="3">
        <text x="480" y="80" :class="now(3) ? 'dg-b dg-violet' : 'dg-note'">{{ t.tasks }}</text>
        <text x="700" y="114" text-anchor="middle" class="dg-cap">{{ t.before }}</text>
        <text x="790" y="114" text-anchor="middle" class="dg-cap">{{ t.after }}</text>
        <g v-for="(m, i) in t.measures" :key="m">
          <text x="480" :y="144 + i * 36" class="dg-b">{{ m }}</text>
          <rect x="664" :y="126 + i * 36" width="72" height="26" rx="5" style="fill:#f3f3f7;stroke:#dcdbe8;stroke-width:1" />
          <rect x="754" :y="126 + i * 36" width="72" height="26" rx="5" style="fill:#f3f3f7;stroke:#dcdbe8;stroke-width:1" />
        </g>
      </g>
    </g>
    <DgStep :at="4">
      <text v-for="(l, i) in t.rule" :key="i" x="480" :y="298 + i * 30" class="dg-serif dg-violet" style="font-size:26px">{{ l }}</text>
    </DgStep>
  </svg>
</template>
