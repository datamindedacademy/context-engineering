<!-- Introduction, "A tool does what the model can't". A tool as a box: the function the harness runs, what it adds (act, look up, compute), a name and a description; the description sits in the window, the result enters it.
  State 01: the window with the instructions and the user message (the tool list slot stays empty), and the tool box with its function. Clicks: 1 what the function adds, three chips inside it (the answers to the three limits), 2 the name and description (a tag in the tool) and the tool list slab they become in the window, 3 the tool call the model writes and the arrow to the function, 4 the tool result back into the window, 5 the model's reply to the user drops in on top (violet), so the sequence ends on the answer.
  diagram: window { cap, base: [instructions, tool list, user message, tool call, tool result, reply to the user] }, tool, fn, fnNote, does: [3 chips], tag, desc, call, result. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <DgWindow :x="60" :y="40" :w="210" :h="300" :cap="t.window.cap" :slabs="[
      { label: t.window.base[0], tone: 'navy' },
      { label: t.window.base[1], tone: 'navy', at: 2 },
      { label: t.window.base[2], h: 22 },
      { label: t.window.base[3], h: 22, size: 14, at: 3 },
      { label: t.window.base[4], h: 56, at: 4 },
      { label: t.window.base[5], h: 26, at: 5 },
    ]" />

    <text x="520" y="92" class="dg-cap">{{ t.tool }}</text>
    <rect x="520" y="104" width="300" height="220" rx="16" class="dg-frame" />
    <DgSlab :x="536" :y="122" :w="268" :h="138" :rx="8" tone="navy" />
    <text x="670" y="156" text-anchor="middle" class="dg-b" style="font-size:17px">{{ t.fn }}</text>
    <text x="670" y="180" text-anchor="middle" class="dg-note">{{ t.fnNote }}</text>

    <DgStep :at="1">
      <DgSlab v-for="(d, i) in t.does" :key="i" :x="544 + i * 86" :y="204" :w="80" :h="38" :rx="6" :tone="now(1) ? 'violet' : 'ink'" :label="d" :size="14" />
    </DgStep>

    <DgStep :at="2">
      <DgTag :x="536" :y="274" :w="268" :h="30" :lines="t.tag" :bar="now(2) ? 'violet' : 'navy'" />
      <DgArrow d="M528 289 H278" :tone="now(2) ? 'violet' : 'grey'" dash />
      <text x="408" y="314" text-anchor="middle" :class="now(2) ? 'dg-violet' : 'dg-note'">{{ t.desc }}</text>
    </DgStep>

    <DgStep :at="3">
      <DgArrow d="M262 235 H528" :tone="now(3) ? 'violet' : 'navy'" />
      <text x="408" y="223" text-anchor="middle" :class="{ 'dg-violet': now(3) }">{{ t.call }}</text>
    </DgStep>

    <DgStep :at="4">
      <DgArrow d="M528 192 H278" :tone="now(4) ? 'violet' : 'navy'" />
      <text x="408" y="180" text-anchor="middle" :class="{ 'dg-violet': now(4) }">{{ t.result }}</text>
    </DgStep>
  </svg>
</template>
