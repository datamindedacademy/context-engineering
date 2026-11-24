---
layout: default
label: "Patterns"
clicks: 5
---

# What you are building with

<!--
Pattern 1: one character and its properties. The model is always the agent glyph (`<IxGlyph kind="agent">`, navy: the system), drawn large in the middle. Its properties are tags around it: a pale card with a 4px bar on the left, a line icon, a bold label and one grey line, joined to the glyph by a thin grey line. One tag per click. The tag just said has a violet bar and icon; once the next one is said it turns grey (class ix-done on an inner group, never on the v-click element). Grey here is a colour, not a fade, so the room can still read it. The last click adds what answers the limits, in violet. Use this for a small set of properties of one thing.

[click] Frozen in time.

[click] Doesn't know your data.

[click] Can't act.

[click] Forgets.

[click] So we give it tools.
-->

<svg class="dg" viewBox="0 0 868 380">
  <IxGlyph kind="agent" :x="434" :y="150" :s="3.6" />
  <text x="434" y="232" text-anchor="middle" class="dg-b" style="font-size:17px">the model</text>
  <g class="dg-line g">
    <path v-click="1" d="M262 72 L372 118"/>
    <path v-click="2" d="M606 72 L496 118"/>
    <path v-click="3" d="M262 268 L372 186"/>
    <path v-click="4" d="M606 268 L496 186"/>
  </g>
  <g v-click="1"><g :class="{ 'ix-done': $clicks > 1 }">
    <rect x="0" y="40" width="262" height="64" rx="6" class="ix-tag"/><rect x="0" y="40" width="4" height="64" class="ix-bar"/>
    <g class="dg-icon" transform="translate(34 72)"><circle r="11"/><path d="M0 -6 V0 L4 3"/></g>
    <text x="64" y="68" class="dg-b" style="font-size:17px">Frozen in time</text>
    <text x="64" y="90" class="dg-note">trained once, then stopped</text>
  </g></g>
  <g v-click="2"><g :class="{ 'ix-done': $clicks > 2 }">
    <rect x="606" y="40" width="262" height="64" rx="6" class="ix-tag"/><rect x="606" y="40" width="4" height="64" class="ix-bar"/>
    <g class="dg-icon" transform="translate(640 72)"><ellipse cy="-7" rx="10" ry="4"/><path d="M-10 -7 V7 A10 4 0 0 0 10 7 V-7 M-10 0 A10 4 0 0 0 10 0"/></g>
    <text x="670" y="68" class="dg-b" style="font-size:17px">Doesn't know your data</text>
    <text x="670" y="90" class="dg-note">never saw it in training</text>
  </g></g>
  <g v-click="3"><g :class="{ 'ix-done': $clicks > 3 }">
    <rect x="0" y="236" width="262" height="64" rx="6" class="ix-tag"/><rect x="0" y="236" width="4" height="64" class="ix-bar"/>
    <g class="dg-icon" transform="translate(34 266)"><path d="M-10 -10 H10 a2 2 0 0 1 2 2 V4 a2 2 0 0 1 -2 2 H-1 L-7 11 V6 H-10 a2 2 0 0 1 -2 -2 V-8 a2 2 0 0 1 2 -2 Z"/></g>
    <text x="64" y="264" class="dg-b" style="font-size:17px">Can't act</text>
    <text x="64" y="286" class="dg-note">on its own it only writes text</text>
  </g></g>
  <g v-click="4"><g :class="{ 'ix-done': $clicks > 4 }">
    <rect x="606" y="236" width="262" height="64" rx="6" class="ix-tag"/><rect x="606" y="236" width="4" height="64" class="ix-bar"/>
    <g class="dg-icon" transform="translate(640 268)"><path d="M-9 -12 H4 L10 -6 V12 H-9 Z" stroke-dasharray="3 3.2"/></g>
    <text x="670" y="264" class="dg-b" style="font-size:17px">Forgets</text>
    <text x="670" y="286" class="dg-note">each chat starts blank</text>
  </g></g>
  <g v-click="5">
    <circle cx="478" cy="194" r="21" style="fill:#543edc;stroke:#fff;stroke-width:3"/>
    <g transform="translate(478 194) scale(0.95) translate(-12 -12)"><path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z" style="fill:none;stroke:#fff;stroke-width:2;stroke-linecap:round;stroke-linejoin:round"/></g>
    <text x="434" y="290" text-anchor="middle" class="dg-serif dg-violet">so we give it tools</text>
    <text x="434" y="316" text-anchor="middle" class="dg-note">search, read a file, run a query</text>
  </g>
</svg>

---
layout: default
label: "Patterns"
clicks: 5
---

# The agent works in a loop

<!--
Pattern 2: a flow that builds. State 01 shows only what the first sentence names: you, the question, the model. Every arrow and box appears at the click whose sentence mentions it, and stays, because the parts add up to one picture. A person is always `<IxGlyph kind="head">`, the model always the agent glyph. Lines are 2px with a filled arrowhead; marker ids are unique per slide (arr-NN navy, arrv-NN violet). Tools are navy slabs (the system); a frame that groups things is dashed grey with a small cap. The two arcs are one loop: when it is named, both turn violet. Use this the first time a mechanism is shown.

[click] The model asks for a tool.

[click] The harness runs it.

[click] The result comes back.

[click] And again, until the task is done.

[click] Only then: the answer.
-->

<svg class="dg" viewBox="0 0 868 380">
  <defs>
    <marker id="arr-p2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
    <marker id="arrv-p2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
  </defs>
  <IxGlyph kind="head" :x="50" :y="190" :s="2" />
  <text x="50" y="242" text-anchor="middle" class="dg-note">you</text>
  <path d="M88 178 H236" class="dg-line" marker-end="url(#arr-p2)"/>
  <text x="162" y="164" text-anchor="middle">question</text>
  <IxGlyph kind="agent" :x="292" :y="190" :s="2.6" />
  <text x="292" y="250" text-anchor="middle" class="dg-b">model</text>
  <g v-click="1">
    <path d="M322 160 C 384 70, 506 66, 566 120" class="dg-line" :style="{ stroke: $clicks >= 4 ? '#543edc' : '#080635' }" :marker-end="$clicks >= 4 ? 'url(#arrv-p2)' : 'url(#arr-p2)'"/>
    <text x="444" y="68" text-anchor="middle">tool call</text>
    <g class="dg-slab">
      <rect x="602" y="106" width="186" height="44" rx="8"/><text x="695" y="133" text-anchor="middle">search</text>
      <rect x="602" y="168" width="186" height="44" rx="8"/><text x="695" y="195" text-anchor="middle">read a file</text>
      <rect x="602" y="230" width="186" height="44" rx="8"/><text x="695" y="257" text-anchor="middle">run a query</text>
    </g>
  </g>
  <g v-click="2">
    <rect x="580" y="84" width="230" height="212" rx="16" class="dg-frame"/>
    <text x="580" y="70" class="dg-cap">HARNESS</text>
    <text x="664" y="70" class="dg-note">runs the tools</text>
  </g>
  <g v-click="3">
    <path d="M566 262 C 506 314, 384 310, 322 222" class="dg-line" :style="{ stroke: $clicks >= 4 ? '#543edc' : '#080635' }" :marker-end="$clicks >= 4 ? 'url(#arrv-p2)' : 'url(#arr-p2)'"/>
    <text x="444" y="330" text-anchor="middle">result</text>
  </g>
  <g v-click="4">
    <text x="448" y="186" text-anchor="middle" class="dg-serif dg-violet">again</text>
    <text x="448" y="214" text-anchor="middle" class="dg-serif dg-violet">and again</text>
  </g>
  <g v-click="5">
    <path d="M236 204 H88" class="dg-line" marker-end="url(#arr-p2)"/>
    <text x="162" y="228" text-anchor="middle">answer</text>
  </g>
</svg>

---
layout: default
label: "Patterns"
clicks: 4
---

# Turn by turn, the context grows

<!--
Pattern 3: the context window. It is always a white frame with a navy outline that fills from the floor up; its top edge is the limit. Inside, slabs: navy for what is there from the start (instructions, tool list), soft grey for what came in on earlier turns, violet for what is new on this turn. Same frame width, slab width and floor on every slide that shows it. Labels are centred, 14px. One frame per click. Brackets with a bold label and a grey line name the parts last, after the room has seen them grow. When this picture returns on a later slide, show one frame only, everything navy or soft, the new part in violet.

[click] Turn 1: the instructions, the tool list and the question.

[click] Turn 2: a tool call and its result are added.

[click] Turn 3: and again. Nothing leaves.

[click] One part is there from the start, the other grows every turn.
-->

<svg class="dg" viewBox="0 0 868 380">
  <g v-click="1">
    <rect x="20" y="30" width="190" height="300" rx="12" class="dg-window"/>
    <g class="dg-slab"><rect x="32" y="288" width="166" height="30" rx="5"/><text x="115" y="308" text-anchor="middle">instructions</text><rect x="32" y="252" width="166" height="30" rx="5"/><text x="115" y="272" text-anchor="middle">tool list</text></g>
    <g class="dg-slab-v"><rect x="32" y="220" width="166" height="26" rx="5"/><text x="115" y="238" text-anchor="middle">question</text></g>
    <text x="115" y="358" text-anchor="middle" class="dg-cap">TURN 1</text>
  </g>
  <g v-click="2">
    <rect x="240" y="30" width="190" height="300" rx="12" class="dg-window"/>
    <g class="dg-slab"><rect x="252" y="288" width="166" height="30" rx="5"/><text x="335" y="308" text-anchor="middle">instructions</text><rect x="252" y="252" width="166" height="30" rx="5"/><text x="335" y="272" text-anchor="middle">tool list</text></g>
    <g class="dg-slab-s"><rect x="252" y="220" width="166" height="26" rx="5"/><text x="335" y="238" text-anchor="middle">question</text></g>
    <g class="dg-slab-v"><rect x="252" y="192" width="166" height="22" rx="5"/><text x="335" y="208" text-anchor="middle">tool call</text><rect x="252" y="140" width="166" height="46" rx="5"/><text x="335" y="168" text-anchor="middle">result</text></g>
    <text x="335" y="358" text-anchor="middle" class="dg-cap">TURN 2</text>
  </g>
  <g v-click="3">
    <rect x="460" y="30" width="190" height="300" rx="12" class="dg-window"/>
    <g class="dg-slab"><rect x="472" y="288" width="166" height="30" rx="5"/><text x="555" y="308" text-anchor="middle">instructions</text><rect x="472" y="252" width="166" height="30" rx="5"/><text x="555" y="272" text-anchor="middle">tool list</text></g>
    <g class="dg-slab-s"><rect x="472" y="220" width="166" height="26" rx="5"/><text x="555" y="238" text-anchor="middle">question</text><rect x="472" y="192" width="166" height="22" rx="5"/><text x="555" y="208" text-anchor="middle">tool call</text><rect x="472" y="140" width="166" height="46" rx="5"/><text x="555" y="168" text-anchor="middle">result</text></g>
    <g class="dg-slab-v"><rect x="472" y="112" width="166" height="22" rx="5"/><text x="555" y="128" text-anchor="middle">tool call</text><rect x="472" y="48" width="166" height="58" rx="5"/><text x="555" y="82" text-anchor="middle">result</text></g>
    <text x="555" y="358" text-anchor="middle" class="dg-cap">TURN 3</text>
  </g>
  <g v-click="4">
    <path d="M666 48 h8 V214 h-8" class="dg-line"/>
    <text x="690" y="126" class="dg-b" style="font-size:17px">grows every turn</text>
    <text x="690" y="148" class="dg-note">calls and results</text>
    <path d="M666 252 h8 V318 h-8" class="dg-line"/>
    <text x="690" y="280" class="dg-b" style="font-size:17px">there from the start</text>
    <text x="690" y="302" class="dg-note">before the question</text>
  </g>
</svg>

---
layout: default
label: "Patterns"
clicks: 3
---

# What the task needs, nothing more

<!--
Pattern 4, the map (`<IxMap>`), the chapter's anchor: the context window in the middle, a file coming in on the left in violet ("more of what the task needs"), loose cards going out on the right in grey ("less of what it doesn't"), and the sliding scale under it: too little and it guesses, too much and it gets lost. Build it with `:show="$clicks"`. Same geometry every time it returns (pattern 5 in the corner, pattern 12 at a section transition); only what is lit changes. Props: show, grey, lit, corner; see the component header. Drawings for a later slide go between the tags (viewBox 868 x 380).

[click] More of what the task needs.

[click] Less of what it doesn't.

[click] Too little and it guesses, too much and it gets lost.
-->

<IxMap :show="$clicks" />

---
layout: default
label: "Patterns"
clicks: 2
---

# Why not everything?

<!--
Pattern 5, the goal slide. It opens every section. State 01: the title and the anchor map small in the top-right corner, grey, with the part this section is about lit (`<IxMap corner grey :lit="[...]" />` in a div with class ix-corner). Click 1: the small cap GOAL and one sentence in the serif at statement size. Click 2: the small cap TRADE-OFF and one line at body size. Nothing else: no bullets, no icons. Keep both at most 60% wide so they clear the map.

[click] The goal.

[click] The trade-off.
-->

<div class="ix-corner"><IxMap corner grey :lit="['in']" /></div>
<div v-click style="margin-top: 5rem; max-width: 60%">
  <div class="ix-cap">GOAL</div>
  <p class="ix-say">Everything the task needs is in front of the agent.</p>
</div>
<div v-click style="margin-top: 2.2rem; max-width: 60%">
  <div class="ix-cap">TRADE-OFF</div>
  <p class="ix-line">Everything else in front of it makes the answer worse.</p>
</div>

---
layout: default
label: "Patterns"
clicks: 3
---

# The window fills up

<!--
Pattern 6: the context window hits its limit. The one frame of pattern 3, drawn larger, in the middle, with the agent glyph beside it. State 01: what is there from the start. Each click piles on more turns: earlier ones soft, the newest violet. On the last click the next result doesn't fit: it sits tilted across the top edge, the edge turns coral and the word "limit" appears in coral. This is the only place in the chapter where coral is used: coral means danger, nothing else.

[click] Turn after turn, results pile up.

[click] Until the window is almost full.

[click] The next result doesn't fit: the limit.
-->

<svg class="dg" viewBox="0 0 868 380">
  <IxGlyph kind="agent" :x="200" :y="195" :s="2.6" />
  <text x="200" y="256" text-anchor="middle" class="dg-b">the agent</text>
  <path d="M240 195 H286" class="dg-line g dash"/>
  <rect x="300" y="50" width="268" height="290" rx="12" class="dg-window"/>
  <g class="dg-slab"><rect x="314" y="300" width="240" height="28" rx="5"/><text x="434" y="319" text-anchor="middle">instructions</text><rect x="314" y="268" width="240" height="28" rx="5"/><text x="434" y="287" text-anchor="middle">tool list</text></g>
  <g class="dg-slab-s"><rect x="314" y="240" width="240" height="24" rx="5"/><text x="434" y="257" text-anchor="middle">question</text></g>
  <g v-click="1">
    <g class="dg-slab-s"><rect x="314" y="214" width="240" height="22" rx="5"/><text x="434" y="230" text-anchor="middle">tool call</text><rect x="314" y="178" width="240" height="32" rx="5"/><text x="434" y="199" text-anchor="middle">result</text><rect x="314" y="152" width="240" height="22" rx="5"/><text x="434" y="168" text-anchor="middle">tool call</text><rect x="314" y="116" width="240" height="32" rx="5"/><text x="434" y="137" text-anchor="middle">result</text></g>
    <path d="M590 116 h8 V236 h-8" class="dg-line g"/>
    <text x="614" y="172" class="dg-b" style="font-size:17px">turn after turn</text>
    <text x="614" y="194" class="dg-note">nothing leaves</text>
  </g>
  <g v-click="2">
    <g class="dg-slab-v"><rect x="314" y="90" width="240" height="22" rx="5"/><text x="434" y="106" text-anchor="middle">tool call</text><rect x="314" y="60" width="240" height="26" rx="5"/><text x="434" y="78" text-anchor="middle">result</text></g>
  </g>
  <g v-click="3">
    <path d="M312 50 H556" style="stroke:#fc6b51;stroke-width:4;stroke-linecap:round"/>
    <g class="dg-slab-c" transform="rotate(-5 434 34)"><rect x="334" y="18" width="200" height="32" rx="5"/><text x="434" y="39" text-anchor="middle">next result</text></g>
    <text x="614" y="48" class="dg-b" style="font-size:17px;fill:#c2412a">the limit</text>
    <text x="614" y="70" class="dg-note">nothing more fits</text>
  </g>
</svg>

---
layout: default
label: "Patterns"
clicks: 3
---

# Remember

<!--
Pattern 7, the remember slide. It closes every section. The small cap REMEMBER, then at most three short lines, one per click, each with a violet serif numeral; they add up, so none of them dims. At most 20 words in all. The anchor map returns on the next slide (pattern 12), not here.

[click] First line.

[click] Second line.

[click] Third line.
-->

<div class="ix-cap" style="margin-top: 2.6rem">REMEMBER</div>
<div class="ix-rows" style="max-width: 82%; margin-top: 0.6rem">
  <div v-click><b>1</b>The model only sees its context window.</div>
  <div v-click><b>2</b>Every turn adds to it.</div>
  <div v-click><b>3</b>Give it what the task needs, nothing more.</div>
</div>

---
layout: default
label: "Patterns"
clicks: 3
---

# A side task gets its own window

<!--
Pattern 8: main line versus side task. Two context windows, the frames of pattern 3, each under its agent glyph. State 01: the main agent and its window, which holds its line of reasoning. Click 1: it hands a side task to a helper with its own window. Click 2: the helper's window fills with searches, files and results. Click 3: only a short summary comes back, a small violet slab on top of the main window, and the helper's window dims. The point is the contrast: the helper's window is full, the main one stays lean.

[click] The main agent hands a side task to a helper with its own window.

[click] The helper searches, reads and runs, in its own window.

[click] Only a short summary comes back.
-->

<svg class="dg" viewBox="0 0 868 380">
  <defs>
    <marker id="arr-p8" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
    <marker id="arrv-p8" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
  </defs>
  <IxGlyph kind="agent" :x="205" :y="30" :s="1.6" />
  <rect x="110" y="60" width="190" height="280" rx="12" class="dg-window"/>
  <g class="dg-slab"><rect x="122" y="298" width="166" height="30" rx="5"/><text x="205" y="318" text-anchor="middle">instructions</text><rect x="122" y="262" width="166" height="30" rx="5"/><text x="205" y="282" text-anchor="middle">tool list</text></g>
  <g class="dg-slab-s"><rect x="122" y="230" width="166" height="26" rx="5"/><text x="205" y="248" text-anchor="middle">question</text><rect x="122" y="186" width="166" height="38" rx="5"/><text x="205" y="210" text-anchor="middle">reasoning</text></g>
  <text x="205" y="366" text-anchor="middle" class="dg-cap">MAIN AGENT</text>
  <g :class="{ 'dg-dim': $clicks >= 3 }">
    <g v-click="1">
      <path d="M300 120 H554" class="dg-line" marker-end="url(#arr-p8)"/>
      <text x="427" y="108" text-anchor="middle">side task</text>
      <IxGlyph kind="agent" :x="663" :y="30" :s="1.6" />
      <rect x="568" y="60" width="190" height="280" rx="12" class="dg-window"/>
      <g class="dg-slab"><rect x="580" y="298" width="166" height="30" rx="5"/><text x="663" y="318" text-anchor="middle">side task</text></g>
      <text x="663" y="366" text-anchor="middle" class="dg-cap">HELPER</text>
    </g>
    <g v-click="2">
      <g class="dg-slab-s"><rect x="580" y="268" width="166" height="24" rx="5"/><text x="663" y="285" text-anchor="middle">search</text><rect x="580" y="212" width="166" height="50" rx="5"/><text x="663" y="242" text-anchor="middle">result</text><rect x="580" y="182" width="166" height="24" rx="5"/><text x="663" y="199" text-anchor="middle">read a file</text><rect x="580" y="126" width="166" height="50" rx="5"/><text x="663" y="156" text-anchor="middle">result</text><rect x="580" y="96" width="166" height="24" rx="5"/><text x="663" y="113" text-anchor="middle">run a query</text><rect x="580" y="72" width="166" height="18" rx="5"/></g>
    </g>
  </g>
  <g v-click="3">
    <path d="M566 252 C 470 252, 400 166, 312 166" class="dg-line v" marker-end="url(#arrv-p8)"/>
    <text x="470" y="282" text-anchor="middle" class="dg-b dg-violet">only a summary</text>
    <g class="dg-slab-v"><rect x="122" y="150" width="166" height="30" rx="5"/><text x="205" y="170" text-anchor="middle">summary</text></g>
  </g>
</svg>

---
layout: default
label: "Patterns"
clicks: 2
---

# Kept outside, pulled in when needed

<!--
Pattern 9: things kept outside the window. Left, the context window of pattern 3 with what is there from the start. Right, a shelf: files (the doc glyph), tools (a toolbox) and documents (a stack of pages), in navy because they belong to the system but sit outside what the agent sees. Click 1: the shelf. Click 2: the agent needs one file, so that file lights violet and a copy lands in the window as a violet slab. Everything else stays on the shelf.

[click] Files, tools and documents stay outside the window.

[click] One is pulled in, only when the task needs it.
-->

<svg class="dg" viewBox="0 0 868 380">
  <defs>
    <marker id="arrv-p9" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
  </defs>
  <text x="135" y="34" text-anchor="middle" class="dg-cap">WHAT THE AGENT SEES</text>
  <rect x="40" y="50" width="190" height="290" rx="12" class="dg-window"/>
  <g class="dg-slab"><rect x="52" y="298" width="166" height="30" rx="5"/><text x="135" y="318" text-anchor="middle">instructions</text><rect x="52" y="262" width="166" height="30" rx="5"/><text x="135" y="282" text-anchor="middle">tool list</text></g>
  <g class="dg-slab-s"><rect x="52" y="230" width="166" height="26" rx="5"/><text x="135" y="248" text-anchor="middle">question</text></g>
  <g v-click="1">
    <text x="610" y="110" text-anchor="middle" class="dg-cap" style="fill:#8a88a3">KEPT OUTSIDE</text>
    <IxGlyph kind="doc" :x="452" :y="186" :s="1.7" />
    <IxGlyph kind="doc" :x="500" :y="186" :s="1.7" />
    <IxGlyph kind="doc" :x="548" :y="186" :s="1.7" />
    <g style="fill:#fff;stroke:#080635;stroke-width:2;stroke-linejoin:round">
      <path d="M626 170 V162 a6 6 0 0 1 6 -6 H652 a6 6 0 0 1 6 6 V170" style="fill:none"/>
      <rect x="604" y="170" width="76" height="40" rx="6"/>
      <path d="M604 186 H680" style="fill:none"/>
      <rect x="716" y="168" width="76" height="40" rx="4"/>
      <rect x="722" y="160" width="76" height="42" rx="4"/>
      <rect x="728" y="152" width="76" height="44" rx="4"/>
    </g>
    <rect x="410" y="212" width="430" height="8" rx="3" style="fill:#e4e3ec;stroke:#b4b2c6;stroke-width:1.5"/>
    <path d="M440 220 L452 236 M810 220 L798 236" class="dg-line g"/>
    <text x="500" y="262" text-anchor="middle">files</text>
    <text x="642" y="262" text-anchor="middle">tools</text>
    <text x="760" y="262" text-anchor="middle">documents</text>
  </g>
  <g v-click="2">
    <IxGlyph kind="doc" tone="violet" :x="500" :y="186" :s="1.7" />
    <path d="M488 150 C 450 80, 320 96, 242 198" class="dg-line v" marker-end="url(#arrv-p9)"/>
    <text x="380" y="88" text-anchor="middle" class="dg-b dg-violet">only when needed</text>
    <g class="dg-slab-v"><rect x="52" y="186" width="166" height="38" rx="5"/><text x="135" y="210" text-anchor="middle">a file</text></g>
  </g>
</svg>

---
layout: default
label: "Patterns"
clicks: 2
---

# Code or judgement

<!--
Pattern 10: code versus judgement, side by side, split by a dashed grey line. Left, CODE: the same input goes through the same script to the same result, three times over, all navy (the system: enforced, every time the same). Right, JUDGEMENT: the same input reaches the model, and the paths fan out; the model picks one, in violet, the others stay grey. One side per click.

[click] What a script does, the same way every time.

[click] What is left to the model to decide.
-->

<svg class="dg" viewBox="0 0 868 380">
  <defs>
    <marker id="arr-p10" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
    <marker id="arrv-p10" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
    <marker id="arrg-p10" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#b4b2c6"/></marker>
  </defs>
  <path d="M434 30 V340" class="dg-line g dash"/>
  <g v-click="1">
    <text x="20" y="40" class="dg-cap">CODE</text>
    <text x="20" y="66" class="dg-b" style="font-size:17px">same way, every time</text>
    <g v-for="y in [130, 205, 280]" :key="y">
      <circle cx="34" :cy="y" r="7" fill="#080635"/>
      <path :d="`M44 ${y} H140`" class="dg-line" marker-end="url(#arr-p10)"/>
      <g class="dg-slab"><rect x="146" :y="y - 22" width="120" height="44" rx="8"/><text x="206" :y="y + 5" text-anchor="middle">script</text></g>
      <path :d="`M266 ${y} H350`" class="dg-line" marker-end="url(#arr-p10)"/>
      <rect x="358" :y="y - 14" width="28" height="28" rx="6" fill="#080635"/>
    </g>
  </g>
  <g v-click="2">
    <text x="476" y="40" class="dg-cap">JUDGEMENT</text>
    <text x="476" y="66" class="dg-b" style="font-size:17px">the model decides, each time</text>
    <circle cx="490" cy="205" r="7" fill="#080635"/>
    <path d="M500 205 H544" class="dg-line" marker-end="url(#arr-p10)"/>
    <IxGlyph kind="agent" :x="586" :y="205" :s="2.2" />
    <path d="M620 205 C 690 205, 720 280, 806 280" class="dg-line g" marker-end="url(#arrg-p10)"/>
    <path d="M620 205 H806" class="dg-line g" marker-end="url(#arrg-p10)"/>
    <path d="M620 205 C 690 205, 720 130, 806 130" class="dg-line v" style="stroke-width:3" marker-end="url(#arrv-p10)"/>
    <circle cx="830" cy="130" r="12" fill="#543edc"/>
    <circle cx="830" cy="205" r="12" style="fill:none;stroke:#b4b2c6;stroke-width:2"/>
    <circle cx="830" cy="280" r="12" style="fill:none;stroke:#b4b2c6;stroke-width:2"/>
  </g>
</svg>

---
layout: default
label: "Patterns"
---

# What one measurement shows

<!--
Pattern 11, the evidence slide: one real chart, as a screenshot, cropped so its headline reads at a glance, in a thin frame with a soft shadow. Under it a generic source label (the kind of source, never a vendor name), the URL goes in the notes. Replace the placeholder div with `<img src="/introduction/NAME.png">` inside the same figure. Never redraw a chart or type its numbers.
-->

<figure class="ix-ev">
  <div class="ix-ev-img">chart screenshot</div>
  <figcaption>Source: a published benchmark</figcaption>
</figure>

---
layout: default
label: "Patterns"
clicks: 1
---

# Back on the map

<!--
Pattern 12, the anchor at a section transition: the map of pattern 4 returns, same geometry, grey, with only the highlight moved. State 01: lit where the last section was. Click 1: the highlight moves to the part the next section is about (`<IxMap grey :lit="[...]" />`, lit driven by $clicks). Nothing else on the slide.

[click] The highlight moves to the next part.
-->

<IxMap grey :lit="[$clicks >= 1 ? 'out' : 'in']" />

---
layout: default
label: "Patterns"
clicks: 2
---

# The trip planner

<!--
Pattern 13, the running example (slides/RUNNING-EXAMPLE.md). Three pieces, copied as they are wherever the trip planner appears, in every chapter.
The "what if" pill: a dashed grey pill at the top right of the drawing (x 784 to 868, y 0 to 24). Once per chapter, on the first slide where the trip planner appears; never on evidence or a general lesson. In an HTML slide use `<span class="ix-pill">what if</span>`.
The trip request card: the head glyph "traveller" and a pale tag (ix-tag with the ix-bar, as in pattern 1) holding the trip request word for word in serif, over two lines. On a callback it turns grey (ix-done on an inner group). Mario's chapters show the same text as `<p class="sm-ask">`.
The itinerary card: a white card (ix-card) with the cap "ITINERARY", the rows "flights", "hotel", "day 1" to "day 4" and, under a rule, "total cost". An empty row is a short dashed grey line. A filled row is a short navy line (a cost bar, no amounts unless the outline gives them). The row that is new at this click is violet; a wrong row is coral, and coral stays the one danger colour of its chapter. The card returns on later slides with the same geometry; only the rows change. Where a slide needs it smaller, scale the whole card uniformly (`<g transform="translate(x y) scale(s)">`), never change its width or row pitch. Two variants in use on the Introduction's first slides: the agent glyph between the trip request card and the itinerary card (slide 1), and a dashed violet frame around the model and the harness with the cap "TRIP PLANNER" (slide 2).

[click] The itinerary, empty: what must come back.

[click] Filled rows in navy; the row that is new now in violet.
-->

<svg class="dg" viewBox="0 0 868 380">
  <g class="ix-pill"><rect x="784" y="0" width="84" height="24" rx="12"/><text x="826" y="16" text-anchor="middle">WHAT IF</text></g>
  <IxGlyph kind="head" :x="44" :y="110" :s="1.8" />
  <text x="44" y="154" text-anchor="middle" class="dg-note">traveller</text>
  <g :class="{ 'ix-done': $clicks > 0 }">
    <rect x="90" y="76" width="390" height="84" rx="8" class="ix-tag"/><rect x="90" y="76" width="4" height="84" class="ix-bar"/>
    <text x="112" y="110" class="dg-serif" style="font-size:20px">Plan a 4-day trip to Lisbon in May</text>
    <text x="112" y="140" class="dg-serif" style="font-size:20px">for two people, for at most 1,500 euro.</text>
  </g>
  <g v-click="1">
    <rect x="550" y="40" width="280" height="300" rx="10" class="ix-card"/>
    <text x="572" y="70" :class="$clicks === 1 ? 'dg-cap dg-violet' : 'dg-cap'">ITINERARY</text>
    <g>
      <text x="572" y="106">flights</text><text x="572" y="138">hotel</text><text x="572" y="170">day 1</text>
      <text x="572" y="202">day 2</text><text x="572" y="234">day 3</text><text x="572" y="266">day 4</text>
      <text x="572" y="320">total cost</text>
    </g>
    <path d="M572 290 H808" class="dg-line g"/>
    <g class="dg-line g dash" v-if="$clicks < 2">
      <path d="M664 102 H790"/><path d="M664 134 H790"/><path d="M664 166 H790"/><path d="M664 198 H790"/>
      <path d="M664 230 H790"/><path d="M664 262 H790"/><path d="M664 316 H790"/>
    </g>
  </g>
  <g v-click="2">
    <g class="dg-line"><path d="M664 102 H724"/><path d="M664 134 H754"/><path d="M664 166 H696"/><path d="M664 198 H688"/><path d="M664 230 H704"/><path d="M664 262 H684"/></g>
    <text x="664" y="320" class="dg-b dg-violet">within 1,500 euro</text>
  </g>
</svg>
