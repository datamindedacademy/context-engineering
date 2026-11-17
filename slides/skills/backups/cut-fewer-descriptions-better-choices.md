---
layout: default
outline: 6
label: 'How a skill loads'
clicks: 1
---

# Fewer descriptions, better choices

<svg class="dg" viewBox="0 0 868 380">
  <defs>
    <marker id="arrg-s06" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#b4b2c6"/></marker>
  </defs>
  <g class="dg-slab-s"><rect x="40" y="20" width="196" height="340" rx="10"/></g>
  <text x="138" y="46" text-anchor="middle" class="dg-b" style="fill:#8a88a3">tool list</text>
  <g v-for="r in 13" :key="r">
    <rect v-for="c in 3" :key="c" :x="56 + (c - 1) * 56" :y="40 + r * 23" width="50" height="16" rx="3" style="fill:#fff;stroke:#dcdbe8;stroke-width:1"/>
  </g>
  <rect x="112" y="201" width="50" height="16" rx="3" style="fill:#efeef4;stroke:#8a88a3;stroke-width:1.5"/>
  <path d="M164 209 C 200 209, 220 250, 280 250" class="dg-line g"/>
  <text x="288" y="255" class="dg-b" style="fill:#8a88a3">the right one</text>
  <text x="290" y="40" class="dg-note">tool-selection experiment, 2025 · right tool picked</text>
  <text x="290" y="170" class="dg-serif" style="font-size:60px;fill:#8a88a3">14%</text>
  <text x="290" y="200" class="dg-b" style="fill:#8a88a3">all tools in front of it</text>
  <path d="M240 96 H580" class="dg-line g" marker-end="url(#arrg-s06)"/>
  <text x="410" y="86" text-anchor="middle" class="dg-note">a search picks one</text>
  <rect x="590" y="80" width="100" height="32" rx="5" style="fill:#efeef4;stroke:#b4b2c6;stroke-width:2"/>
  <text x="590" y="170" class="dg-serif" style="font-size:60px;fill:#8a88a3">43%</text>
  <text x="590" y="200" class="dg-b" style="fill:#8a88a3">only that one tool</text>
  <g v-click="1">
    <text x="290" y="298" class="dg-cap dg-violet">SKILL DESCRIPTIONS</text>
    <text x="290" y="322" class="dg-b">are read the same way, at every step</text>
    <text x="290" y="360" class="dg-serif dg-violet">Only what the choice needs.</text>
  </g>
</svg>

<!--
Why keep the body of SKILL.md out of the window until a task needs it? Because extra descriptions in the window cost quality, even when they fit.

The study is RAG-MCP. With all tool descriptions in the prompt, the model chose the right tool 13.6% of the time. With only the relevant descriptions, 43.1%: three times as often, with about half the prompt tokens. A second paper gives a clear case on a small model: the same request failed with 46 tools and succeeded with 19, and both sets fit in its 16K window. The window was not full. The extra descriptions were noise. This is the "wrong tool" failure from the Introduction.

[click] Skill descriptions work like tool descriptions: the agent reads all of them at every step to choose one. So the same rule applies: put in the window only what the choice needs, and load the rest when the task needs it. Anthropic's test for tools: if a human engineer cannot say which tool to use in a situation, the model cannot either. Manus keeps about 20 core tools. The MCP chapter returns to tools.

Chart: the picture of "More tools, worse choices" from the Introduction, in grey, with the two values of Table 1 of the paper.

Sources:
Gan and Sun, "RAG-MCP", 2025: https://arxiv.org/abs/2505.03275
Paramanayakam et al., "Less is More", DATE 2025: https://arxiv.org/abs/2411.15399
https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents

Bridge: "Load only what the task needs. For skills, that idea has a name: progressive disclosure."
-->
