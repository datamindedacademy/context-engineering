---
layout: default
outline: 5
label: 'What the agent sees'
clicks: 1
---

# Context engineering

<svg class="dg" viewBox="0 0 868 380">
  <text x="143" y="20" text-anchor="middle" class="dg-cap">CONTEXT WINDOW</text>
  <rect x="46" y="30" width="194" height="310" rx="12" class="dg-window"/>
  <g class="dg-slab-s">
    <rect x="60" y="310" width="166" height="24" rx="5"/><text x="143" y="327" text-anchor="middle">instructions</text>
    <rect x="60" y="282" width="166" height="24" rx="5"/><text x="143" y="299" text-anchor="middle">tool list</text>
    <rect x="60" y="256" width="166" height="22" rx="5"/><text x="143" y="272" text-anchor="middle">question</text>
    <rect x="60" y="234" width="166" height="18" rx="5"/><text x="143" y="248" text-anchor="middle">tool call</text>
    <rect x="60" y="194" width="166" height="36" rx="5"/><text x="143" y="217" text-anchor="middle">result</text>
    <rect x="60" y="172" width="166" height="18" rx="5"/><text x="143" y="186" text-anchor="middle">tool call</text>
    <rect x="60" y="102" width="166" height="66" rx="5"/><text x="143" y="140" text-anchor="middle">result</text>
  </g>
  <g :style="{ fill: $clicks > 0 ? '#8a88a3' : '#080635', transition: 'fill 0.4s' }">
    <text x="330" y="118" class="dg-serif" style="fill:inherit">Deciding what the agent sees,</text>
    <text x="330" y="150" class="dg-serif" style="fill:inherit">at every turn</text>
  </g>
  <g v-click="1">
    <text x="330" y="226" class="dg-cap dg-violet">GOAL</text>
    <text x="330" y="270" class="dg-serif" style="font-size:36px">The agent gets your task right</text>
  </g>
</svg>

<!--
This is the window from before, the desk with its pile: everything the agent sees at one turn. Deciding what the agent sees, at every turn, is context engineering. One well-known description calls it the delicate art and science of filling the context window with just the right information for the next step. It is more than prompt engineering. Wording the instructions is one slab of the pile. Context engineering is everything in the pile, at every turn.

[click] Why do it? For one goal, the goal of this whole chapter: the agent gets your task right. The window is all the model knows about your task. It keeps no memory and it doesn't know your data, so what is not on the desk does not exist for it. What you put in the window decides whether the answer is right. So what do you do to the window to get there?
-->
