---
layout: default
outline: 5
label: 'What the agent sees'
clicks: 4
---

# The window has a fixed size

<svg class="dg" viewBox="0 0 868 380">
  <path v-if="$clicks < 1" d="M46 340 H240" class="dg-line g"/>
  <g class="dg-slab">
    <rect x="60" y="310" width="166" height="24" rx="5"/><text x="143" y="327" text-anchor="middle">instructions</text>
    <rect x="60" y="282" width="166" height="24" rx="5"/><text x="143" y="299" text-anchor="middle">tool list</text>
  </g>
  <g class="dg-slab-s">
    <rect x="60" y="256" width="166" height="22" rx="5"/><text x="143" y="272" text-anchor="middle">trip request</text>
    <rect x="60" y="234" width="166" height="18" rx="5"/><text x="143" y="248" text-anchor="middle" style="font-size:13px">search_flights</text>
    <rect x="60" y="194" width="166" height="36" rx="5"/><text x="143" y="217" text-anchor="middle">search result</text>
    <rect x="60" y="172" width="166" height="18" rx="5"/><text x="143" y="186" text-anchor="middle" style="font-size:13px">search_hotels</text>
    <rect x="60" y="102" width="166" height="66" rx="5"/><text x="143" y="140" text-anchor="middle">search result</text>
  </g>
  <g v-click="1">
    <rect x="46" y="30" width="194" height="310" rx="12" style="fill:none;stroke:#080635;stroke-width:2"/>
    <path v-if="$clicks === 1" d="M58 30 H228" style="stroke:#543edc;stroke-width:3;stroke-linecap:round"/>
    <text x="143" y="20" text-anchor="middle" class="dg-cap" :class="{ 'dg-violet': $clicks === 1 }">CONTEXT WINDOW</text>
    <path d="M240 30 H268" class="dg-line" :style="{ stroke: $clicks === 1 ? '#543edc' : '#080635' }"/>
    <text x="276" y="35" class="dg-b" :class="{ 'dg-violet': $clicks === 1 }">the limit</text>
  </g>
  <g v-click="2">
    <g :class="$clicks > 2 ? 'dg-slab-s' : 'dg-slab-v'">
      <rect x="400" y="70" width="58" height="34" rx="5"/><text x="429" y="92" text-anchor="middle">read</text>
      <rect x="464" y="70" width="52" height="34" rx="5"/><text x="490" y="92" text-anchor="middle">the</text>
      <rect x="522" y="70" width="62" height="34" rx="5"/><text x="553" y="92" text-anchor="middle">doc</text>
      <rect x="588" y="70" width="72" height="34" rx="5"/><text x="624" y="92" text-anchor="middle">ument</text>
      <rect x="664" y="70" width="68" height="34" rx="5"/><text x="698" y="92" text-anchor="middle">ation</text>
    </g>
    <text x="400" y="134" class="dg-b" style="font-size:17px" :style="{ fill: $clicks > 2 ? '#8a88a3' : '#080635' }">tokens: pieces of words</text>
  </g>
  <g v-click="3">
    <text x="400" y="224" class="dg-b" style="font-size:17px" :style="{ fill: $clicks > 3 ? '#8a88a3' : '#080635' }">1 page ≈ 1,000 tokens</text>
    <text x="400" y="262" :style="{ fill: $clicks > 3 ? '#8a88a3' : '#080635' }">200K tokens ≈ 200 pages</text>
    <text x="400" y="288" :style="{ fill: $clicks > 3 ? '#8a88a3' : '#080635' }">1M tokens ≈ 1,000 pages</text>
  </g>
  <g v-click="4">
    <path d="M256 102 h8 V334 h-8" class="dg-line v"/>
    <text x="276" y="318" class="dg-b dg-violet" style="font-size:17px">the budget</text>
    <text x="276" y="340" class="dg-note">everything counts</text>
  </g>
</svg>

<p class="sm-src">Anthropic, Claude documentation, glossary, 2026</p>

<!--
The model reads this pile at turn three: the instructions, the tool list, the trip request and two search results.

[click] The model can only read so much at once. That limit is the context window: everything the model reads at one turn has to fit in it. So the desk has a fixed size. When the pile reaches the top, something has to leave before the next turn, and the moves later in this chapter decide what.

[click] Its size is counted in tokens. A token is a piece of a word: a short word is one token, a long word is a few. Each model cuts words its own way.

[click] For a sense of scale, a page of text is very roughly a thousand tokens. A window of two hundred thousand tokens holds about two hundred pages, and a window of a million tokens about a thousand. The page count is our own rounding from a model provider's glossary, which gives about three and a half characters per token. Source: https://platform.claude.com/docs/en/about-claude/glossary.

[click] Everything counts against it: the instructions, the tool list, every call and every tool result. Because the window is limited, we call it a budget: everything you put in spends some of it. An agent spends that budget fast, because it reads far more than it writes.
-->
