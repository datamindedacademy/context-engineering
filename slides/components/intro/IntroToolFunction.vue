<!-- Introduction, "A tool is a function". A tool as a box: the function the harness runs, with a name and a description; the description sits in the window, the result enters it.
  State 01: the window with the instructions and the ticket (the tool list slot stays empty). Clicks: 1 the name and description (a tag in the tool) and the tool list slab they become in the window, 2 the tool call the model writes and the arrow to the function, 3 the tool result back into the window.
  diagram: window { cap, base: [instructions, tool list, ticket, tool call, tool result] }, tool, fn, fnNote, tag, desc, call, result. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <DgWindow :x="60" :y="40" :w="210" :h="300" :cap="t.window.cap" :slabs="[
      { label: t.window.base[0], tone: 'navy' },
      { label: t.window.base[1], tone: 'navy', at: 1 },
      { label: t.window.base[2], h: 22 },
      { label: t.window.base[3], h: 22, size: 14, at: 2 },
      { label: t.window.base[4], h: 56, at: 3 },
    ]" />

    <text x="520" y="92" class="dg-cap">{{ t.tool }}</text>
    <rect x="520" y="104" width="300" height="220" rx="16" class="dg-frame" />
    <DgSlab :x="560" :y="128" :w="226" :h="132" :rx="8" tone="navy" />
    <text x="673" y="188" text-anchor="middle" class="dg-b" style="font-size:17px">{{ t.fn }}</text>
    <text x="673" y="212" text-anchor="middle" class="dg-note">{{ t.fnNote }}</text>

    <DgStep :at="1">
      <DgTag :x="560" :y="274" :w="226" :h="30" :lines="t.tag" :bar="now(1) ? 'violet' : 'navy'" />
      <DgArrow d="M552 289 H278" :tone="now(1) ? 'violet' : 'grey'" dash />
      <text x="414" y="314" text-anchor="middle" :class="now(1) ? 'dg-violet' : 'dg-note'">{{ t.desc }}</text>
    </DgStep>

    <DgStep :at="2">
      <DgArrow d="M262 235 H552" :tone="now(2) ? 'violet' : 'navy'" />
      <text x="414" y="223" text-anchor="middle" :class="{ 'dg-violet': now(2) }">{{ t.call }}</text>
    </DgStep>

    <DgStep :at="3">
      <DgArrow d="M552 192 H278" :tone="now(3) ? 'violet' : 'navy'" />
      <text x="414" y="180" text-anchor="middle" :class="{ 'dg-violet': now(3) }">{{ t.result }}</text>
    </DgStep>
  </svg>
</template>
