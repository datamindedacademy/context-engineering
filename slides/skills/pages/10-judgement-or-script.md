---
layout: default
outline: 10
label: 'Scripts'
clicks: 3
---

# Judgement or script

<svg class="dg" viewBox="0 0 868 380">
  <defs>
    <marker id="arr-sk10" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
    <marker id="arrv-sk10" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
    <marker id="arrg-sk10" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#b4b2c6"/></marker>
  </defs>
  <path d="M434 20 V356" class="dg-line g dash"/>
  <g v-click="1">
    <g :class="{ 'ix-done': $clicks > 1 }">
      <text x="20" y="40" class="dg-cap">PROCEDURE IN SKILL.MD</text>
      <text x="20" y="66" class="dg-b" style="font-size:17px">depends on context</text>
      <text x="20" y="306" class="dg-note">planning: which area fits 'walks a lot',</text>
      <text x="20" y="326" class="dg-note">which hotel of the shortlist</text>
    </g>
    <circle cx="34" cy="190" r="7" :fill="$clicks > 1 ? '#b4b2c6' : '#080635'"/>
    <path d="M44 190 H88" class="dg-line" :class="{ g: $clicks > 1 }" :marker-end="$clicks > 1 ? 'url(#arrg-sk10)' : 'url(#arr-sk10)'"/>
    <IxGlyph kind="agent" :tone="$clicks > 1 ? 'grey' : 'navy'" :x="130" :y="190" :s="2.2" />
    <path d="M164 190 C 234 190, 264 265, 350 265" class="dg-line g" marker-end="url(#arrg-sk10)"/>
    <path d="M164 190 H350" class="dg-line g" marker-end="url(#arrg-sk10)"/>
    <path d="M164 190 C 234 190, 264 115, 350 115" class="dg-line" :class="$clicks === 1 ? 'v' : 'g'" style="stroke-width:3" :marker-end="$clicks === 1 ? 'url(#arrv-sk10)' : 'url(#arrg-sk10)'"/>
    <circle cx="374" cy="115" r="12" :fill="$clicks === 1 ? '#543edc' : '#b4b2c6'"/>
    <circle cx="374" cy="190" r="12" style="fill:none;stroke:#b4b2c6;stroke-width:2"/>
    <circle cx="374" cy="265" r="12" style="fill:none;stroke:#b4b2c6;stroke-width:2"/>
  </g>
  <g v-click="2">
    <text x="476" y="40" :class="$clicks === 2 ? 'dg-cap dg-violet' : 'dg-cap'">CODE IN SCRIPTS/</text>
    <text x="476" y="66" class="dg-b" style="font-size:17px">the same every time</text>
    <text x="476" y="180" class="dg-note">add up the costs, compare with the 1,500 euro</text>
    <circle cx="490" cy="210" r="7" fill="#080635"/>
    <path d="M500 210 H580" class="dg-line" marker-end="url(#arr-sk10)"/>
    <g class="dg-slab"><rect x="586" y="188" width="144" height="44" rx="8"/><text x="658" y="215" text-anchor="middle">budget_check.py</text></g>
    <path d="M730 210 H790" class="dg-line" marker-end="url(#arr-sk10)"/>
    <rect x="798" y="196" width="28" height="28" rx="6" fill="#080635"/>
    <text x="812" y="250" text-anchor="middle" class="dg-note">total</text>
  </g>
  <g v-click="3">
    <path d="M812 192 V108 Q812 96 800 96 H142 Q130 96 130 108 V160" class="dg-line v" marker-end="url(#arrv-sk10)"/>
    <text x="476" y="124" class="dg-b dg-violet">over the 1,500 euro:</text>
    <text x="476" y="144" class="dg-b dg-violet">pick another hotel, run again</text>
  </g>
</svg>

<p class="sm-src">Anthropic, Skill authoring best practices, 2026</p>

<!--
So the steps of a skill split into two kinds.

[click] Some steps depend on context: the area that fits a traveller who walks a lot, or the hotel to pick from the shortlist. Those stay in SKILL.md, in words, for the model to judge.

[click] Other steps must give the same result every time: add up the costs and compare them with the 1,500 euro. Those go in a script, code in the scripts folder. A script is the calculator next to the desk.

[click] A script can also check the work. The model provider's best-practices guide says: "Run validator, fix errors, repeat." For the trip planner: the script says the itinerary is over the 1,500 euro, the agent picks another hotel and runs the script again. Source: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices. budget_check.py does both: it adds up the costs and checks them against the 1,500 euro.
-->
