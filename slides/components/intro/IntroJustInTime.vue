<!-- Introduction, move 1 ("Your own data, just in time"). Draws the slide; the words come from the page's frontmatter `diagram:`.
  The goal top left, the context window (IntroWindowBase) and the pile of documents (IntroDocPile).
  Clicks: 0 the goal (its cap violet), 1 loading all documents is too much (crossed out), 2 a step asks with a search,
  3 only the matching pieces come in (two docs and the arrow violet) and the result, 4 the condition: where to look, and when.
  Each step turns grey once the next one is said.
  diagram: goal { cap, line }, window { cap, base: [3] }, docs, tooMuch, search, need, match, piece, result { cap, line }, where: [2]. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <text x="0" y="16" class="dg-cap" :class="{ 'dg-violet': clicks === 0 }">{{ t.goal.cap }}</text>
    <text x="0" y="40" class="dg-b" style="font-size:17px">{{ t.goal.line }}</text>
    <IntroWindowBase :qy="184" :qh="24" />
    <IntroDocPile :lit="clicks === 3 ? [1, 2] : []" />
    <text x="140" y="304" text-anchor="middle" class="dg-b" style="font-size:17px;fill:#8a88a3">{{ t.docs }}</text>
    <g v-click="1">
      <DgArrow d="M200 214 H332" tone="grey" dash />
      <path d="M254 200 L282 228 M282 200 L254 228" class="dg-line g" style="stroke-width:3" />
      <text x="268" y="252" text-anchor="middle" class="dg-note">{{ t.tooMuch }}</text>
    </g>
    <g v-click="2">
      <DgArrow d="M338 168 H204" :tone="clicks === 2 ? 'violet' : 'grey'" dash />
      <DgSlab :x="356" :y="158" :w="156" :h="22" :tone="clicks === 2 ? 'violet' : 'soft'" :label="t.search" />
      <text x="548" y="174" class="dg-b" :style="{ fill: clicks === 2 ? '#543edc' : '#8a88a3', fontSize: '17px' }">{{ t.need }}</text>
    </g>
    <g v-click="3">
      <DgArrow d="M182 156 C 214 88, 290 102, 334 102" :tone="clicks === 3 ? 'violet' : 'grey'" />
      <text x="250" y="76" text-anchor="middle" class="dg-b" :style="{ fill: clicks === 3 ? '#543edc' : '#8a88a3' }">{{ t.match }}</text>
      <g :class="clicks === 3 ? 'dg-slab-v' : 'dg-slab-s'"><template v-for="y in [132, 108]" :key="y"><rect x="356" :y="y" width="156" height="20" rx="4" /><text x="434" :y="y + 14.5" text-anchor="middle" style="font-size:13px">{{ t.piece }}</text></template></g>
      <text x="434" y="308" text-anchor="middle" class="dg-cap" :class="{ 'dg-violet': clicks === 3 }">{{ t.result.cap }}</text>
      <text x="434" y="332" text-anchor="middle" class="dg-b" :style="{ fill: clicks === 3 ? '#543edc' : '#080635', fontSize: '17px' }">{{ t.result.line }}</text>
    </g>
    <g v-click="4">
      <text v-for="(l, i) in t.where" :key="i" x="548" :y="226 + i * 24" class="dg-b dg-violet" style="font-size:17px">{{ l }}</text>
    </g>
  </svg>
</template>
