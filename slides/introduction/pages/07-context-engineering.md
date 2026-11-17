---
layout: default
outline: 7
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
    <rect x="60" y="256" width="166" height="22" rx="5"/><text x="143" y="272" text-anchor="middle">trip request</text>
    <rect x="60" y="234" width="166" height="18" rx="5"/><text x="143" y="248" text-anchor="middle" style="font-size:13px">search_flights</text>
    <rect x="60" y="194" width="166" height="36" rx="5"/><text x="143" y="217" text-anchor="middle">search result</text>
    <rect x="60" y="172" width="166" height="18" rx="5"/><text x="143" y="186" text-anchor="middle" style="font-size:13px">search_hotels</text>
    <rect x="60" y="102" width="166" height="66" rx="5"/><text x="143" y="140" text-anchor="middle">search result</text>
  </g>
  <g :style="{ fill: $clicks > 0 ? '#8a88a3' : '#080635', transition: 'fill 0.4s' }">
    <text x="330" y="76" class="dg-serif" style="fill:inherit">Deciding what the agent sees,</text>
    <text x="330" y="108" class="dg-serif" style="fill:inherit">at every turn</text>
  </g>
  <g v-click="1">
    <text x="330" y="176" class="dg-cap dg-violet">GOAL</text>
    <text x="330" y="220" class="dg-serif" style="font-size:34px">The right information,</text>
    <text x="330" y="264" class="dg-serif" style="font-size:34px">at the right time,</text>
    <text x="330" y="308" class="dg-serif" style="font-size:34px">in the right amount.</text>
  </g>
</svg>

<p class="sm-src">Andrej Karpathy, quoted in Simon Willison, Context engineering, 2025</p>

<!--
Here is the context window at turn three, with its pile: everything the agent sees at one turn. What is in the window at one turn is the context. Deciding what the agent sees, at every turn, is context engineering. One well-known description calls it the delicate art and science of filling the context window with just the right information for the next step. Source: https://simonwillison.net/2025/Jun/27/context-engineering/. Prompt engineering, the wording of the instructions, covers one slab of this pile. Context engineering covers every slab, at every turn.

[click] Its goal is the message of this course: the right information, at the right time, in the right amount. For the trip planner, that means the flights and hotels that fit this traveller, in front of the model at the step that compares them, and only the few worth comparing. Then the itinerary fits the dates, the 1,500 euro and the preferences. The model keeps no memory and doesn't know your data, so the window is all it knows about your task, and what you put in it decides whether the answer is right. Getting the amount right means working on the window from two sides.
-->
