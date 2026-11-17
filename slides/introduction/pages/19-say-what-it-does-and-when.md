---
layout: default
outline: 19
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
      <g v-for="(t, i) in [{ n: 'get_orders', d: ['gets orders', 'one customer\'s orders'], w: 'a customer is named' }, { n: 'fetch_orders', d: ['fetches orders', 'all orders in a period'], w: 'a period is named' }]" :key="t.n">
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
  <g v-click="2">
    <text x="434" y="272" text-anchor="middle" class="dg-serif" :style="{ fontSize: '28px', fill: $clicks === 2 ? '#543edc' : '#8a88a3' }">The agent can only choose what it can tell apart.</text>
  </g>
  <g v-click="4">
    <text x="40" y="326" class="dg-cap dg-violet">THE SAME FOR</text>
    <g class="ix-done">
      <g v-for="(t, i) in ['a document', 'a procedure', 'a brief']" :key="t">
        <rect :x="190 + i * 220" y="292" width="200" height="62" rx="6" class="ix-tag"/><rect :x="190 + i * 220" y="292" width="4" height="62" class="ix-bar"/>
        <text :x="206 + i * 220" y="312" class="dg-b">{{ t }}</text>
        <text :x="206 + i * 220" y="331" class="dg-cap">DOES</text>
        <rect :x="306 + i * 220" y="323" width="70" height="8" rx="4" style="fill:#e4e3ec"/>
        <text :x="206 + i * 220" y="348" class="dg-cap">USE WHEN</text>
        <rect :x="306 + i * 220" y="340" width="70" height="8" rx="4" style="fill:#e4e3ec"/>
      </g>
    </g>
  </g>
</svg>

<!--
Three things decide whether any of it works, whatever technology you use. Here is the first thing: say what it does and when to use it. Think of a carpenter. A carpenter knows every tool on the bench from years of using them. The model has no years. It keeps no memory, so at every turn it meets its tools for the first time, and all it has is the label on each one. That label is the description you write: a name and a few lines in its window.

[click] Here are two tools as the agent sees them. get_orders: gets orders. fetch_orders: fetches orders. Neither says when to use it. The question is about one customer's last order. Which one should it call? You can't tell, and neither can it.

[click] The agent can only choose what it can tell apart. Remember the tool list from earlier: more tools, worse choices. It gets worse when two of them look alike.

[click] The same two tools, with a description that says what each does and when to use it. get_orders finds one customer's orders; use it when a customer is named. fetch_orders lists all orders in a period; use it when a period is named. Now each has its own job, and the agent can choose. Remember the filing cabinet next to the desk: this is the label on the drawer. It decides whether the drawer gets opened at all. One team measured what happens without it: its agent had the documentation ready to load, and in more than half of the cases it never loaded it, because nothing told it when.

[click] And it is not only tools. The same two lines go on everything you hand the agent: a document, a procedure, a brief for a second agent. What it does, and when to use it. Here is something for Monday: read each tool description in your agent on its own and ask two questions. Can I say when to use it? Can I tell it apart from its neighbour? If not, rewrite it. That is the first thing, what goes in. The second thing is what comes back.
-->
