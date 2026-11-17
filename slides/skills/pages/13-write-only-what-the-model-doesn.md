---
layout: default
outline: 13
label: 'Writing a skill'
clicks: 2
---

# Write only what the model doesn't know

<svg class="dg" viewBox="0 0 868 380">
  <text x="434" y="300" text-anchor="middle" class="dg-serif" style="font-size:24px" :style="{ fill: $clicks === 0 ? '#543edc' : '#8a88a3', transition: 'fill 0.4s' }">“The context window is a public good.”</text>
  <g v-click="1">
    <g :class="{ 'ix-done': $clicks > 1 }">
      <text x="20" y="40" class="dg-cap">VERBOSE</text>
      <text x="20" y="84" style="font-size:17px">An itinerary is a plan for a trip. It usually</text>
      <text x="20" y="110" style="font-size:17px">lists the flights, then the hotel …</text>
    </g>
    <rect x="20" y="140" width="375" height="22" rx="5" :style="{ fill: $clicks > 1 ? '#b4b2c6' : '#080635', transition: 'fill 0.4s' }"/>
  </g>
  <g v-click="2">
    <path d="M434 20 V200" class="dg-line g dash"/>
    <text x="476" y="40" class="dg-cap dg-violet">CONCISE</text>
    <text x="476" y="84" style="font-size:17px">Format: a table per day,</text>
    <text x="476" y="110" style="font-size:17px">the total at the bottom.</text>
    <rect x="476" y="140" width="125" height="22" rx="5" style="fill:#543edc"/>
    <text x="434" y="230" text-anchor="middle" class="dg-note">tokens</text>
  </g>
</svg>

<p class="sm-src">Anthropic, Skill authoring best practices, 2026</p>

<!--
For each paragraph of a skill, ask whether the model needs it and whether it is worth its tokens. The model already knows what an itinerary is, so the skill only needs to give it your format. A loaded skill shares the window with everything else, and the guide says: "The context window is a public good."

[click] Here is a verbose line. It explains what an itinerary is, then the flights, then the hotel. The model knew all of that.

[click] Here is the concise one, the format line the traveller typed into the first trip request: a table per day, the total at the bottom. It says only the one thing the model can't know: your format. The bars have the ratio of the guide's own pair of texts: about a hundred and fifty tokens for the verbose one, about fifty for the concise one. Source: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices. To find out what the model is missing, test the skill in a window that holds only the skill.
-->
