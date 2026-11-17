---
layout: default
outline: 12
label: 'Writing a skill'
clicks: 2
---

# The description decides if it loads

<svg class="dg" viewBox="0 0 868 380">
  <g :class="{ 'ix-done': $clicks >= 1 }">
    <rect x="40" y="12" width="788" height="72" rx="8" class="ix-tag"/><rect x="40" y="12" width="4" height="72" class="ix-bar"/>
    <text x="64" y="38" class="dg-cap">VAGUE</text>
    <text x="64" y="68" class="dg-b" style="font-size:19px">"Helps with trips."</text>
    <text x="420" y="42" class="dg-cap">WHAT</text>
    <rect x="490" y="33" width="140" height="10" rx="5" style="fill:#dcdbe8"/>
    <text x="420" y="70" class="dg-cap">WHEN</text>
    <rect x="490" y="61" width="140" height="10" rx="5" style="fill:#dcdbe8"/>
  </g>
  <g v-click="1">
    <g :class="{ 'ix-done': $clicks >= 2 }">
      <rect x="40" y="98" width="788" height="72" rx="8" class="ix-tag"/><rect x="40" y="98" width="4" height="72" class="ix-bar"/>
      <text x="64" y="124" class="dg-cap" :class="{ 'dg-violet': $clicks === 1 }">TOO BROAD</text>
      <text x="64" y="154" class="dg-b" style="font-size:19px">"Use for any question about travel."</text>
      <text x="470" y="126" class="dg-note">also loads for</text>
      <text x="470" y="152" style="font-size:17px">"Is it warm in Lisbon in May?"</text>
    </g>
  </g>
  <g v-click="2">
    <rect x="40" y="184" width="788" height="142" rx="8" class="ix-tag"/><rect x="40" y="184" width="4" height="142" class="ix-bar"/>
    <text x="64" y="210" class="dg-cap dg-violet">BETTER</text>
    <text x="64" y="246" class="dg-cap">WHAT</text>
    <text x="150" y="246" style="font-size:17px">"Plans a trip from a trip request: flights, hotel, a plan for each day</text>
    <text x="150" y="270" style="font-size:17px">and the total cost.</text>
    <text x="64" y="304" class="dg-cap">WHEN</text>
    <text x="150" y="304" style="font-size:17px">Use when the traveller asks to plan or change a trip."</text>
  </g>
</svg>

<p class="sm-src">Anthropic, Skill authoring best practices, 2026</p>

<!--
When you write a skill, the description is the first line to get right. It is level 1: the only part of a skill that is always in the window, and the model reads it next to the description of every other skill. A vague description means the skill does not load, or loads for the wrong task. "Helps with trips" names no task and no moment.

[click] A description can also be too broad. "Use for any question about travel" loads for "Is it warm in Lisbon in May?" too, and that question needs none of the skill. Then the weather question pays for all of SKILL.md.

[click] The model provider's best-practices guide gives the rule: say what the skill does and when to use it. The description in the trip planner's SKILL.md does both. What: it plans a trip from a trip request, with flights, hotel, a plan for each day and the total cost. When: the traveller asks to plan or change a trip. It is the label on the drawer of the filing cabinet. Source: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices. Once the skill loads, every line of SKILL.md costs tokens too, so the body needs the same care as the description.
-->
