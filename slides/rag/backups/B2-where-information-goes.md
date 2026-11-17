---
layout: default
outline: 15
label: 'Course close'
clicks: 3
---

# Where information goes

<svg class="dg" viewBox="0 0 868 380">
  <text x="40" y="28" class="dg-cap">THE AGENT NEEDS IT</text>
  <text x="310" y="28" class="dg-cap">PUT IT IN</text>
  <text x="560" y="28" class="dg-cap">IN THE TRIP PLANNER</text>
  <g :class="{ 'ix-done': $clicks > 0 }">
    <rect x="20" y="40" width="828" height="54" rx="6" class="ix-tag"/><rect x="20" y="40" width="4" height="54" class="ix-bar"/>
    <text x="40" y="73" class="dg-b" style="font-size:17px">On every task</text>
    <text x="310" y="73" class="dg-b" style="font-size:17px">Instructions</text>
    <text x="560" y="73" style="font-size:17px">The preferences</text>
    <rect x="20" y="104" width="828" height="54" rx="6" class="ix-tag"/><rect x="20" y="104" width="4" height="54" class="ix-bar"/>
    <text x="40" y="137" class="dg-b" style="font-size:17px">During the task</text>
    <text x="310" y="137" class="dg-b" style="font-size:17px">Trip file</text>
    <text x="560" y="137" style="font-size:17px">Decisions, open points</text>
  </g>
  <g v-click="1"><g :class="{ 'ix-done': $clicks > 1 }">
    <rect x="20" y="168" width="828" height="54" rx="6" class="ix-tag"/><rect x="20" y="168" width="4" height="54" class="ix-bar"/>
    <text x="40" y="201" class="dg-b" style="font-size:17px">For one kind of task</text>
    <text x="310" y="201" class="dg-b" style="font-size:17px">Skill</text>
    <text x="560" y="201" style="font-size:17px">The planning procedure</text>
  </g></g>
  <g v-click="2"><g :class="{ 'ix-done': $clicks > 2 }">
    <rect x="20" y="232" width="828" height="54" rx="6" :style="{ fill: $clicks > 2 ? '#f3f3f7' : '#ece9fc', transition: 'fill 0.4s' }"/><rect x="20" y="232" width="4" height="54" class="ix-bar"/>
    <text x="40" y="265" class="dg-b dg-violet" style="font-size:17px">On demand, from outside</text>
    <text x="310" y="254" class="dg-b dg-violet" style="font-size:17px">Retrieval</text>
    <text x="310" y="277" class="dg-b" style="font-size:17px">MCP server</text>
    <text x="560" y="254" style="font-size:17px">The travel documents</text>
    <text x="560" y="277" style="font-size:17px">Flights, hotels, weather</text>
  </g></g>
  <g v-click="3">
    <rect x="20" y="296" width="828" height="54" rx="6" class="ix-tag"/><rect x="20" y="296" width="4" height="54" class="ix-bar"/>
    <text x="40" y="329" class="dg-b" style="font-size:17px">After long, separate work</text>
    <text x="310" y="329" class="dg-b" style="font-size:17px">Subagent</text>
    <text x="560" y="329" style="font-size:17px">One search, back as a shortlist</text>
  </g>
</svg>

<!--
Here is the whole trip planner, one row for each place information can go. On every task: the instructions, so they hold only what every task needs, such as the traveller's preferences. During the task: the trip file, where the agent writes its decisions and open points, outside the window.

[click] For one kind of task: a skill. The planning skill loads its body when a trip request matches its description.

[click] This chapter: on demand, from outside the window. Retrieval finds the chunks that answer a question in the travel documents. An MCP server gives the agent tools that read a live system, such as flights, hotels or the weather, at the moment of the question. Both put tool results in the window only when the agent asks. They also combine: the search over the travel documents sits behind an MCP server.

[click] After long, separate work: a subagent does the work in its own window and returns a short result. Each search runs in a subagent and comes back as a shortlist; the main window gets the shortlist, not the 200 options. Each technology controls one part of the budget: the instructions and the skill descriptions the fixed part, retrieval and MCP the tool results, the subagents the work that never enters the main window, and the trip file what the agent keeps outside it. One sentence holds the whole course.
-->
