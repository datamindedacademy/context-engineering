<!-- Introduction, "More tools, worse choices". Draws the slide; the words come from the page's frontmatter `diagram:`.
  Left: the tool list with two named tools, then four groups of six blank tools. Right: the share of right picks.
  Clicks: 1 the four groups (violet, grey from click 2), 2 the right tool and 14% with all tools (grey from click 3), 3 a search picks one tool: 43%.
  diagram: list, tools: [2], groups: [4], right, metric, all { value, label }, search { note, value, label }. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <DgSlab :x="100" :y="20" :w="196" :h="318" :rx="10" />
    <text x="198" y="44" text-anchor="middle" class="dg-b">{{ t.list }}</text>
    <g class="dg-slab-s">
      <template v-for="(n, i) in t.tools" :key="i">
        <rect x="114" :y="58 + i * 26" width="168" height="20" rx="4" style="fill:#fff" /><text x="198" :y="72.5 + i * 26" text-anchor="middle" style="font-size:13px">{{ n }}</text>
      </template>
    </g>
    <g v-click="1">
      <g v-for="(p, g) in t.groups" :key="p">
        <text x="88" :y="135 + g * 56" text-anchor="end" class="dg-note" :style="{ fill: clicks === 1 ? '#543edc' : '#8a88a3' }">{{ p }}</text>
        <g v-for="r in 2" :key="r">
          <rect v-for="c in 3" :key="c" :x="114 + (c - 1) * 58" :y="120 + g * 56 + (r - 1) * 22" width="52" height="16" rx="3" :style="{ fill: '#fff', stroke: clicks === 1 ? '#543edc' : '#b4b2c6', strokeWidth: 1 }" />
        </g>
      </g>
    </g>
    <g v-click="2">
      <rect x="230" y="232" width="52" height="16" rx="3" :style="{ fill: clicks > 2 ? '#efeef4' : '#ece9fc', stroke: clicks > 2 ? '#8a88a3' : '#543edc', strokeWidth: 1.5 }" />
      <path d="M284 240 C 306 240, 312 286, 330 286" class="dg-line g" />
      <text x="338" y="291" class="dg-b" :style="{ fill: clicks > 2 ? '#8a88a3' : '#543edc' }">{{ t.right }}</text>
      <text x="338" y="122" class="dg-note">{{ t.metric }}</text>
      <text x="338" y="174" class="dg-serif" style="font-size:60px" :style="{ fill: clicks > 2 ? '#8a88a3' : '#543edc' }">{{ t.all.value }}</text>
      <text x="338" y="204" class="dg-b" :style="{ fill: clicks > 2 ? '#8a88a3' : '#080635' }">{{ t.all.label }}</text>
    </g>
    <g v-click="3">
      <DgArrow d="M300 96 H596" tone="grey" />
      <text x="448" y="86" text-anchor="middle" class="dg-note">{{ t.search.note }}</text>
      <rect x="606" y="80" width="100" height="32" rx="5" style="fill:#ece9fc;stroke:#543edc;stroke-width:2" />
      <text x="606" y="174" class="dg-serif dg-violet" style="font-size:60px">{{ t.search.value }}</text>
      <text x="606" y="204" class="dg-b">{{ t.search.label }}</text>
    </g>
  </svg>
</template>
