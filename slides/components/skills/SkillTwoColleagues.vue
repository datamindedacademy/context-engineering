<!-- Skills, "Typed from memory, one ticket ends two ways". The title as one picture: one ticket on the left forks into two lanes, one per colleague (a head, the name, the request typed from memory in a white card, monospace); each lane ends in a tag: its resolution (bold) on top, the reply it led to (serif) under it. The two tags face each other across a large "≠" between the lanes. Redesigned 30 November 2026 from the approved draft.
  State 01: the ticket (serif quote, its cap). Clicks: 1 the fork, the two colleagues and what each typed (the names violet at this click); 2 an arrow from each card to its tag and the resolution in it, and the "≠" (violet at this click); 3 the replies under the resolutions (violet at this click, then navy).
  diagram: ticket: [lines], cols: [two names], typed { cells: [[lines], [lines]] }, resolution { cells: [{ main }] }, reply { cells: [[lines], [lines]] }. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
// the two lanes: middle of the typed card
const LY = [86, 256], MID = 171
const CX = 268, CW = 274, CH = 64, RX = 584, RW = 284
const MONO = { fontFamily: 'ui-monospace, Menlo, monospace', fontSize: '14px' }
</script>

<template>
  <svg class="dg" viewBox="0 0 868 340" style="margin-top: 30px">
    <!-- the ticket -->
    <text x="0" y="114" class="dg-cap">TICKET</text>
    <text v-for="(l, j) in t.ticket" :key="j" x="0" :y="146 + j * 28" class="dg-serif" style="font-size:22px">{{ l }}</text>

    <!-- 1 · the fork: the same ticket, two colleagues, two requests typed from memory -->
    <DgStep v-slot="{ now: n }" :at="1">
      <DgArrow :d="`M176 ${MID} C 206 ${MID}, 204 ${LY[0]}, 228 ${LY[0]}`" :tone="n ? 'violet' : 'navy'" :head="false" />
      <DgArrow :d="`M176 ${MID} C 206 ${MID}, 204 ${LY[1]}, 228 ${LY[1]}`" :tone="n ? 'violet' : 'navy'" :head="false" />
      <g v-for="(c, k) in t.typed.cells" :key="k">
        <IxGlyph kind="head" :x="244" :y="LY[k]" :s="0.9" :tone="n ? 'violet' : 'navy'" />
        <text :x="CX" :y="LY[k] - CH / 2 - 10" class="dg-b" :class="{ 'dg-violet': n }" style="font-size:16px">{{ t.cols[k] }}</text>
        <rect :x="CX" :y="LY[k] - CH / 2" :width="CW" :height="CH" rx="6" class="ix-card" />
        <text v-for="(l, j) in c" :key="j" :x="CX + 16" :y="LY[k] - 5 + j * 21" :style="MONO">{{ l }}</text>
      </g>
    </DgStep>

    <!-- 2 · two resolutions, not equal: each the bold head of a tag -->
    <DgStep v-slot="{ now: n }" :at="2">
      <g v-for="(c, k) in t.resolution.cells" :key="k">
        <DgArrow :d="`M${CX + CW + 6} ${LY[k]} H${RX - 8}`" :tone="n ? 'violet' : 'navy'" />
        <rect :x="RX" :y="LY[k] - 44" :width="RW" height="96" rx="6" class="ix-tag" />
        <rect :x="RX" :y="LY[k] - 44" width="4" height="96" :style="{ fill: n || clicks >= 3 ? '#543edc' : '#080635', transition: 'fill 0.4s' }" />
        <text :x="RX + 16" :y="LY[k] - 14" class="dg-b" :class="{ 'dg-violet': n }" style="font-size:20px">{{ c.main }}</text>
      </g>
      <text :x="RX + RW / 2" :y="MID + 12" text-anchor="middle" class="dg-serif" :style="{ fontSize: '40px', fill: n ? '#543edc' : '#080635' }">≠</text>
    </DgStep>

    <!-- 3 · the replies they led to, under each resolution -->
    <DgStep v-slot="{ now: n }" :at="3">
      <g v-for="(c, k) in t.reply.cells" :key="k">
        <text v-for="(l, j) in c" :key="j" :x="RX + 16" :y="LY[k] + 14 + j * 21" class="dg-serif" :style="{ fontSize: '15px', fill: n ? '#543edc' : '#080635' }">{{ l }}</text>
      </g>
    </DgStep>
  </svg>
</template>
