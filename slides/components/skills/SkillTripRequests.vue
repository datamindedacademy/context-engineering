<!-- Skills, the problem ("The steps, in every trip request"). Draws the slide; the words come from the page's frontmatter `diagram:`.
  Clicks: 1 the procedure under the first trip request, 2 the first itinerary, as asked (cards scaled 0.8), 3 the next trip request with the procedure typed again, 4 a different itinerary.
  Each part turns grey once the next click is said.
  diagram: pill, traveller, cap (the card cap), first { request: [2], steps: [3], label, rows: [6], total, value }, next { request, steps: [3], label, rows: [3], total, value }, different. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
// the cost bars of each card row: end x of the line from x 114 (no amounts)
const BARS1 = [174, 204, 146, 138, 154, 134], BARS2 = [204, 174, 246]
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <g class="ix-pill"><rect x="784" y="0" width="84" height="24" rx="12" /><text x="826" y="16" text-anchor="middle">{{ t.pill }}</text></g>
    <IxGlyph kind="head" :x="22" :y="60" :s="1.5" />
    <text x="22" y="96" text-anchor="middle" class="dg-note">{{ t.traveller }}</text>
    <g class="ix-done">
      <rect x="52" y="34" width="348" height="62" rx="8" class="ix-tag" /><rect x="52" y="34" width="4" height="62" class="ix-bar" />
      <text v-for="(l, i) in t.first.request" :key="i" x="70" :y="60 + i * 24" class="dg-serif" style="font-size:17px">{{ l }}</text>
    </g>
    <DgStep :at="1">
      <g :class="{ 'ix-done': clicks > 1 }">
        <rect x="52" y="96" width="348" height="74" :style="{ fill: clicks > 1 ? '#f3f3f7' : '#ece9fc', transition: 'fill 0.4s' }" />
        <text v-for="(l, i) in t.first.steps" :key="i" x="70" :y="118 + i * 20" class="dg-violet" style="font-size:14px">{{ l }}</text>
      </g>
    </DgStep>
    <DgStep :at="2">
      <text x="412" y="48" class="dg-note">{{ t.first.label }}</text>
      <g transform="translate(412 60) scale(0.8)">
        <rect x="0" y="0" width="280" height="300" rx="10" class="ix-card" />
        <g :class="{ 'ix-done': clicks > 2 }">
          <text x="22" y="30" :class="clicks === 2 ? 'dg-cap dg-violet' : 'dg-cap'">{{ t.cap }}</text>
          <text v-for="(l, i) in t.first.rows" :key="i" x="22" :y="66 + i * 32">{{ l }}</text>
          <text x="22" y="280">{{ t.first.total }}</text>
          <text x="114" y="280" class="dg-b">{{ t.first.value }}</text>
        </g>
        <path d="M22 250 H258" class="dg-line g" />
        <g class="dg-line" :class="{ g: clicks > 2 }"><path v-for="(x, i) in BARS1" :key="i" :d="`M114 ${62 + i * 32} H${x}`" /></g>
      </g>
    </DgStep>
    <DgStep :at="3">
      <g class="ix-done">
        <DgTag :x="52" :y="200" :w="348" :h="34" :rx="8" :lines="t.next.request" :size="17" :px="18" serif />
      </g>
      <g :class="{ 'ix-done': clicks > 3 }">
        <rect x="52" y="234" width="348" height="74" :style="{ fill: clicks > 3 ? '#f3f3f7' : '#ece9fc', transition: 'fill 0.4s' }" />
        <text v-for="(l, i) in t.next.steps" :key="i" x="70" :y="256 + i * 20" class="dg-violet" style="font-size:14px">{{ l }}</text>
      </g>
    </DgStep>
    <DgStep :at="4">
      <text x="644" y="48" class="dg-note">{{ t.next.label }}</text>
      <g transform="translate(644 60) scale(0.8)">
        <rect x="0" y="0" width="280" height="300" rx="10" class="ix-card" />
        <text x="22" y="30" class="dg-cap dg-violet">{{ t.cap }}</text>
        <text v-for="(l, i) in t.next.rows" :key="i" x="22" :y="66 + i * 32">{{ l }}</text>
        <text x="22" y="280">{{ t.next.total }}</text>
        <path d="M22 250 H258" class="dg-line g" />
        <g class="dg-line"><path v-for="(x, i) in BARS2" :key="i" :d="`M114 ${62 + i * 32} H${x}`" /></g>
        <path d="M114 276 H160" class="dg-line v dash" />
        <text x="172" y="280" class="dg-b dg-violet">{{ t.next.value }}</text>
      </g>
      <text x="644" y="330" class="dg-b dg-violet" style="font-size:16px">{{ t.different }}</text>
    </DgStep>
  </svg>
</template>
