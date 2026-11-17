---
layout: default
outline: 11
label: 'Why not everything'
clicks: 2
---

# Almost right is the worst noise

<svg class="dg" viewBox="0 0 868 380">
  <g v-click="2">
    <g v-for="p in [{ x: 614, y: 124, l: 74, w: 66 }, { x: 560, y: 112, l: 50, w: 56 }, { x: 506, y: 136, l: 98, w: 60 }]" :key="p.x">
      <rect :x="p.x" :y="p.y" width="96" height="128" rx="6" style="fill:#fff;stroke:#080635;stroke-width:2"/>
      <rect v-for="(w, i) in [64, 56, 66, 60]" :key="i" :x="p.x + 16" :y="p.y + 26 + i * 24" :width="w" height="5" rx="2.5" style="fill:#cfd0e3"/>
      <rect :x="p.x + 16" :y="p.y + p.l" :width="p.w" height="6" rx="3" style="fill:#b9b0f3"/>
    </g>
    <text x="608" y="300" text-anchor="middle" class="dg-b dg-violet" style="font-size:17px">almost right</text>
    <text x="608" y="320" text-anchor="middle" class="dg-note">same subject, no answer</text>
  </g>
  <rect x="386" y="140" width="96" height="128" rx="6" style="fill:#fff;stroke:#080635;stroke-width:2"/>
  <rect v-for="(w, i) in [64, 56, 66, 60]" :key="i" x="402" :y="166 + i * 24" :width="w" height="5" rx="2.5" style="fill:#cfd0e3"/>
  <rect x="402" y="213" width="66" height="7" rx="3.5" style="fill:#543edc"/>
  <text x="434" y="128" text-anchor="middle" class="dg-b" :style="{ fill: $clicks > 0 ? '#8a88a3' : '#543edc' }">the answer</text>
  <g v-click="1">
    <g style="fill:#fff;stroke:#b4b2c6;stroke-width:1.5">
      <rect x="40" y="70" width="80" height="104" rx="6" transform="rotate(-8 80 122)"/>
      <rect x="120" y="170" width="80" height="104" rx="6" transform="rotate(6 160 222)"/>
      <rect x="180" y="40" width="80" height="104" rx="6" transform="rotate(7 220 92)"/>
      <rect x="252" y="160" width="80" height="104" rx="6" transform="rotate(-6 292 212)"/>
    </g>
    <g style="fill:#e4e3ec">
      <g transform="rotate(-8 80 122)"><rect x="54" y="132" width="10" height="28"/><rect x="70" y="116" width="10" height="44"/><rect x="86" y="140" width="10" height="20"/><circle cx="80" cy="96" r="12"/></g>
      <g transform="rotate(6 160 222)"><rect x="134" y="190" width="20" height="20" rx="3"/><rect x="164" y="190" width="20" height="20" rx="3"/><rect x="134" y="220" width="20" height="20" rx="3"/><rect x="164" y="220" width="20" height="20" rx="3"/></g>
      <g transform="rotate(7 220 92)"><rect x="194" y="60" width="24" height="5" rx="2.5"/><rect x="194" y="74" width="52" height="5" rx="2.5"/><rect x="194" y="88" width="18" height="5" rx="2.5"/><rect x="194" y="102" width="40" height="5" rx="2.5"/><rect x="194" y="116" width="28" height="5" rx="2.5"/></g>
      <g transform="rotate(-6 292 212)"><circle cx="292" cy="198" r="22"/><rect x="268" y="234" width="48" height="5" rx="2.5"/></g>
    </g>
    <text x="40" y="320" class="dg-b" style="font-size:17px" :style="{ fill: $clicks > 1 ? '#8a88a3' : '#080635' }">unrelated</text>
    <text x="40" y="340" class="dg-note">easy to ignore</text>
  </g>
</svg>

<!--
Not all extra pages are equal. Here is the one page that holds the answer.

[click] Add text that has nothing to do with the question, and it does little harm. In one study, adding random documents even made the answers better.

[click] Add text that is almost right, and it does harm: a passage on the same subject that does not hold the answer. Two memos on the same subject on the desk, only one of which answers your question: that is what trips the model up. In that same study, of answers built on search results, it was exactly these passages, the ones that scored high in the search but did not hold the answer, that made the model's answers worse. Another study found that even a single one lowers the score. In the agent's pile, those are the search results and files that look relevant and aren't. The closer a page looks, the more it misleads, and the more we put in, the more near misses come along. The third place you see it is a part of the pile we add without even noticing.
-->
