---
layout: default
outline: 2
label: 'What the agent sees'
clicks: 4
---

# Every turn, the model rereads everything

<svg class="dg" viewBox="0 0 868 380">
  <defs>
    <marker id="arrv-03" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
    <marker id="arr-03" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <IxGlyph kind="agent" :x="52" :y="150" :s="2.4" />
  <text x="52" y="206" text-anchor="middle" class="dg-b">model</text>
  <rect x="110" y="40" width="514" height="308" rx="16" class="dg-frame"/>
  <text x="110" y="28" class="dg-cap" style="fill:#080635">HARNESS</text>
  <text x="194" y="28" class="dg-note">sends it all, every turn</text>
  <path d="M122 306 H612" class="dg-line g"/>
  <text x="201" y="330" text-anchor="middle" class="dg-cap" :class="{ 'dg-violet': $clicks <= 1 }">TURN 1</text>
  <g v-click="1">
    <g :class="$clicks > 1 ? 'dg-slab-s' : 'dg-slab'"><rect x="126" y="276" width="150" height="24" rx="5"/><text x="201" y="293" text-anchor="middle">instructions</text><rect x="126" y="248" width="150" height="24" rx="5"/><text x="201" y="265" text-anchor="middle">tool list</text></g>
    <g :class="$clicks > 1 ? 'dg-slab-s' : 'dg-slab-v'"><rect x="126" y="222" width="150" height="22" rx="5"/><text x="201" y="238" text-anchor="middle">question</text></g>
  </g>
  <path v-if="$clicks === 1" d="M120 228 L92 176" class="dg-line v" marker-end="url(#arrv-03)"/>
  <g v-click="2">
    <g :class="$clicks > 2 ? 'dg-slab-s' : 'dg-slab'"><rect x="292" y="276" width="150" height="24" rx="5"/><text x="367" y="293" text-anchor="middle">instructions</text><rect x="292" y="248" width="150" height="24" rx="5"/><text x="367" y="265" text-anchor="middle">tool list</text></g>
    <g class="dg-slab-s"><rect x="292" y="222" width="150" height="22" rx="5"/><text x="367" y="238" text-anchor="middle">question</text></g>
    <g :class="$clicks > 2 ? 'dg-slab-s' : 'dg-slab-v'"><rect x="292" y="200" width="150" height="18" rx="5"/><text x="367" y="214" text-anchor="middle">tool call</text><rect x="292" y="160" width="150" height="36" rx="5"/><text x="367" y="183" text-anchor="middle">result</text></g>
    <text x="367" y="330" text-anchor="middle" class="dg-cap" :class="{ 'dg-violet': $clicks === 2 }">TURN 2</text>
  </g>
  <path v-if="$clicks === 2" d="M286 166 L94 154" class="dg-line v" marker-end="url(#arrv-03)"/>
  <g v-click="3">
    <g class="dg-slab"><rect x="458" y="276" width="150" height="24" rx="5"/><text x="533" y="293" text-anchor="middle">instructions</text><rect x="458" y="248" width="150" height="24" rx="5"/><text x="533" y="265" text-anchor="middle">tool list</text></g>
    <g class="dg-slab-s"><rect x="458" y="222" width="150" height="22" rx="5"/><text x="533" y="238" text-anchor="middle">question</text><rect x="458" y="200" width="150" height="18" rx="5"/><text x="533" y="214" text-anchor="middle">tool call</text><rect x="458" y="160" width="150" height="36" rx="5"/><text x="533" y="183" text-anchor="middle">result</text></g>
    <g :class="$clicks > 3 ? 'dg-slab-s' : 'dg-slab-v'"><rect x="458" y="138" width="150" height="18" rx="5"/><text x="533" y="152" text-anchor="middle">tool call</text><rect x="458" y="68" width="150" height="66" rx="5"/><text x="533" y="106" text-anchor="middle">result</text></g>
    <text x="533" y="330" text-anchor="middle" class="dg-cap" :class="{ 'dg-violet': $clicks === 3 }">TURN 3</text>
  </g>
  <path v-if="$clicks >= 3" d="M452 74 L94 140" class="dg-line" :style="{ stroke: $clicks === 3 ? '#543edc' : '#080635' }" :marker-end="$clicks === 3 ? 'url(#arrv-03)' : 'url(#arr-03)'"/>
  <g v-click="4">
    <path d="M634 68 h8 V242 h-8" class="dg-line v"/>
    <text x="656" y="150" class="dg-b" style="font-size:17px">grows every turn</text>
    <text x="656" y="172" class="dg-note">question, calls, results</text>
    <path d="M634 250 h8 V300 h-8" class="dg-line v"/>
    <text x="656" y="268" class="dg-b" style="font-size:17px">there from the start</text>
    <text x="656" y="290" class="dg-note">before the question</text>
  </g>
</svg>

<!--
Here is the fact most people don't expect: the model keeps nothing between turns. A turn is one call to the model, and every call starts from zero. But your chat assistant remembers what you said five messages ago, doesn't it? It doesn't. The software around it sends the whole conversation again, every time you press enter. One provider's documentation says it literally: in its stateless mode, you must pass the full history of the conversation with each request. An agent works the same way, and in an agent one message from you can mean many turns: one per trip round the loop. Here is the harness, and here is the model. Let's stack up what the harness sends at each turn. Turn one.

[click] At the bottom: the instructions, written by whoever built the agent, which in this room is you. Then the list of tools it may use. The model can't see the harness. It only knows a tool exists because a description of it is written here, in what it reads. On top of that, your question. The harness sends all of it to the model.

[click] Turn two. The model has kept nothing from turn one, so the harness sends all of that again, plus the tool call and its result.

[click] Turn three: everything again, plus another call and a big result, say a long file. That long file is now in the pile, and it is sent again on every turn that follows, whether the task still needs it or not.

[click] So there are two parts. One is there from the start, before you ask anything. The other starts with your question and grows with every turn: every call and every result. Nothing leaves on its own, and the model rereads all of it, every turn. Picture a desk that the harness clears and lays out again before every turn: every page, in order, from the bottom up. Can that pile keep growing forever?
-->
