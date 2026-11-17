---
layout: default
outline: 6
label: 'What the agent sees'
clicks: 3
---

# How much an agent reads

<svg class="dg" viewBox="0 0 868 380">
  <g v-click="1">
    <text x="20" y="124" class="dg-serif" style="font-size:80px" :style="{ fill: $clicks > 1 ? '#8a88a3' : '#080635' }">~50</text>
    <text x="24" y="164" class="dg-b" style="font-size:17px" :style="{ fill: $clicks > 1 ? '#8a88a3' : '#080635' }">tool calls per task</text>
  </g>
  <g v-click="2">
    <g style="fill:#efeef4;stroke:#b4b2c6;stroke-width:1">
      <rect v-for="i in 100" :key="i" :x="360 + ((i - 1) % 10) * 19" :y="30 + Math.floor((i - 1) / 10) * 19" width="14" height="14" rx="2"/>
    </g>
    <text x="450" y="242" text-anchor="middle" class="dg-b" style="font-size:17px">100 tokens read</text>
    <rect x="620" y="114" width="14" height="14" rx="2" style="fill:#543edc"/>
    <text x="627" y="156" text-anchor="middle" class="dg-b dg-violet" style="font-size:17px">1 token written</text>
    <text x="360" y="272" class="dg-note">another study: 54 to 560 tokens read per token written</text>
  </g>
  <g v-click="3">
    <text x="434" y="318" text-anchor="middle" class="dg-serif dg-violet" style="font-size:30px">A page put in early is read about 50 times.</text>
  </g>
</svg>

<p class="sm-src">Manus, Context engineering for AI agents, 2025 · Yuan et al., Agentic AI workload characteristics, 2026</p>

<!--
One production agent's team counted how much.

[click] A typical task takes about fifty tool calls, so about fifty rounds of the loop.

[click] For every token the agent writes, it reads about a hundred. That follows from the pile: at every turn the model rereads everything, so fifty rounds of the loop means reading the pile fifty times. These are one product's averages. Source: https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus. An independent measurement of a coding agent on public benchmarks found the same shape: twelve to sixty-two turns per task, and from about fifty to more than five hundred tokens read for each token written. Source: https://arxiv.org/abs/2605.26297.

[click] So an agent spends most of its work reading. A page you put in early is reread on every round of the loop, about fifty times. What you put in the window decides most of what the agent reads.
-->
