---
layout: default
outline: 1
label: 'What the agent sees'
clicks: 4
---

# An agent is a model in a loop

<svg class="dg" viewBox="0 0 868 380">
  <defs>
    <marker id="arr-01" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
    <marker id="arrv-01" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
  </defs>
  <IxGlyph kind="head" :x="50" :y="190" :s="2" />
  <text x="50" y="242" text-anchor="middle" class="dg-note">you</text>
  <path d="M88 178 H236" class="dg-line" marker-end="url(#arr-01)"/>
  <text x="162" y="164" text-anchor="middle">question</text>
  <path d="M236 204 H88" class="dg-line" marker-end="url(#arr-01)"/>
  <text x="162" y="228" text-anchor="middle">answer</text>
  <IxGlyph kind="agent" :x="292" :y="190" :s="2.6" />
  <text x="292" y="250" text-anchor="middle" class="dg-b">model</text>
  <g v-click="1">
    <path d="M322 160 C 384 70, 506 66, 566 120" class="dg-line" :style="{ stroke: $clicks === 3 ? '#543edc' : '#080635' }" :marker-end="$clicks === 3 ? 'url(#arrv-01)' : 'url(#arr-01)'"/>
    <text x="444" y="68" text-anchor="middle">asks for a tool</text>
    <g class="dg-slab">
      <rect x="602" y="106" width="186" height="44" rx="8"/><text x="695" y="133" text-anchor="middle">search</text>
      <rect x="602" y="168" width="186" height="44" rx="8"/><text x="695" y="195" text-anchor="middle">read a file</text>
      <rect x="602" y="230" width="186" height="44" rx="8"/><text x="695" y="257" text-anchor="middle">run a query</text>
    </g>
    <rect x="580" y="84" width="230" height="212" rx="16" class="dg-frame"/>
    <text x="580" y="70" class="dg-cap" style="fill:#080635">HARNESS</text>
    <text x="664" y="70" class="dg-note">runs the tools</text>
    <g :class="{ 'ix-done': $clicks > 1 }">
      <rect x="250" y="50" width="100" height="30" rx="5" class="ix-tag"/><rect x="250" y="50" width="4" height="30" class="ix-bar"/>
      <text x="266" y="70" class="dg-b">Can't act</text>
    </g>
  </g>
  <g v-click="2">
    <path d="M566 262 C 506 322, 384 318, 322 222" class="dg-line" :style="{ stroke: $clicks === 3 ? '#543edc' : '#080635' }" :marker-end="$clicks === 3 ? 'url(#arrv-01)' : 'url(#arr-01)'"/>
    <text x="444" y="290" text-anchor="middle">result</text>
    <g :class="{ 'ix-done': $clicks > 2 }">
      <rect x="186" y="327" width="214" height="30" rx="5" class="ix-tag"/><rect x="186" y="327" width="4" height="30" class="ix-bar"/>
      <text x="202" y="347" class="dg-b">Doesn't know your data</text>
      <rect x="488" y="327" width="146" height="30" rx="5" class="ix-tag"/><rect x="488" y="327" width="4" height="30" class="ix-bar"/>
      <text x="504" y="347" class="dg-b">Frozen in time</text>
    </g>
  </g>
  <g v-click="3">
    <text x="448" y="186" text-anchor="middle" class="dg-serif" :style="{ fill: $clicks === 3 ? '#543edc' : '#b4b2c6' }">again</text>
    <text x="448" y="214" text-anchor="middle" class="dg-serif" :style="{ fill: $clicks === 3 ? '#543edc' : '#b4b2c6' }">and again</text>
  </g>
  <g v-click="4">
    <rect x="160" y="264" width="164" height="30" rx="5" class="ix-tag"/><rect x="160" y="264" width="4" height="30" class="ix-bar"/>
    <text x="176" y="284" class="dg-b">Keeps no memory</text>
  </g>
</svg>

<!--
You are here to build agents, and an agent is a language model running in a loop. Let's build that loop. Start with what you know from any chat assistant: you ask a question, the model answers. The model is the component at the centre of everything you will build, and it has four characteristics. Each one explains a piece of the loop.

[click] First: it can't act. On its own it only writes text; it can describe how to run a query, but it can't run one. So it asks for a tool. It asks by writing a short request in a fixed format: which tool, with what input. A tool is an action the model can ask for: search, read a file, run a query. The model never touches your systems itself. The program around the model, the harness, runs the tool. You write the harness, or you pick one someone else wrote: it calls the model, runs the tools it asks for, and keeps the record of everything so far.

[click] Second and third: it doesn't know your data, and it is frozen in time. It was trained once, on text up to a certain date, and then it stopped. It never saw your company: not your documents, not your tables, not your code. The result of the tool brings back what it could not know. The result comes back as text, and the harness puts that text in front of the model, after your question. That text is all the model gets.

[click] Then the model is called again, with the result in front of it: another tool, or the answer? Again and again, sometimes dozens of times, until it can answer. That loop is an agent: a model using tools in a loop.

[click] And the fourth characteristic, the strangest one: it keeps no memory. Every conversation starts from a blank page. Whatever the model knows about your task is what is in front of it right now. [speaker: credit the talk these four come from, if you want to] And that holds even inside one task, from one trip round the loop to the next. So how does it follow a task that takes dozens of trips?
-->
