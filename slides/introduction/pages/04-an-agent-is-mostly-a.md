---
layout: default
outline: 4
label: 'What the agent sees'
clicks: 3
---

# How much an agent reads

<svg class="dg" viewBox="0 0 868 380">
  <text x="20" y="24" class="dg-note">one production agent, 2025</text>
  <g v-click="1">
    <text x="20" y="150" class="dg-serif" style="font-size:80px" :style="{ fill: $clicks > 1 ? '#8a88a3' : '#080635' }">~50</text>
    <text x="24" y="190" class="dg-b" style="font-size:17px" :style="{ fill: $clicks > 1 ? '#8a88a3' : '#080635' }">tool calls per task</text>
  </g>
  <g v-click="2">
    <g style="fill:#efeef4;stroke:#b4b2c6;stroke-width:1">
      <rect v-for="i in 100" :key="i" :x="360 + ((i - 1) % 10) * 19" :y="56 + Math.floor((i - 1) / 10) * 19" width="14" height="14" rx="2"/>
    </g>
    <text x="450" y="268" text-anchor="middle" class="dg-b" style="font-size:17px">100 tokens read</text>
    <rect x="620" y="140" width="14" height="14" rx="2" style="fill:#543edc"/>
    <text x="627" y="182" text-anchor="middle" class="dg-b dg-violet" style="font-size:17px">1 token written</text>
    <text x="360" y="300" class="dg-note">independent measurement: 50 to 560 : 1</text>
  </g>
  <g v-click="3">
    <text x="434" y="344" text-anchor="middle" class="dg-serif dg-violet" style="font-size:30px">An agent is mostly a reader.</text>
  </g>
</svg>

<!--
Some real numbers, from the team behind one production agent.

[click] A typical task takes about fifty tool calls. Fifty trips round the loop.

[click] And for every token the agent writes, it reads about a hundred. That follows from what we just saw: every turn it rereads the whole pile, so fifty trips round the loop means reading the pile fifty times. These are one product's averages, not a law. An independent measurement of a coding agent on public benchmarks found the same shape: twelve to sixty-two turns per task, and anywhere from fifty to several hundred tokens read for each token written.

[click] So an agent is mostly a reader. And a page you put in early isn't read once: it is reread on every trip round the loop, fifty times. That is why what goes on the desk is the thing to get right.
-->
