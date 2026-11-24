<!-- Skills, "Rare cases wait outside". A what if on the broken-item skill: its SKILL.md in the middle, with a rare case at the bottom of the body (the WHAT IF pill beside it); the rare case and its pill move out to a file in references/ on the right, SKILL.md gets shorter, and a pointer line takes the rare case's place. Then the tickets on the left: three real broken-item tickets read only SKILL.md; one rare ticket reads SKILL.md and then the reference.
  State 01: SKILL.md with the rare case in the body (the rare lines violet, the pill at their bottom right). Clicks: 1 the rare lines and the pill slide out into the reference card on the right, the SKILL.md frame shrinks, the pointer line appears where the rare lines were, 2 the three tickets, their arrows to SKILL.md, the rare lines navy, and the note over the reference (unread), 3 the rare ticket, its arrow to SKILL.md and on to the reference (violet), the reference card and its lines violet, and the note over the reference changes from unread to read.
  diagram: file (the path above SKILL.md), body: [lines], rare: [lines], pointer: [lines], ref (the path above the reference), tickets: [{ main, note }] (three), rareTicket: { main, note }, pill, unread: { main, note }, read: { main, note }. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
const MONO = { fontFamily: 'ui-monospace, Menlo, monospace', fontSize: '13px', whiteSpace: 'pre' }
const LH = 20, FX = 274, FW = 276, FY = 30, TOP = FY + 28, RX = 614, RW = 254, TX = 0, TW = 214, TH = 48, PW = 78
// the bottom padding of a card that holds the rare lines, so the pill clears its border
const PAD = 32
const MOVE = 'transform 0.7s ease-in-out'
const body = computed<string[]>(() => t.value.body ?? [])
const rare = computed<string[]>(() => t.value.rare ?? [])
const pointer = computed<string[]>(() => t.value.pointer ?? [])
// the rare lines start one blank line under the body; the reference card is drawn around them once they moved
const R0 = computed(() => TOP + (body.value.length + 1) * LH)
const moved = computed(() => clicks.value >= 1)
// SKILL.md holds the rare lines at first, then only the pointer lines
const FH = computed(() => moved.value ? (body.value.length + 1 + pointer.value.length) * LH + 22 : (body.value.length + 1 + rare.value.length) * LH + PAD)
const RY = computed(() => R0.value - 30)
const RH = computed(() => rare.value.length * LH + PAD)
// the pill sits right-aligned on the last rare line, in SKILL.md and then in the reference card
const pillY = computed(() => R0.value + (rare.value.length - 1) * LH - 15)
const rareTone = computed(() => clicks.value !== 2)
// the tickets: three stacked from the top, the rare one level with the pointer
const ROWS = [FY, FY + 60, FY + 120]
const rareY = computed(() => R0.value + 8 - TH / 2)
const pointerY = computed(() => R0.value + 6)
</script>

<template>
  <svg class="dg" viewBox="0 0 868 330">
    <text :x="FX + 16" :y="FY - 10" class="dg-note" :style="{ ...MONO, fontSize: '14px' }">{{ t.file }}</text>
    <rect :x="FX" :y="FY" :width="FW" :height="FH" rx="10" class="ix-card" :style="{ height: `${FH}px`, transition: 'height 0.7s ease-in-out' }" />
    <text v-for="(l, i) in body" :key="i" :x="FX + 18" :y="TOP + i * LH" :style="MONO">{{ l }}</text>

    <DgStep v-slot="{ now }" :at="1">
      <text :x="RX + 2" :y="RY - 10" class="dg-note" :style="{ ...MONO, fontSize: '14px' }">{{ t.ref }}</text>
      <rect :x="RX" :y="RY" :width="RW" :height="RH" rx="10" class="ix-card" :style="clicks >= 3 ? { stroke: '#543edc', strokeWidth: 2 } : undefined" />
      <text v-for="(l, i) in pointer" :key="i" :x="FX + 18" :y="R0 + i * LH" :style="MONO" :class="{ 'dg-violet': now || clicks >= 3 }">{{ l }}</text>
    </DgStep>

    <!-- the rare case: in the body at first, then in the reference card (drawn after the card, which is white) -->
    <g :style="{ transform: moved ? `translateX(${RX - FX}px)` : 'none', transition: MOVE }">
      <text v-for="(l, i) in rare" :key="i" :x="FX + 18" :y="R0 + i * LH" :style="MONO" :class="{ 'dg-violet': rareTone }">{{ l }}</text>
    </g>
    <!-- its pill: right-aligned in SKILL.md, then right-aligned in the reference card -->
    <g class="ix-pill" :style="{ transform: moved ? `translateX(${RX + RW - FX - FW}px)` : 'none', transition: MOVE }">
      <rect :x="FX + FW - PW - 12" :y="pillY" :width="PW" height="22" rx="11" />
      <text :x="FX + FW - PW / 2 - 12" :y="pillY + 15" text-anchor="middle">{{ t.pill }}</text>
    </g>

    <DgStep :at="2">
      <g v-for="(tk, i) in t.tickets" :key="i" :class="{ 'ix-done': clicks >= 3 }">
        <rect :x="TX" :y="ROWS[i]" :width="TW" :height="TH" rx="6" class="ix-tag" />
        <rect :x="TX" :y="ROWS[i]" width="4" :height="TH" class="ix-bar" />
        <text :x="TX + 16" :y="ROWS[i] + 20" class="dg-b" style="font-size:16px">{{ tk.main }}</text>
        <text :x="TX + 16" :y="ROWS[i] + 39" class="dg-note">{{ tk.note }}</text>
        <DgArrow :d="`M${TX + TW + 6} ${ROWS[i] + TH / 2} H${FX - 6}`" tone="grey" />
      </g>
      <g :style="{ opacity: clicks >= 3 ? 0 : 1, transition: 'opacity 0.4s' }">
        <text :x="RX" :y="RY - 62" class="dg-b" style="font-size:17px">{{ t.unread.main }}</text>
        <text :x="RX" :y="RY - 40" class="dg-note">{{ t.unread.note }}</text>
      </g>
    </DgStep>

    <DgStep :at="3">
      <text :x="RX" :y="RY - 62" class="dg-b dg-violet" style="font-size:17px">{{ t.read.main }}</text>
      <text :x="RX" :y="RY - 40" class="dg-note">{{ t.read.note }}</text>
      <rect :x="TX" :y="rareY" :width="TW" :height="TH" rx="6" class="ix-tag" />
      <rect :x="TX" :y="rareY" width="4" :height="TH" class="ix-bar" />
      <text :x="TX + 16" :y="rareY + 20" class="dg-b dg-violet" style="font-size:16px">{{ t.rareTicket.main }}</text>
      <text :x="TX + 16" :y="rareY + 39" class="dg-note">{{ t.rareTicket.note }}</text>
      <DgArrow :d="`M${TX + TW + 6} ${rareY + TH / 2} H${FX - 6}`" tone="violet" />
      <DgArrow :d="`M${FX + FW + 6} ${pointerY} H${RX - 6}`" tone="violet" />
    </DgStep>
  </svg>
</template>
