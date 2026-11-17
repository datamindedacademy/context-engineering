---
layout: default
outline: 14
label: 'Writing a skill'
clicks: 2
---

# A fresh agent tests the skill

<svg class="dg" viewBox="0 0 868 380">
  <defs>
    <marker id="arr-sk14" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <IxGlyph kind="agent" :x="205" :y="30" :s="1.6" />
  <rect x="110" y="60" width="190" height="250" rx="12" class="dg-window"/>
  <g class="dg-slab"><rect x="122" y="268" width="166" height="30" rx="5"/><text x="205" y="288" text-anchor="middle">instructions</text><rect x="122" y="214" width="166" height="48" rx="5"/><text x="205" y="234" text-anchor="middle" style="font-size:14px">a skill for</text><text x="205" y="252" text-anchor="middle" style="font-size:14px">writing skills</text></g>
  <g class="dg-slab-s"><rect x="122" y="88" width="166" height="120" rx="5"/><text x="205" y="145" text-anchor="middle">the whole</text><text x="205" y="165" text-anchor="middle">conversation</text></g>
  <text x="205" y="334" text-anchor="middle" class="dg-cap">AGENT X</text>
  <g v-click="1">
    <path d="M300 120 H554" class="dg-line" marker-end="url(#arr-sk14)"/>
    <text x="427" y="96" text-anchor="middle">the draft skill</text>
    <text x="427" y="112" text-anchor="middle" class="dg-note">and one test prompt</text>
    <IxGlyph kind="agent" :x="663" :y="30" :s="1.6" />
    <rect x="568" y="60" width="190" height="250" rx="12" class="dg-window"/>
    <g class="dg-slab"><rect x="580" y="268" width="166" height="30" rx="5"/><text x="663" y="288" text-anchor="middle">instructions</text></g>
    <g class="dg-slab-v"><rect x="580" y="218" width="166" height="44" rx="5"/><text x="663" y="236" text-anchor="middle" style="font-size:14px">draft skill:</text><text x="663" y="254" text-anchor="middle" style="font-size:14px">trip-planning</text><rect x="580" y="168" width="166" height="44" rx="5"/><text x="663" y="186" text-anchor="middle" style="font-size:14px">test prompt: the</text><text x="663" y="204" text-anchor="middle" style="font-size:14px">Lisbon trip request</text></g>
    <text x="663" y="334" text-anchor="middle" class="dg-cap">AGENT Y · ITS OWN WINDOW</text>
  </g>
  <g v-click="2">
    <text x="434" y="212" text-anchor="middle" class="dg-serif dg-violet" style="font-size:22px">Agent Y has only</text>
    <text x="434" y="240" text-anchor="middle" class="dg-serif dg-violet" style="font-size:22px">what is written</text>
  </g>
</svg>

<p class="sm-src">Anthropic, skill-creator · Skill authoring best practices, 2026</p>

<!--
The agent that wrote the skill knows what you meant, so the test needs a second one. Agent X is the trip planner itself, in the conversation where you planned a trip and corrected it along the way. With a skill for writing skills from the model provider, skill-creator, it drafts the skill with you: the name, the description and the procedure of trip-planning, from your steps and corrections.

[click] Then Agent X starts a second agent, Agent Y, with its own window: only the draft skill and one test prompt, the Lisbon trip request. It is a second desk in another room; the next chapter calls it a subagent. skill-creator says: "Create a few test prompts and run claude-with-access-to-the-skill on them."

[click] Agent Y has only what is written, so every gap in the skill shows up in its itinerary. skill-creator runs this as a loop: draft the skill, run the test prompts, you review the results, rewrite, repeat. Then measure on your own tasks, as for any change to the agent: count the itineraries in your format and within the 1,500 euro, with the skill and without it. Sources: https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md and https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices. That loop is for a skill you write. You can also install a skill that someone else wrote.
-->
