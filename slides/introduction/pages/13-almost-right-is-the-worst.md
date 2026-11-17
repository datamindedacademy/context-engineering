---
layout: default
outline: 13
label: 'Why not everything'
clicks: 2
---

# Almost right is the worst noise

<svg class="dg" viewBox="0 0 868 380">
  <text x="434" y="36" text-anchor="middle" class="dg-b" :style="{ fill: $clicks > 0 ? '#8a88a3' : '#543edc', fontSize: '17px' }">the answer</text>
  <g>
    <rect x="354" y="50" width="160" height="96" rx="6" style="fill:#fff;stroke:#080635;stroke-width:2"/>
    <text x="370" y="78" class="dg-b">hotel listing</text>
    <text x="370" y="104">your dates</text>
    <text x="370" y="128">this year's price</text>
  </g>
  <g v-click="1">
    <g style="fill:#fff;stroke:#b4b2c6;stroke-width:1.5">
      <rect x="24" y="52" width="80" height="104" rx="6" transform="rotate(-8 64 104)"/>
      <rect x="138" y="40" width="80" height="104" rx="6" transform="rotate(7 178 92)"/>
      <rect x="40" y="170" width="80" height="104" rx="6" transform="rotate(6 80 222)"/>
      <rect x="152" y="160" width="80" height="104" rx="6" transform="rotate(-6 192 212)"/>
    </g>
    <g style="fill:#e4e3ec">
      <g transform="rotate(-8 64 104)"><rect x="38" y="114" width="10" height="28"/><rect x="54" y="98" width="10" height="44"/><rect x="70" y="122" width="10" height="20"/><circle cx="64" cy="78" r="12"/></g>
      <g transform="rotate(7 178 92)"><rect x="152" y="60" width="24" height="5" rx="2.5"/><rect x="152" y="74" width="52" height="5" rx="2.5"/><rect x="152" y="88" width="18" height="5" rx="2.5"/><rect x="152" y="102" width="40" height="5" rx="2.5"/><rect x="152" y="116" width="28" height="5" rx="2.5"/></g>
      <g transform="rotate(6 80 222)"><rect x="54" y="190" width="20" height="20" rx="3"/><rect x="84" y="190" width="20" height="20" rx="3"/><rect x="54" y="220" width="20" height="20" rx="3"/><rect x="84" y="220" width="20" height="20" rx="3"/></g>
      <g transform="rotate(-6 192 212)"><circle cx="192" cy="198" r="22"/><rect x="168" y="234" width="48" height="5" rx="2.5"/></g>
    </g>
    <text x="24" y="306" class="dg-b" style="font-size:17px" :style="{ fill: $clicks > 1 ? '#8a88a3' : '#543edc' }">unrelated</text>
    <text x="24" y="326" class="dg-note">easy to ignore</text>
  </g>
  <g v-click="2">
    <g v-for="(c, i) in [['hotel listing', 'other dates', 'this year\'s price', 1], ['hotel listing', 'your dates', 'last year\'s price', 2], ['hotel review', 'similar hotel', 'same area', 0]]" :key="i">
      <rect :x="280 + i * 174" y="186" width="160" height="96" rx="6" style="fill:#fff;stroke:#080635;stroke-width:2"/>
      <text :x="296 + i * 174" y="214" class="dg-b" :style="{ fill: c[3] === 0 ? '#543edc' : '#080635' }">{{ c[0] }}</text>
      <text :x="296 + i * 174" y="240" :class="{ 'dg-b dg-violet': c[3] === 1 }">{{ c[1] }}</text>
      <text :x="296 + i * 174" y="264" :class="{ 'dg-b dg-violet': c[3] === 2 }">{{ c[2] }}</text>
    </g>
    <text x="534" y="310" text-anchor="middle" class="dg-b dg-violet" style="font-size:17px">almost right</text>
    <text x="534" y="330" text-anchor="middle" class="dg-note">looks like the answer</text>
  </g>
</svg>

<p v-click="1" class="sm-src">Cuconasu et al., The Power of Noise, SIGIR 2024 · Chroma, Context Rot, 2025</p>

<!--
Here is the one page in the trip planner's pile that holds the answer: the listing of the hotel it wants, for the traveller's dates, at this year's price.

[click] Pages about something else do little harm. Call all the extra pages noise. In one study, adding random documents even made the answers better.

[click] Pages that are almost right mislead the model. For the trip planner, that is the same hotel on other dates, the same listing with last year's prices, or a review of a similar hotel in the same area. Each one looks like the answer and gives the wrong dates, the wrong price or the wrong hotel. On a desk, it is two memos on the same subject where only one answers your question. With attention stretched thin, the model mixes them up. In the same study, the passages that scored high in the search but did not hold the answer made the answers worse. Another study found that even one such passage lowers the score. The closer a page looks to the answer, the more it misleads, and every extra search result brings more of them. The tool descriptions are pages in the window too.
-->
