---
layout: default
outline: 11
label: 'Scripts'
clicks: 4
---

# The budget check

<svg class="dg" viewBox="0 0 868 380">
  <defs>
    <marker id="arr-sk11" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
    <marker id="arrv-sk11" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
    <marker id="arrg-sk11" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#b4b2c6"/></marker>
  </defs>
  <IxGlyph kind="doc" :x="36" :y="100" :s="1.4" />
  <text x="36" y="142" text-anchor="middle" class="dg-b" style="font-size:14px">trip.md</text>
  <path d="M58 106 H90" class="dg-line" marker-end="url(#arr-sk11)"/>
  <g class="dg-slab"><rect x="96" y="88" width="130" height="36" rx="6"/><text x="161" y="111" text-anchor="middle" style="font-size:14px">budget_check.py</text></g>
  <text x="376" y="30" text-anchor="middle" class="dg-cap">CONTEXT WINDOW</text>
  <rect x="286" y="40" width="180" height="300" rx="12" class="dg-window"/>
  <g class="dg-slab-s">
    <rect x="298" y="302" width="156" height="26" rx="5"/><text x="376" y="320" text-anchor="middle" style="font-size:14px">instructions</text>
    <rect x="298" y="278" width="156" height="20" rx="5"/><text x="376" y="293" text-anchor="middle" style="font-size:14px">preferences</text>
    <rect x="298" y="254" width="156" height="20" rx="5"/><text x="376" y="269" text-anchor="middle" style="font-size:14px">skill description</text>
    <rect x="298" y="230" width="156" height="20" rx="5"/><text x="376" y="245" text-anchor="middle" style="font-size:14px">tool list</text>
    <rect x="298" y="206" width="156" height="20" rx="5"/><text x="376" y="221" text-anchor="middle" style="font-size:14px">trip request</text>
    <rect x="298" y="162" width="156" height="40" rx="5"/><text x="376" y="187" text-anchor="middle" style="font-size:14px">SKILL.md</text>
    <rect x="298" y="122" width="156" height="36" rx="5"/><text x="376" y="145" text-anchor="middle" style="font-size:14px">itinerary-format.md</text>
  </g>
  <g v-click="1">
    <path d="M284 190 H180 Q161 190 161 172 V130" :class="$clicks === 1 ? 'dg-line' : 'dg-line g'" :marker-end="$clicks === 1 ? 'url(#arr-sk11)' : 'url(#arrg-sk11)'"/>
    <text x="60" y="216" class="dg-b" :style="{ fill: $clicks === 1 ? '#543edc' : '#8a88a3', transition: 'fill 0.4s' }">run scripts/budget_check.py</text>
    <text x="60" y="238" class="dg-note">a tool that runs code</text>
  </g>
  <g v-click="2">
    <rect x="2" y="60" width="234" height="94" rx="12" class="dg-frame"/>
    <text x="2" y="46" :class="$clicks === 2 ? 'dg-cap dg-violet' : 'dg-cap'">STAYS OUTSIDE</text>
    <text x="142" y="46" class="dg-note">0 tokens</text>
  </g>
  <g v-click="3">
    <path d="M228 108 H294" :class="$clicks === 3 ? 'dg-line v' : 'dg-line g'" :marker-end="$clicks === 3 ? 'url(#arrv-sk11)' : 'url(#arrg-sk11)'"/>
    <g :class="$clicks === 3 ? 'dg-slab-v' : 'dg-slab-s'"><rect x="298" y="98" width="156" height="20" rx="5"/></g>
    <path d="M460 108 H474" class="dg-line g"/>
    <text x="482" y="104" class="dg-b" :style="{ fill: $clicks === 3 ? '#543edc' : '#8a88a3' }">total, and the gap</text>
    <text x="482" y="124" class="dg-b" :style="{ fill: $clicks === 3 ? '#543edc' : '#8a88a3' }">to the 1,500 euro</text>
    <text x="482" y="146" class="dg-note">a few tokens</text>
  </g>
  <g v-click="4">
    <g transform="translate(644 50) scale(0.8)">
      <rect x="0" y="0" width="280" height="300" rx="10" class="ix-card"/>
      <g class="ix-done">
        <text x="22" y="30" class="dg-cap">ITINERARY</text>
        <text x="22" y="66">flights</text><text x="22" y="98">hotel</text><text x="22" y="130">day 1</text>
        <text x="22" y="162">day 2</text><text x="22" y="194">day 3</text><text x="22" y="226">day 4</text>
      </g>
      <g class="dg-line g"><path d="M114 62 H174"/><path d="M114 94 H204"/><path d="M114 126 H146"/><path d="M114 158 H138"/><path d="M114 190 H154"/><path d="M114 222 H134"/></g>
      <path d="M22 250 H258" class="dg-line g"/>
      <text x="22" y="280" class="dg-b dg-violet">total cost</text>
      <text x="114" y="280" class="dg-b dg-violet">added up in code</text>
    </g>
    <text x="644" y="322" class="dg-b dg-violet">from the budget check</text>
  </g>
</svg>

<p class="sm-src">Anthropic, Equipping agents for the real world with Agent Skills, 2025</p>

<!--
In this chapter that script is called the budget check. Careful with the words: the budget check checks the 1,500 euro; the budget is still the context window. The costs are in the trip file, and so is the 1,500 euro. The script reads both from trip.md.

[click] The trip planner has a tool that runs code, the same kind of tool as the agent in the published figure. The agent calls it the way it calls a search, and asks it to run scripts/budget_check.py.

[click] The script and the costs stay outside the window. The model never reads the script, and it never adds anything up. The model provider's skills article says the agent can run a script without loading the script or its input into the context. And it says: "sorting a list via token generation is far more expensive than simply running a sorting algorithm." Source: https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills.

[click] What comes back is short: the total, and the gap to the 1,500 euro. A few tokens. The calculator does the sum; the model reads only the display.

[click] The itinerary takes its total cost from the budget check, added up in code. The planning skill now has its steps, its files and its script. None of it runs unless the skill loads, and the description decides that.
-->
