<!-- Skills (draft v2), "Without a procedure, the agent handles the same request in different ways". The problem is the agent's, not a colleague's (presenter, 1 December 2026): one request on the left; two runs of the same agent, each with the steps it chose and its result.
  State 01: the request, run 1: the agent, its steps (two small slabs) and its result. Clicks: 1 run 2: the same agent, another second step and another result (violet), and the ≠ between the two results.
  diagram: request: [2 lines], rows: [{ cap, steps: [2 labels], result }] (two). -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
const RY = [92, 248]
const tone = (k: number) => (now(k) ? 'violet' : 'navy') as 'violet' | 'navy'
</script>

<template>
  <svg class="dg" viewBox="0 0 868 340">
    <DgTag :x="10" :y="138" :w="196" :h="64" :lines="t.request" :size="16" serif bar="navy" />
    <DgStep v-for="(r, k) in t.rows" :key="k" :at="k" :appear="k > 0">
      <DgArrow :d="`M212 170 C 240 170, 232 ${RY[k]}, 256 ${RY[k]}`" :tone="now(k) ? 'violet' : 'grey'" :head="false" />
      <IxGlyph kind="agent" :x="282" :y="RY[k]" :s="1.6" :tone="tone(k)" />
      <text x="316" :y="RY[k] - 34" class="dg-cap" :class="{ 'dg-violet': now(k) }">{{ r.cap }}</text>
      <DgSlab :x="316" :y="RY[k] - 22" :w="128" :h="44" :rx="6" tone="soft" :label="r.steps[0]" :size="15" />
      <DgArrow :d="`M448 ${RY[k]} H462`" tone="grey" />
      <DgSlab :x="468" :y="RY[k] - 22" :w="140" :h="44" :rx="6" :tone="k === 1 && now(1) ? 'violet' : 'ink'" :label="r.steps[1]" :size="15" />
      <DgArrow :d="`M614 ${RY[k]} H644`" :tone="tone(k)" />
      <DgSlab :x="652" :y="RY[k] - 24" :w="200" :h="48" :rx="8" :tone="now(k) ? 'violet' : 'ink'" :label="r.result" bold :size="18" />
    </DgStep>
    <text v-click="1" x="752" y="181" text-anchor="middle" class="dg-b dg-violet" style="font-size:30px">≠</text>
  </svg>
</template>
