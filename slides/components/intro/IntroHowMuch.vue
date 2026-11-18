<!-- Introduction, "How much an agent reads". Draws the slide; the words come from the page's frontmatter `diagram:`.
  Clicks: 1 about 50 tool calls per task (grey once said), 2 a grid of 100 tokens read for 1 token written, 3 the takeaway.
  diagram: calls, callsNote, read, written, study, takeaway. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
const ink = () => (clicks.value > 1 ? '#8a88a3' : '#080635')
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <DgStep :at="1">
      <text x="20" y="124" class="dg-serif" :style="{ fontSize: '80px', fill: ink() }">{{ t.calls }}</text>
      <text x="24" y="164" class="dg-b" :style="{ fontSize: '17px', fill: ink() }">{{ t.callsNote }}</text>
    </DgStep>

    <DgStep :at="2">
      <g style="fill:#efeef4;stroke:#b4b2c6;stroke-width:1">
        <rect v-for="i in 100" :key="i" :x="360 + ((i - 1) % 10) * 19" :y="30 + Math.floor((i - 1) / 10) * 19" width="14" height="14" rx="2" />
      </g>
      <text x="450" y="242" text-anchor="middle" class="dg-b" style="font-size:17px">{{ t.read }}</text>
      <rect x="620" y="114" width="14" height="14" rx="2" style="fill:#543edc" />
      <text x="627" y="156" text-anchor="middle" class="dg-b dg-violet" style="font-size:17px">{{ t.written }}</text>
      <text x="360" y="272" class="dg-note">{{ t.study }}</text>
    </DgStep>

    <DgStep :at="3">
      <text x="434" y="318" text-anchor="middle" class="dg-serif dg-violet" style="font-size:30px">{{ t.takeaway }}</text>
    </DgStep>
  </svg>
</template>
