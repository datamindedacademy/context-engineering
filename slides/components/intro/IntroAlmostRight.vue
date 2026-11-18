<!-- Introduction, "Almost right is the worst noise". Draws the slide; the words come from the page's frontmatter `diagram:`.
  Top: the answer card. Left: four unrelated pages, tilted. Bottom: three near misses, each with the one line that differs in violet.
  Clicks: 0 the answer (its caption grey from click 1), 1 the unrelated pages (their label grey from click 2), 2 the three near misses.
  diagram: answer, card: [3, head first], unrelated { head, note }, near: [3 x [3, head first]], almost { head, note }.
  Which line of each near miss is violet (HI: 0 head, 1 or 2 a line) stays here. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
const HI = [1, 2, 0]
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <text x="434" y="36" text-anchor="middle" class="dg-b" :style="{ fill: clicks > 0 ? '#8a88a3' : '#543edc', fontSize: '17px' }">{{ t.answer }}</text>
    <g>
      <rect x="354" y="50" width="160" height="96" rx="6" style="fill:#fff;stroke:#080635;stroke-width:2" />
      <text x="370" y="78" class="dg-b">{{ t.card[0] }}</text>
      <text x="370" y="104">{{ t.card[1] }}</text>
      <text x="370" y="128">{{ t.card[2] }}</text>
    </g>
    <g v-click="1">
      <g style="fill:#fff;stroke:#b4b2c6;stroke-width:1.5">
        <rect x="24" y="52" width="80" height="104" rx="6" transform="rotate(-8 64 104)" />
        <rect x="138" y="40" width="80" height="104" rx="6" transform="rotate(7 178 92)" />
        <rect x="40" y="170" width="80" height="104" rx="6" transform="rotate(6 80 222)" />
        <rect x="152" y="160" width="80" height="104" rx="6" transform="rotate(-6 192 212)" />
      </g>
      <g style="fill:#e4e3ec">
        <g transform="rotate(-8 64 104)"><rect x="38" y="114" width="10" height="28" /><rect x="54" y="98" width="10" height="44" /><rect x="70" y="122" width="10" height="20" /><circle cx="64" cy="78" r="12" /></g>
        <g transform="rotate(7 178 92)"><rect x="152" y="60" width="24" height="5" rx="2.5" /><rect x="152" y="74" width="52" height="5" rx="2.5" /><rect x="152" y="88" width="18" height="5" rx="2.5" /><rect x="152" y="102" width="40" height="5" rx="2.5" /><rect x="152" y="116" width="28" height="5" rx="2.5" /></g>
        <g transform="rotate(6 80 222)"><rect x="54" y="190" width="20" height="20" rx="3" /><rect x="84" y="190" width="20" height="20" rx="3" /><rect x="54" y="220" width="20" height="20" rx="3" /><rect x="84" y="220" width="20" height="20" rx="3" /></g>
        <g transform="rotate(-6 192 212)"><circle cx="192" cy="198" r="22" /><rect x="168" y="234" width="48" height="5" rx="2.5" /></g>
      </g>
      <text x="24" y="306" class="dg-b" style="font-size:17px" :style="{ fill: clicks > 1 ? '#8a88a3' : '#543edc' }">{{ t.unrelated.head }}</text>
      <text x="24" y="326" class="dg-note">{{ t.unrelated.note }}</text>
    </g>
    <g v-click="2">
      <g v-for="(c, i) in t.near" :key="i">
        <rect :x="280 + i * 174" y="186" width="160" height="96" rx="6" style="fill:#fff;stroke:#080635;stroke-width:2" />
        <text :x="296 + i * 174" y="214" class="dg-b" :style="{ fill: HI[i] === 0 ? '#543edc' : '#080635' }">{{ c[0] }}</text>
        <text :x="296 + i * 174" y="240" :class="{ 'dg-b dg-violet': HI[i] === 1 }">{{ c[1] }}</text>
        <text :x="296 + i * 174" y="264" :class="{ 'dg-b dg-violet': HI[i] === 2 }">{{ c[2] }}</text>
      </g>
      <text x="534" y="310" text-anchor="middle" class="dg-b dg-violet" style="font-size:17px">{{ t.almost.head }}</text>
      <text x="534" y="330" text-anchor="middle" class="dg-note">{{ t.almost.note }}</text>
    </g>
  </svg>
</template>
