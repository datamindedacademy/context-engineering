<!-- Introduction, "Four moves". Draws the slide; the words come from the page's frontmatter `diagram:`.
  The context window (IntroWindowBase) with two tool results and the plan in it; each click shows one move acting on it.
  Clicks: 1 load just in time (a doc from the pile adds the piece it needs), 2 write it outside (the plan leaves for a file),
  3 shrink (the two tool results become one summary, the arrows press down), 4 isolate (a second window and agent send back a short result),
  5 the two halves of the goal; every move label turns navy again. The label of the current move is violet, earlier ones grey.
  diagram: window { cap, base: [3] }, result, summary, piece, short, plan, moves: [4 x { head, note }], more: [2], less. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
// the slabs above the base: their place and size move with the clicks
const slabs = computed(() => {
  const c = clicks.value
  return [
    { k: 'b', t: t.value.result, on: true, y: c >= 3 ? 162 : c >= 2 ? 110 : 86, h: c >= 3 ? 20 : 34, v: c === 3, txt: c < 3 },
    { k: 'a', t: c >= 3 ? t.value.summary : t.value.result, on: true, y: c >= 3 ? 162 : c >= 2 ? 148 : 124, h: c >= 3 ? 20 : 34, v: c === 3, txt: true },
    { k: 'p', t: t.value.piece, on: c >= 1, y: c >= 3 ? 138 : c >= 2 ? 86 : 62, h: 20, v: c === 1, txt: true },
    { k: 's', t: t.value.short, on: c >= 4, y: 114, h: 20, v: c === 4, txt: true },
  ].filter(s => s.on)
})
const fill = (k: number) => clicks.value === k ? '#543edc' : clicks.value === 5 ? '#080635' : '#8a88a3'
// the load arrow bends to the piece it needs as that piece moves (its d animates, see the style below)
const LOAD_Y = [72, 72, 96, 148, 148, 148]
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <IntroWindowBase />
    <g v-for="s in slabs" :key="s.k" :class="s.v ? 'dg-slab-v' : 'dg-slab-s'">
      <rect x="356" width="156" rx="4" :style="{ y: s.y + 'px', height: s.h + 'px', transition: 'y 0.5s, height 0.5s' }" />
      <text v-if="s.txt" x="434" y="0" text-anchor="middle" :style="{ transform: `translateY(${s.y + s.h / 2 + 4.5}px)`, fontSize: s.h <= 22 ? '13px' : '15px', transition: 'transform 0.5s' }">{{ s.t }}</text>
    </g>
    <g :class="clicks >= 2 ? 'dg-slab-v' : 'dg-slab-s'" :style="{ transform: clicks >= 2 ? 'translate(156px, 60px) scale(0.3)' : 'none', transformOrigin: '434px 172px', opacity: clicks >= 2 ? 0 : 1, transition: 'transform 0.7s, opacity 0.7s' }"><rect x="356" y="162" width="156" height="20" rx="4" /><text x="434" y="176.5" text-anchor="middle" style="font-size:13px">{{ t.plan }}</text></g>
    <g v-if="clicks === 3"><DgArrow v-for="x in [404, 464]" :key="x" :d="`M${x} 66 V122`" tone="violet" /></g>
    <g v-click="1">
      <IntroDocPile :lit="clicks === 1 ? [2] : []" />
      <DgArrow :d="`M182 156 C 214 90, 290 ${LOAD_Y[clicks]}, 334 ${LOAD_Y[clicks]}`" :tone="clicks === 1 ? 'violet' : 'grey'" class="ix-load" />
      <text x="140" y="306" text-anchor="middle" class="dg-b" :style="{ fill: fill(1), fontSize: '17px' }">{{ t.moves[0].head }}</text>
      <text x="140" y="326" text-anchor="middle" class="dg-note">{{ t.moves[0].note }}</text>
    </g>
    <g v-click="2">
      <DgArrow d="M530 172 C 552 172, 556 226, 566 226" :tone="clicks === 2 || clicks === 3 ? 'violet' : 'grey'" :dash="clicks === 3" />
      <IxGlyph kind="doc" :tone="clicks === 2 || clicks === 3 ? 'violet' : 'grey'" :x="590" :y="226" :s="1.6" />
      <text x="618" y="222" class="dg-b" :style="{ fill: fill(2), fontSize: '17px' }">{{ t.moves[1].head }}</text>
      <text x="618" y="242" class="dg-note">{{ t.moves[1].note }}</text>
    </g>
    <g v-click="3">
      <text x="548" y="306" class="dg-b" :style="{ fill: fill(3), fontSize: '17px' }">{{ t.moves[2].head }}</text>
      <text x="548" y="326" class="dg-note">{{ t.moves[2].note }}</text>
    </g>
    <g v-click="4">
      <DgArrow d="M530 78 H640" :tone="clicks === 4 ? 'violet' : 'grey'" dash />
      <rect x="650" y="56" width="130" height="84" rx="12" class="dg-window" :style="{ stroke: clicks === 4 ? '#543edc' : '#b4b2c6' }" />
      <g :class="clicks === 4 ? 'dg-slab-v' : 'dg-slab-s'"><rect v-for="y in [118, 104, 90, 76, 62]" :key="y" x="662" :y="y" width="106" height="10" rx="3" /></g>
      <IxGlyph kind="agent" :tone="clicks === 4 ? 'violet' : 'grey'" :x="806" :y="98" :s="1.1" />
      <DgArrow d="M646 124 H536" :tone="clicks === 4 ? 'violet' : 'grey'" />
      <text x="715" y="164" text-anchor="middle" class="dg-b" :style="{ fill: fill(4), fontSize: '17px' }">{{ t.moves[3].head }}</text>
      <text x="715" y="184" text-anchor="middle" class="dg-note">{{ t.moves[3].note }}</text>
    </g>
    <g v-click="5">
      <text v-for="(l, i) in t.more" :key="i" x="24" :y="44 + i * 28" class="dg-serif dg-violet">{{ l }}</text>
      <text x="548" y="34" class="dg-serif dg-violet">{{ t.less }}</text>
    </g>
  </svg>
</template>

<style scoped>
/* DgArrow has no transition on its path; the load arrow's curve follows the moving slab */
.ix-load :deep(path) { transition: d 0.5s; }
</style>
