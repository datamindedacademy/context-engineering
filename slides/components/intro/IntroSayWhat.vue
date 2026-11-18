<!-- Introduction, whatever you use ("Say what it does and when to use it"). Draws the slide; the words come from the page's frontmatter `diagram:`.
  Clicks: 1 two tools with the same vague description and a question mark, 2 the rule (shown on clicks 2 and 3), 3 each tool says what it does and when,
  4 the same holds for a document, a procedure and a brief (the tools turn grey on clicks 2 and 4).
  diagram: model, does, when, tools: [2 x { name, does: [vague, clear], when }], ask, rule, same, others: [3]. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, clicks, now } = useDg()
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <IxGlyph kind="agent" :x="434" :y="44" :s="1.6" />
    <text x="462" y="50" class="dg-note">{{ t.model }}</text>
    <DgStep :at="1">
      <path d="M414 62 L250 104 M454 62 L618 104" class="dg-line g" />
      <g :class="{ 'ix-done': clicks === 2 || clicks >= 4 }">
        <g v-for="(tool, i) in t.tools" :key="tool.name">
          <rect :x="60 + i * 398" y="106" width="350" height="120" rx="8" class="ix-tag" /><rect :x="60 + i * 398" y="106" width="4" height="120" class="ix-bar" />
          <text :x="84 + i * 398" y="140" class="dg-b" style="font-size:19px">{{ tool.name }}</text>
          <text :x="84 + i * 398" y="176" class="dg-cap">{{ t.does }}</text>
          <text :x="190 + i * 398" y="176" :class="{ 'dg-b dg-violet': now(3) }">{{ tool.does[clicks >= 3 ? 1 : 0] }}</text>
          <text :x="84 + i * 398" y="208" class="dg-cap">{{ t.when }}</text>
          <text v-if="clicks >= 3" :x="190 + i * 398" y="208" :class="{ 'dg-b dg-violet': now(3) }">{{ tool.when }}</text>
          <rect v-else :x="190 + i * 398" y="199" width="120" height="10" rx="5" style="fill:#dcdbe8" />
        </g>
      </g>
      <text v-if="clicks < 3" x="434" y="180" text-anchor="middle" class="dg-serif" :style="{ fontSize: '40px', fill: now(1) ? '#543edc' : '#8a88a3' }">{{ t.ask }}</text>
    </DgStep>
    <g v-click="[2, 4]">
      <text x="434" y="272" text-anchor="middle" class="dg-serif" :style="{ fontSize: '28px', fill: now(2) ? '#543edc' : '#8a88a3' }">{{ t.rule }}</text>
    </g>
    <DgStep :at="4">
      <text x="40" y="296" class="dg-cap dg-violet">{{ t.same }}</text>
      <g class="ix-done">
        <g v-for="(o, i) in t.others" :key="o">
          <rect :x="190 + i * 220" y="254" width="200" height="74" rx="6" class="ix-tag" /><rect :x="190 + i * 220" y="254" width="4" height="74" class="ix-bar" />
          <text :x="206 + i * 220" y="278" class="dg-b">{{ o }}</text>
          <text :x="206 + i * 220" y="300" class="dg-cap">{{ t.does }}</text>
          <rect :x="306 + i * 220" y="292" width="70" height="8" rx="4" style="fill:#e4e3ec" />
          <text :x="206 + i * 220" y="320" class="dg-cap">{{ t.when }}</text>
          <rect :x="306 + i * 220" y="312" width="70" height="8" rx="4" style="fill:#e4e3ec" />
        </g>
      </g>
    </DgStep>
  </svg>
</template>
