---
layout: default
outline: 21
label: 'Whatever you use'
clicks: 4
---

# Say what it does and when to use it

<svg class="dg" viewBox="0 0 868 380">
  <IxGlyph kind="agent" :x="434" :y="44" :s="1.6" />
  <text x="462" y="50" class="dg-note">the model</text>
  <g v-click="1">
    <path d="M414 62 L250 104 M454 62 L618 104" class="dg-line g"/>
    <g :class="{ 'ix-done': $clicks === 2 || $clicks >= 4 }">
      <g v-for="(t, i) in [{ n: 'search_flights', d: ['searches flights', 'flights on fixed dates'], w: 'the dates are fixed' }, { n: 'search_fares', d: ['searches fares', 'cheapest fares over a month'], w: 'the dates are flexible' }]" :key="t.n">
        <rect :x="60 + i * 398" y="106" width="350" height="120" rx="8" class="ix-tag"/><rect :x="60 + i * 398" y="106" width="4" height="120" class="ix-bar"/>
        <text :x="84 + i * 398" y="140" class="dg-b" style="font-size:19px">{{ t.n }}</text>
        <text :x="84 + i * 398" y="176" class="dg-cap">DOES</text>
        <text :x="190 + i * 398" y="176" :class="{ 'dg-b dg-violet': $clicks === 3 }">{{ t.d[$clicks >= 3 ? 1 : 0] }}</text>
        <text :x="84 + i * 398" y="208" class="dg-cap">USE WHEN</text>
        <text v-if="$clicks >= 3" :x="190 + i * 398" y="208" :class="{ 'dg-b dg-violet': $clicks === 3 }">{{ t.w }}</text>
        <rect v-else :x="190 + i * 398" y="199" width="120" height="10" rx="5" style="fill:#dcdbe8"/>
      </g>
    </g>
    <text v-if="$clicks < 3" x="434" y="180" text-anchor="middle" class="dg-serif" :style="{ fontSize: '40px', fill: $clicks === 1 ? '#543edc' : '#8a88a3' }">?</text>
  </g>
  <g v-click="[2, 4]">
    <text x="434" y="272" text-anchor="middle" class="dg-serif" :style="{ fontSize: '28px', fill: $clicks === 2 ? '#543edc' : '#8a88a3' }">The agent can only choose what it can tell apart.</text>
  </g>
  <g v-click="4">
    <text x="40" y="296" class="dg-cap dg-violet">THE SAME FOR</text>
    <g class="ix-done">
      <g v-for="(t, i) in ['a document', 'a procedure', 'a brief']" :key="t">
        <rect :x="190 + i * 220" y="254" width="200" height="74" rx="6" class="ix-tag"/><rect :x="190 + i * 220" y="254" width="4" height="74" class="ix-bar"/>
        <text :x="206 + i * 220" y="278" class="dg-b">{{ t }}</text>
        <text :x="206 + i * 220" y="300" class="dg-cap">DOES</text>
        <rect :x="306 + i * 220" y="292" width="70" height="8" rx="4" style="fill:#e4e3ec"/>
        <text :x="206 + i * 220" y="320" class="dg-cap">USE WHEN</text>
        <rect :x="306 + i * 220" y="312" width="70" height="8" rx="4" style="fill:#e4e3ec"/>
      </g>
    </g>
  </g>
</svg>

<!--
The first is to say what a thing does and when to use it. A carpenter knows every tool on the bench from years of using them. The model has no such experience. It keeps no memory, so at every turn it meets its tools for the first time, and all it has is the label on each one. That label is the description you write: a name and a few lines in its window.

[click] Say you add the fares provider, with a tool called search_fares. Here are the two as the agent sees them. search_flights: searches flights. search_fares: searches fares. Neither says when to use it. From these lines you can't tell which one to call, and neither can the model.

[click] The agent can only choose what it can tell apart. Every provider you add puts more tools on the list, the model picks worse as the list grows, and two tools that look alike make it worse still.

[click] Here are the same two tools, with a description that says what each does and when to use it. search_flights finds flights on fixed dates; use it when the dates are fixed. search_fares finds the cheapest fares over a month; use it when the dates are flexible. The trip request says only "in May", so now the model has a reason to pick: the dates are flexible, so it calls search_fares. On the desk, the description is the label on a drawer of the filing cabinet, and it decides whether the drawer gets opened at all. One team measured how often this goes wrong: its agent had the documentation ready to load, and in more than half of the cases it never loaded it.

[click] The same two lines go on everything you hand the agent: a document, a procedure, a brief for a second agent. In your own agent, read each tool description on its own, and check that it says when to use the tool and that you can tell it apart from its neighbour. If it doesn't, rewrite it. The second principle is about what comes back from a tool.
-->
