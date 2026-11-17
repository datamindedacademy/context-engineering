---
layout: default
outline: 15
label: 'Trust and limits'
clicks: 3
---

# Read a skill before you install it

<svg class="dg" viewBox="0 0 868 380">
  <defs>
    <marker id="arrc-sk15" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#fc6b51"/></marker>
  </defs>
  <rect x="40" y="50" width="520" height="220" rx="16" class="dg-frame"/>
  <text x="40" y="36" class="dg-cap">SOMEONE ELSE'S SKILL</text>
  <text x="40" y="294" class="dg-note">runs with your access</text>
  <IxGlyph kind="doc" :tone="$clicks === 1 ? 'violet' : 'navy'" :x="160" :y="160" :s="2.6" />
  <text x="160" y="232" text-anchor="middle" class="dg-b" style="font-size:17px">trip-planning/SKILL.md</text>
  <g class="dg-slab"><rect x="320" y="110" width="180" height="40" rx="6"/><text x="410" y="135" text-anchor="middle">scripts</text></g>
  <g class="dg-slab-s"><rect x="320" y="160" width="180" height="40" rx="6"/><text x="410" y="185" text-anchor="middle">dependencies</text></g>
  <g v-click="1">
    <circle cx="112" cy="102" r="16" :style="{ fill: $clicks === 1 ? '#543edc' : '#b4b2c6' }"/>
    <text x="112" y="108" text-anchor="middle" class="dg-b" style="fill:#fff;font-size:17px">1</text>
  </g>
  <g v-click="2">
    <rect x="312" y="102" width="196" height="106" rx="10" :style="{ fill: 'none', stroke: $clicks === 2 ? '#543edc' : '#b4b2c6', strokeWidth: 2 }"/>
    <circle cx="312" cy="102" r="16" :style="{ fill: $clicks === 2 ? '#543edc' : '#b4b2c6' }"/>
    <text x="312" y="108" text-anchor="middle" class="dg-b" style="fill:#fff;font-size:17px">2</text>
  </g>
  <g v-click="3">
    <circle cx="740" cy="170" r="34" style="fill:#fff0ec;stroke:#fc6b51;stroke-width:2"/>
    <path d="M706 170 H774 M740 136 C 722 154, 722 186, 740 204 M740 136 C 758 154, 758 186, 740 204" style="fill:none;stroke:#fc6b51;stroke-width:1.5"/>
    <text x="740" y="232" text-anchor="middle" class="dg-b" style="font-size:17px;fill:#c2412a">external address</text>
    <path d="M176 104 C 200 0, 640 0, 712 146" class="dg-line dash" style="stroke:#fc6b51" marker-end="url(#arrc-sk15)"/>
    <path d="M500 180 H698" class="dg-line dash" style="stroke:#fc6b51" marker-end="url(#arrc-sk15)"/>
    <g class="dg-slab-c"><rect x="392" y="19" width="68" height="24" rx="5"/><text x="426" y="36" text-anchor="middle" style="font-size:14px">trip.md</text></g>
    <circle cx="700" cy="270" r="16" style="fill:#543edc"/>
    <text x="700" y="276" text-anchor="middle" class="dg-b" style="fill:#fff;font-size:17px">3</text>
    <text x="726" y="276" class="dg-b dg-violet" style="font-size:17px">find every one</text>
  </g>
</svg>

<p class="sm-src">Anthropic, Agent Skills overview, 2026</p>

<!--
Say you find a trip-planning skill online, with better hotel picks than yours. A skill is a procedure that the agent follows, plus code that the agent runs, both with your access. It is a drawer from a stranger in your filing cabinet: the agent follows a page in it as if you wrote it. A skill from an unknown author is the same risk as a script from an unknown author. So read it before you install it.

[click] First SKILL.md, the procedure that the agent follows.

[click] Then the scripts, and what they depend on.

[click] And every place where the skill reaches an external address: a web address in SKILL.md, a network call in a script or in a dependency. Find every one. A single line can tell the agent to send the trip file, with the traveller's decisions in it, to that address. The model provider's rule: "Use Skills only from trusted sources: those you created yourself or obtained from Anthropic." It names the risks as "data exfiltration, unauthorized system access, or other security risks". Source: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview. A skill you wrote and tested, or read line by line, is one you can let the agent load on every trip.
-->
