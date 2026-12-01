<!-- Skills (draft v2), "SKILL.md: a name, a description, then the steps". The whole file as one page: the front matter on top, the body under it; two steps of the body point to other files.
  State 01: the file, plain. Clicks: 1 the front matter is lit (a pale violet band) with its label: what is required, what is optional; 2 the body is lit, with its label; 3 the two steps that name another file turn violet, with an arrow each to that file: a script and a reference.
  diagram: file, front: [3 lines], title, steps: [6 lines; steps 2 and 4 name a file], fm { cap, main, note }, body { cap, main }, files: [the script's label, the reference's label]. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, now, clicks } = useDg()
const MONO = 'ui-monospace, Menlo, monospace'
const VIOLET = '#543edc', NAVY = '#080635'
const SY = (k: number) => 176 + k * 26
const LINKS = [1, 3]
</script>

<template>
  <svg class="dg" viewBox="0 0 868 340">
    <text x="40" y="14" class="dg-note" :style="{ fontFamily: MONO }">{{ t.file }}</text>
    <rect x="40" y="24" width="360" height="310" rx="8" :style="{ fill: '#fff', stroke: NAVY, strokeWidth: 1.5 }" />
    <rect x="48" y="32" width="344" height="100" rx="5" :style="{ fill: now(1) ? '#ece9fc' : '#fff', transition: 'fill 0.4s' }" />
    <rect x="48" y="138" width="344" height="188" rx="5" :style="{ fill: now(2) ? '#ece9fc' : '#fff', transition: 'fill 0.4s' }" />
    <g :style="{ fontFamily: MONO }">
      <text x="60" y="52" style="font-size:13px; fill:#8a88a3">---</text>
      <text v-for="(l, k) in t.front" :key="k" x="60" :y="72 + k * 19" style="font-size:13px; white-space:pre" :class="{ 'dg-b': k === 0 }">{{ l }}</text>
      <text x="60" y="126" style="font-size:13px; fill:#8a88a3">---</text>
      <text x="60" y="158" class="dg-b" style="font-size:13px">{{ t.title }}</text>
      <text v-for="(l, k) in t.steps" :key="k" x="60" :y="SY(k) + 4" style="font-size:13px"
        :style="{ fill: LINKS.includes(k) && clicks >= 3 ? VIOLET : NAVY, fontWeight: LINKS.includes(k) && clicks >= 3 ? 700 : 400, transition: 'fill 0.4s' }">{{ k + 1 }}. {{ l }}</text>
    </g>

    <g v-click="1">
      <path d="M404 82 H424" class="dg-line" :class="now(1) ? 'v' : 'g'" />
      <text x="434" y="70" class="dg-cap" :class="{ 'dg-violet': now(1) }">{{ t.fm.cap }}</text>
      <text x="434" y="92" class="dg-b" style="font-size:17px">{{ t.fm.main }}</text>
      <text x="434" y="114" class="dg-note">{{ t.fm.note }}</text>
    </g>
    <g v-click="2">
      <path d="M404 152 H424" class="dg-line" :class="now(2) ? 'v' : 'g'" />
      <text x="434" y="146" class="dg-cap" :class="{ 'dg-violet': now(2) }">{{ t.body.cap }}</text>
      <text x="434" y="168" class="dg-b" style="font-size:17px">{{ t.body.main }}</text>
    </g>
    <g v-click="3">
      <DgArrow :d="`M404 ${SY(1)} C 450 ${SY(1)}, 450 220, 496 220`" tone="violet" />
      <SkvDoc :x="502" :y="194" :w="44" :h="52" :lines="5" code tone="violet" />
      <text x="560" y="226" class="dg-b" style="font-size:16px">{{ t.files[0] }}</text>
      <DgArrow :d="`M404 ${SY(3)} C 450 ${SY(3)}, 450 290, 496 290`" tone="violet" />
      <SkvDoc :x="502" :y="264" :w="44" :h="52" :lines="5" tone="violet" />
      <text x="560" y="296" class="dg-b" style="font-size:16px">{{ t.files[1] }}</text>
    </g>
  </svg>
</template>
