<!-- Skills, method ("The first lines of SKILL.md"). Draws the slide; the words come from the page's frontmatter `diagram:`.
  A page of SKILL.md: the frontmatter (name, description) lit before any click, with its label on the right.
  Clicks: 1 the procedure under it (its budget check line violet), 2 the builder's own step slides in (the lines under it move down 20).
  The frontmatter delimiter (three dashes) stays here: Slidev splits a page's frontmatter at any line with three dashes.
  diagram: cap, name { key, value }, description { key, lines: [3] }, seen { head, note },
  steps: [2], later: [3, the second is the budget check line], procedure { head, note }, own, ownLabel { head, note }. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
const FENCE = '---'
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <text x="40" y="20" class="dg-cap">{{ t.cap }}</text>
    <path d="M40 30 H526 L560 64 V336 H40 Z" style="fill:#fff;stroke:#080635;stroke-width:2;stroke-linejoin:round" />
    <path d="M526 30 V64 H560" style="fill:none;stroke:#080635;stroke-width:2;stroke-linejoin:round" />
    <rect x="52" y="42" width="468" height="152" rx="6" :style="{ fill: clicks === 0 ? '#ece9fc' : '#f3f3f7', transition: 'fill 0.4s' }" />
    <text x="64" y="66" class="dg-note">{{ FENCE }}</text>
    <text x="64" y="92"><tspan class="dg-b">{{ t.name.key }}</tspan> {{ t.name.value }}</text>
    <text x="64" y="118"><tspan class="dg-b">{{ t.description.key }}</tspan> {{ t.description.lines[0] }}</text>
    <text v-for="(l, i) in t.description.lines.slice(1)" :key="i" x="64" :y="140 + i * 22">{{ l }}</text>
    <text x="64" y="186" class="dg-note">{{ FENCE }}</text>
    <path d="M578 42 h8 V194 h-8" class="dg-line" :class="clicks === 0 ? 'v' : 'g'" />
    <text x="604" y="110" class="dg-b" style="font-size:17px" :style="{ fill: clicks === 0 ? '#543edc' : '#8a88a3' }">{{ t.seen.head }}</text>
    <text x="604" y="132" class="dg-note">{{ t.seen.note }}</text>
    <DgStep :at="1">
      <text v-for="(l, i) in t.steps" :key="i" x="64" :y="220 + i * 20">{{ l }}</text>
      <g :style="{ transform: clicks < 2 ? 'translateY(-20px)' : 'none', transition: 'transform 0.5s' }">
        <text v-for="(l, i) in t.later" :key="i" x="64" :y="280 + i * 20" :class="i === 1 ? { 'dg-b': true, 'dg-violet': clicks === 1 } : undefined">{{ l }}</text>
      </g>
      <path d="M578 206 h8 V328 h-8" class="dg-line" :class="clicks === 1 ? 'v' : 'g'" />
      <text x="604" y="314" class="dg-b" style="font-size:17px" :style="{ fill: clicks === 1 ? '#543edc' : '#8a88a3' }">{{ t.procedure.head }}</text>
      <text x="604" y="336" class="dg-note">{{ t.procedure.note }}</text>
    </DgStep>
    <DgStep :at="2">
      <rect x="52" y="246" width="4" height="20" style="fill:#543edc" />
      <text x="64" y="260" class="dg-b dg-violet">{{ t.own }}</text>
      <path d="M400 254 H596" class="dg-line v" />
      <text x="604" y="256" class="dg-b dg-violet" style="font-size:17px">{{ t.ownLabel.head }}</text>
      <text x="604" y="278" class="dg-note">{{ t.ownLabel.note }}</text>
    </DgStep>
  </svg>
</template>
