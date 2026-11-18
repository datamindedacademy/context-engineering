<!-- RAG, in the agent ("The agent decides when to search"). Draws the slide; the words come from the page's frontmatter `diagram:`.
  The Introduction's loop comes back in grey (traveller, model, the two arcs), with the harness and the MCP servers.
  Clicks: 1 the search tool in the harness, 2 the planning skill says when to search, 3 the chain of three searches, 4 the takeaway.
  diagram: traveller, request, itinerary, model, ask, result, again: [2], harness, tools: [4], mcp, servers: [2],
  search: [2] (the tool name, its input), custom: [2], returns { pre, key, post }, skill, skillNote, chain: [3], takeaway: [2]. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t } = useDg()
const TOOLS = [{ x: 352, y: 72, w: 100 }, { x: 352, y: 108, w: 100 }, { x: 352, y: 144, w: 100 }, { x: 470, y: 72, w: 98 }]
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <g class="ix-done">
      <IxGlyph kind="head" tone="grey" :x="36" :y="150" :s="2" />
      <text x="36" y="198" text-anchor="middle" class="dg-note">{{ t.traveller }}</text>
      <text x="119" y="124" text-anchor="middle">{{ t.request }}</text>
      <text x="119" y="188" text-anchor="middle">{{ t.itinerary }}</text>
      <IxGlyph kind="agent" tone="grey" :x="204" :y="150" :s="2.6" />
      <text x="204" y="210" text-anchor="middle" class="dg-b">{{ t.model }}</text>
      <text x="270" y="48" text-anchor="middle">{{ t.ask }}</text>
      <text x="270" y="268" text-anchor="middle">{{ t.result }}</text>
      <text v-for="(l, i) in t.again" :key="i" x="288" :y="146 + i * 22" text-anchor="middle" class="dg-serif" style="font-size:18px">{{ l }}</text>
    </g>
    <DgArrow d="M70 138 H168" tone="grey" />
    <DgArrow d="M168 164 H70" tone="grey" />
    <DgArrow d="M228 120 C 262 56, 304 52, 334 78" tone="grey" />
    <DgArrow d="M334 222 C 304 248, 262 244, 228 182" tone="grey" />

    <rect x="340" y="56" width="240" height="190" rx="16" class="dg-frame" />
    <text x="340" y="46" class="dg-cap">{{ t.harness }}</text>
    <DgSlab v-for="(b, i) in TOOLS" :key="i" :x="b.x" :y="b.y" :w="b.w" :h="28" :rx="6" :label="t.tools[i]" :size="14" tone="soft" />
    <path d="M568 86 H604" class="dg-line g" />
    <rect x="604" y="46" width="264" height="80" rx="12" class="dg-frame" />
    <text x="616" y="66" class="dg-cap">{{ t.mcp }}</text>
    <text v-for="(l, i) in t.servers" :key="i" x="616" :y="90 + i * 22" style="font-size:14px;fill:#8a88a3">{{ l }}</text>

    <DgStep :at="1" v-slot="{ now: on }">
      <DgSlab :x="352" :y="184" :w="216" :h="50" :rx="8" :tone="on ? 'violet' : 'navy'">
        <text v-for="(l, i) in t.search" :key="i" x="460" :y="205 + i * 19" text-anchor="middle" style="font-size:14px;font-weight:700">{{ l }}</text>
      </DgSlab>
      <path d="M568 209 H600" class="dg-line g" />
      <text v-for="(l, i) in t.custom" :key="i" x="608" :y="204 + i * 20" class="dg-note">{{ l }}</text>
      <text x="340" y="274" class="dg-note">{{ t.returns.pre }} <tspan class="dg-b" :style="{ fill: on ? '#543edc' : '#080635' }">{{ t.returns.key }}</tspan> {{ t.returns.post }}</text>
    </DgStep>

    <DgStep :at="2" v-slot="{ now: on }">
      <IxGlyph kind="doc" :tone="on ? 'violet' : 'navy'" :x="140" :y="268" :s="1.5" />
      <DgArrow d="M148 246 L170 186" :tone="on ? 'violet' : 'navy'" />
      <text x="118" y="264" text-anchor="end" class="dg-b" :style="{ fill: on ? '#543edc' : '#080635' }">{{ t.skill }}</text>
      <text x="118" y="284" text-anchor="end" class="dg-note">{{ t.skillNote }}</text>
    </DgStep>

    <DgStep :at="3" v-slot="{ now: on }">
      <g :style="{ fill: on ? '#543edc' : '#8a88a3', transition: 'fill 0.4s' }">
        <template v-for="(l, i) in t.chain" :key="i">
          <text x="620" :y="286 + i * 28" class="dg-serif" style="fill:inherit;font-size:22px">{{ i + 1 }}</text>
          <text x="644" :y="284 + i * 28" class="dg-b" style="fill:inherit">{{ l }}</text>
        </template>
      </g>
    </DgStep>

    <DgStep :at="4">
      <text v-for="(l, i) in t.takeaway" :key="i" x="0" :y="326 + i * 24" class="dg-b dg-violet" style="font-size:17px">{{ l }}</text>
    </DgStep>
  </svg>
</template>
