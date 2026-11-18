<!-- Introduction, "An agent is a model in a loop". Draws the slide; the words come from the page's frontmatter `diagram:`.
  Clicks: 1 the model asks for a tool, the harness with two tools ("can't act" grey once said), 2 the tool result and two limits (grey once said),
  3 the trip planner around the loop (violet arcs, cap and "again"; grey from click 4), 4 the third limit.
  diagram: traveller, request: [2], toModel, toTraveller, model, ask, tools: [2], harness, harnessNote, cantAct, result, limits: [2], agent, agentNote, again: [2], memory.
  The small grey request tag comes from IntroRequest. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, clicks, now } = useDg()
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <IxGlyph kind="head" :x="50" :y="190" :s="2" />
    <text x="50" y="242" text-anchor="middle" class="dg-note">{{ t.traveller }}</text>
    <g transform="translate(0 262) scale(0.62) translate(-90 -76)">
      <IntroRequest done />
    </g>
    <DgArrow d="M88 178 H276" />
    <text x="182" y="164" text-anchor="middle">{{ t.toModel }}</text>
    <DgArrow d="M276 204 H88" />
    <text x="182" y="228" text-anchor="middle">{{ t.toTraveller }}</text>
    <IxGlyph kind="agent" :x="332" :y="190" :s="2.6" />
    <text x="332" y="250" text-anchor="middle" class="dg-b">{{ t.model }}</text>

    <DgStep :at="1">
      <DgArrow d="M362 160 C 424 70, 546 66, 606 120" :tone="now(3) ? 'violet' : 'navy'" />
      <text x="484" y="68" text-anchor="middle">{{ t.ask }}</text>
      <DgSlab :x="642" :y="122" :w="186" :h="44" :rx="8" :label="t.tools[0]" />
      <DgSlab :x="642" :y="214" :w="186" :h="44" :rx="8" :label="t.tools[1]" />
      <rect x="620" y="84" width="230" height="212" rx="16" class="dg-frame" />
      <text x="620" y="70" class="dg-cap" style="fill:#080635">{{ t.harness }}</text>
      <text x="704" y="70" class="dg-note">{{ t.harnessNote }}</text>
      <g :class="{ 'ix-done': clicks > 1 }">
        <DgTag :x="290" :y="50" :w="100" :h="30" :lines="t.cantAct" />
      </g>
    </DgStep>

    <DgStep :at="2">
      <DgArrow d="M606 262 C 546 322, 424 318, 362 222" :tone="now(3) ? 'violet' : 'navy'" />
      <text x="484" y="272" text-anchor="middle">{{ t.result }}</text>
      <g :class="{ 'ix-done': clicks > 2 }">
        <DgTag :x="448" :y="336" :w="214" :h="30" :lines="t.limits[0]" />
        <DgTag :x="678" :y="336" :w="146" :h="30" :lines="t.limits[1]" />
      </g>
    </DgStep>

    <DgStep :at="3" v-slot="{ now: on }">
      <rect x="264" y="30" width="598" height="290" rx="20" :style="{ fill: 'none', stroke: on ? '#543edc' : '#b4b2c6', strokeWidth: 2, strokeDasharray: '8 6', transition: 'stroke 0.4s' }" />
      <text x="264" y="20" class="dg-cap" :class="{ 'dg-violet': on }">{{ t.agent }}</text>
      <text x="400" y="20" class="dg-note">{{ t.agentNote }}</text>
      <text v-for="(l, i) in t.again" :key="i" x="488" :y="186 + i * 28" text-anchor="middle" class="dg-serif" :style="{ fill: on ? '#543edc' : '#8a88a3' }">{{ l }}</text>
    </DgStep>

    <DgStep :at="4">
      <DgTag :x="268" :y="336" :w="164" :h="30" :lines="t.memory" />
    </DgStep>
  </svg>
</template>
