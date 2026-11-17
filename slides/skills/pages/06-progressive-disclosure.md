---
layout: default
outline: 6
label: 'How a skill loads'
clicks: 3
---

# Progressive disclosure

<svg class="dg" viewBox="0 0 868 380">
  <defs>
    <marker id="arrv-sk06" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
    <marker id="arrg-sk06" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#b4b2c6"/></marker>
  </defs>
  <text x="20" y="74" class="dg-cap">ON DISK · TRIP-PLANNING/</text>
  <IxGlyph kind="doc" :tone="$clicks === 2 ? 'violet' : 'navy'" :x="40" :y="132" :s="1.3" />
  <text x="62" y="137" class="dg-b">itinerary-format.md</text>
  <IxGlyph kind="doc" :tone="$clicks === 1 ? 'violet' : 'navy'" :x="40" :y="181" :s="1.3" />
  <text x="62" y="186" class="dg-b">SKILL.md</text>
  <IxGlyph kind="doc" :tone="$clicks >= 3 ? 'grey' : 'navy'" :x="40" :y="232" :s="1.3" />
  <text x="62" y="237" class="dg-b" :style="{ fill: $clicks >= 3 ? '#8a88a3' : '#080635', transition: 'fill 0.4s' }">multi-city.md</text>
  <IxGlyph kind="doc" :tone="$clicks >= 3 ? 'grey' : 'navy'" :x="40" :y="276" :s="1.3" />
  <text x="62" y="281" class="dg-b" :style="{ fill: $clicks >= 3 ? '#8a88a3' : '#080635', transition: 'fill 0.4s' }">children.md</text>
  <rect x="28" y="310" width="28" height="24" rx="4" style="fill:#fff;stroke:#b4b2c6;stroke-width:2"/>
  <path d="M35 318 L40 322 L35 326 M44 327 H50" style="fill:none;stroke:#b4b2c6;stroke-width:1.6;stroke-linecap:round"/>
  <text x="62" y="327" class="dg-b" style="fill:#8a88a3">scripts/budget_check.py</text>
  <text x="440" y="30" text-anchor="middle" class="dg-cap">CONTEXT WINDOW</text>
  <rect x="350" y="40" width="180" height="300" rx="12" class="dg-window"/>
  <g class="dg-slab"><rect x="362" y="302" width="156" height="26" rx="5"/><text x="440" y="320" text-anchor="middle" style="font-size:14px">instructions</text><rect x="362" y="278" width="156" height="20" rx="5"/><text x="440" y="292" text-anchor="middle" style="font-size:13px">preferences</text></g>
  <g :class="$clicks === 0 ? 'dg-slab-v' : 'dg-slab'"><rect x="362" y="254" width="156" height="20" rx="5"/><text x="440" y="268" text-anchor="middle" style="font-size:13px">skill description</text></g>
  <g class="dg-slab"><rect x="362" y="230" width="156" height="20" rx="5"/><text x="440" y="244" text-anchor="middle" style="font-size:13px">tool list</text></g>
  <g class="dg-slab-s"><rect x="362" y="206" width="156" height="20" rx="5"/><text x="440" y="220" text-anchor="middle" style="font-size:13px">trip request</text></g>
  <text x="554" y="268" :class="$clicks === 0 ? 'dg-cap dg-violet' : 'dg-cap'">LEVEL 1</text>
  <text x="630" y="268" class="dg-note">always, about 100 tokens per skill</text>
  <g v-click="1">
    <path d="M140 181 H342" :class="$clicks === 1 ? 'dg-line v' : 'dg-line g'" :marker-end="$clicks === 1 ? 'url(#arrv-sk06)' : 'url(#arrg-sk06)'"/>
    <g :class="$clicks === 1 ? 'dg-slab-v' : 'dg-slab-s'"><rect x="362" y="160" width="156" height="42" rx="5"/><text x="440" y="186" text-anchor="middle">SKILL.md</text></g>
    <text x="554" y="178" :class="$clicks === 1 ? 'dg-cap dg-violet' : 'dg-cap'">LEVEL 2</text>
    <text x="630" y="178" class="dg-note">the trip request matches</text>
    <text x="630" y="198" class="dg-note">under 5,000 tokens</text>
  </g>
  <g v-click="2">
    <path d="M222 132 H342" :class="$clicks === 2 ? 'dg-line v' : 'dg-line g'" :marker-end="$clicks === 2 ? 'url(#arrv-sk06)' : 'url(#arrg-sk06)'"/>
    <g :class="$clicks === 2 ? 'dg-slab-v' : 'dg-slab-s'"><rect x="362" y="114" width="156" height="40" rx="5"/><text x="440" y="139" text-anchor="middle" style="font-size:14px">itinerary-format.md</text></g>
    <text x="554" y="130" :class="$clicks === 2 ? 'dg-cap dg-violet' : 'dg-cap'">LEVEL 3</text>
    <text x="630" y="130" class="dg-note">loaded only when</text>
    <text x="630" y="150" class="dg-note">SKILL.md points to it</text>
  </g>
  <g v-click="3">
    <path d="M178 222 h8 V290 h-8" class="dg-line v"/>
    <text x="198" y="252" class="dg-b dg-violet">never loaded</text>
    <text x="198" y="272" class="dg-note">one city, no children</text>
  </g>
</svg>

<p class="sm-src">Anthropic, Agent Skills overview, 2026</p>

<!--
Follow the Lisbon trip request through the window, and watch when the agent opens the skill. A skill loads in steps, and the name for that is progressive disclosure: show a short summary first, and the detail only when it is needed. Level 1 is the description. It is always in the window, about a hundred tokens per skill by the model provider's count. An agent can have many skills, and the more descriptions the model reads at every step, the worse it chooses between them, so each one stays short. In the filing cabinet, level 1 is the label on the drawer.

[click] Level 2. The model reads the description and decides that this trip request fits it. So the agent reads SKILL.md. The model provider says: under five thousand tokens. You open the drawer and take out the main folder.

[click] Level 3. SKILL.md points to the itinerary format, so the agent reads that file too. A file of the skill is loaded only when SKILL.md points to it and the trip needs it. It is an extra page that you take out of the drawer because the folder tells you to.

[click] The multi-city file and the children file did not load. This is one city, and no children are named. Only level 1 is a fixed cost; the trip that needs the rest pays for it. The numbers are the model provider's: "~100 tokens per Skill", "Under 5k tokens", "None until accessed". Sources: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview and https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills. The drawing leaves out how a file gets from disk into the window. The model provider's own figure shows that step for levels 2 and 3, in a real conversation.
-->
