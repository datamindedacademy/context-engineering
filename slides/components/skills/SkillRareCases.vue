<!-- Skills, "Rare cases wait outside". The exercise's refund skill: its SKILL.md in the middle, with a special case among the steps (step 4, an item of 150 euro or more); the case moves out to a file in references/ on the right, SKILL.md gets shorter, a pointer line takes the case's place and the steps under it move up. Then the tickets on the left: the common tickets read only SKILL.md; the ticket of the case reads SKILL.md and then the reference. Since the polish of 29 November 2026 the file text is 15px monospace (24 apart) and the drawing is centred between the title and the footer.
  State 01: SKILL.md with the case in the body (its lines violet). Clicks: 1 the case's lines slide out to the right and fade, and the reference card appears with its own first lines (refLines), the SKILL.md frame shrinks, the pointer lines appear where the case was, the lines under it move up, 2 the common tickets (one tag), their arrow to SKILL.md, the case's lines navy, and the label over the reference (not read), 3 the ticket of the case, its arrow to SKILL.md and on to the reference (violet), the reference card and its lines violet, and the label over the reference changes from not read to read.
  diagram: file (the path above SKILL.md), body: [lines before the case], rare: [the case's lines], pointer: [lines], tail: [lines after the case], ref (the path above the reference), refLines: [the reference's first lines], tickets: [{ main, note }] (the common tickets; one or two tags; note: the price, which tells why), rareTicket: { main, note }, unread, read (one bold line each, over the reference). -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
const MONO = { fontFamily: 'ui-monospace, Menlo, monospace', fontSize: '15px', whiteSpace: 'pre' }
const LH = 24, FX = 240, FW = 306, FY = 30, TOP = FY + 30, RX = 580, RW = 288, TX = 0, TW = 200, TH = 52, PAD = 22
const MOVE = 'transform 0.7s ease-in-out'
const body = computed<string[]>(() => t.value.body ?? [])
const rare = computed<string[]>(() => t.value.rare ?? [])
const pointer = computed<string[]>(() => t.value.pointer ?? [])
const tail = computed<string[]>(() => t.value.tail ?? [])
// the case's lines follow the body; the reference card is drawn around them once they moved
const R0 = computed(() => TOP + body.value.length * LH)
const moved = computed(() => clicks.value >= 1)
// SKILL.md holds the case at first, then only the pointer lines; the tail moves up by the difference
const FH = computed(() => (body.value.length + (moved.value ? pointer.value.length : rare.value.length) + tail.value.length) * LH + PAD)
const lift = computed(() => (moved.value ? (pointer.value.length - rare.value.length) * LH : 0))
const T0 = computed(() => R0.value + rare.value.length * LH)
const RY = computed(() => R0.value - 30)
const refLines = computed<string[]>(() => t.value.refLines ?? rare.value)
const RH = computed(() => refLines.value.length * LH + PAD)
const rareTone = computed(() => clicks.value !== 2)
// the tickets: the common ones from the top of SKILL.md, the rare one level with the pointer
const rows = computed(() => (t.value.tickets ?? []).map((_: any, i: number) => FY + 10 + i * (TH + 12)))
const rareY = computed(() => R0.value + 6 - TH / 2)
const pointerY = computed(() => R0.value + 6)
</script>

<template>
  <svg class="dg" viewBox="0 0 868 320" style="margin-top: 42px">
    <text :x="FX + 16" :y="FY - 10" class="dg-note" :style="{ ...MONO, fontSize: '15px' }">{{ t.file }}</text>
    <rect :x="FX" :y="FY" :width="FW" :height="FH" rx="10" class="ix-card" :style="{ height: `${FH}px`, transition: 'height 0.7s ease-in-out' }" />
    <text v-for="(l, i) in body" :key="i" :x="FX + 18" :y="TOP + i * LH" :style="MONO">{{ l }}</text>
    <g :style="{ transform: `translateY(${lift}px)`, transition: MOVE }">
      <text v-for="(l, i) in tail" :key="i" :x="FX + 18" :y="T0 + i * LH" :style="MONO">{{ l }}</text>
    </g>

    <DgStep v-slot="{ now }" :at="1">
      <text :x="RX + 2" :y="RY - 10" class="dg-note" :style="{ ...MONO, fontSize: '15px' }">{{ t.ref }}</text>
      <rect :x="RX" :y="RY" :width="RW" :height="RH" rx="10" class="ix-card" :style="clicks >= 3 ? { stroke: '#543edc', strokeWidth: 2 } : undefined" />
      <text v-for="(l, i) in pointer" :key="i" :x="FX + 18" :y="R0 + i * LH" :style="MONO" :class="{ 'dg-violet': now || clicks >= 3 }">{{ l }}</text>
    </DgStep>

    <!-- the reference's own lines, in its card -->
    <g :style="{ opacity: moved ? 1 : 0, transition: 'opacity 0.4s 0.5s' }">
      <text v-for="(l, i) in refLines" :key="i" :x="RX + 18" :y="R0 + i * LH" :style="MONO" :class="{ 'dg-violet': rareTone }">{{ l }}</text>
    </g>
    <!-- the case: in the body at first, then it slides out and fades into the reference -->
    <g :style="{ transform: moved ? `translateX(${RX - FX}px)` : 'none', opacity: moved ? 0 : 1, transition: `${MOVE}, opacity 0.5s 0.3s` }">
      <text v-for="(l, i) in rare" :key="i" :x="FX + 18" :y="R0 + i * LH" :style="MONO" :class="{ 'dg-violet': rareTone }">{{ l }}</text>
    </g>

    <DgStep :at="2">
      <g v-for="(tk, i) in t.tickets" :key="i" :class="{ 'ix-done': clicks >= 3 }">
        <rect :x="TX" :y="rows[i]" :width="TW" :height="TH" rx="6" class="ix-tag" />
        <rect :x="TX" :y="rows[i]" width="4" :height="TH" class="ix-bar" />
        <text :x="TX + 16" :y="rows[i] + 22" class="dg-b" style="font-size:16px">{{ tk.main }}</text>
        <text :x="TX + 16" :y="rows[i] + 42" class="dg-note">{{ tk.note }}</text>
        <DgArrow :d="`M${TX + TW + 6} ${rows[i] + TH / 2} H${FX - 6}`" tone="grey" />
      </g>
      <g :style="{ opacity: clicks >= 3 ? 0 : 1, transition: 'opacity 0.4s' }">
        <text :x="RX" :y="RY - 40" class="dg-b" style="font-size:17px">{{ t.unread }}</text>
      </g>
    </DgStep>

    <DgStep :at="3">
      <text :x="RX" :y="RY - 40" class="dg-b dg-violet" style="font-size:17px">{{ t.read }}</text>
      <rect :x="TX" :y="rareY" :width="TW" :height="TH" rx="6" class="ix-tag" />
      <rect :x="TX" :y="rareY" width="4" :height="TH" class="ix-bar" />
      <text :x="TX + 16" :y="rareY + 22" class="dg-b dg-violet" style="font-size:16px">{{ t.rareTicket.main }}</text>
      <text :x="TX + 16" :y="rareY + 42" class="dg-note">{{ t.rareTicket.note }}</text>
      <DgArrow :d="`M${TX + TW + 6} ${rareY + TH / 2} H${FX - 6}`" tone="violet" />
      <DgArrow :d="`M${FX + FW + 6} ${pointerY} H${RX - 6}`" tone="violet" />
    </DgStep>
  </svg>
</template>
