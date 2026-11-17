---
layout: default
outline: 15
label: 'Four moves'
clicks: 5
---

# Four moves

<svg class="dg" viewBox="0 0 868 380">
  <defs>
    <marker id="arrv-15" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
    <marker id="arrg-15" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#b4b2c6"/></marker>
  </defs>
  <text x="434" y="36" text-anchor="middle" class="dg-cap">CONTEXT WINDOW</text>
  <rect x="344" y="50" width="180" height="232" rx="12" class="dg-window" style="stroke:#b4b2c6"/>
  <g class="dg-slab-s"><rect x="356" y="244" width="156" height="28" rx="5"/><text x="434" y="263" text-anchor="middle">instructions</text><rect x="356" y="212" width="156" height="28" rx="5"/><text x="434" y="231" text-anchor="middle">tool list</text><rect x="356" y="186" width="156" height="22" rx="5"/><text x="434" y="202" text-anchor="middle">question</text></g>
  <g v-for="s in [{ k: 'b', t: 'tool result', on: true, y: $clicks >= 3 ? 162 : $clicks >= 2 ? 110 : 86, h: $clicks >= 3 ? 20 : 34, v: $clicks === 3, txt: $clicks < 3 }, { k: 'a', t: $clicks >= 3 ? 'summary' : 'tool result', on: true, y: $clicks >= 3 ? 162 : $clicks >= 2 ? 148 : 124, h: $clicks >= 3 ? 20 : 34, v: $clicks === 3, txt: true }, { k: 'p', t: 'piece it needs', on: $clicks >= 1, y: $clicks >= 3 ? 138 : $clicks >= 2 ? 86 : 62, h: 20, v: $clicks === 1, txt: true }, { k: 's', t: 'short result', on: $clicks >= 4, y: 114, h: 20, v: $clicks === 4, txt: true }].filter(s => s.on)" :key="s.k" :class="s.v ? 'dg-slab-v' : 'dg-slab-s'">
    <rect x="356" width="156" rx="4" :style="{ y: s.y + 'px', height: s.h + 'px', transition: 'y 0.5s, height 0.5s' }"/>
    <text v-if="s.txt" x="434" y="0" text-anchor="middle" :style="{ transform: `translateY(${s.y + s.h / 2 + 4.5}px)`, fontSize: s.h <= 22 ? '13px' : '15px', transition: 'transform 0.5s' }">{{ s.t }}</text>
  </g>
  <g :class="$clicks >= 2 ? 'dg-slab-v' : 'dg-slab-s'" :style="{ transform: $clicks >= 2 ? 'translate(156px, 60px) scale(0.3)' : 'none', transformOrigin: '434px 172px', opacity: $clicks >= 2 ? 0 : 1, transition: 'transform 0.7s, opacity 0.7s' }"><rect x="356" y="162" width="156" height="20" rx="4"/><text x="434" y="176.5" text-anchor="middle" style="font-size:13px">plan</text></g>
  <g v-if="$clicks === 3"><path v-for="x in [404, 464]" :key="x" :d="`M${x} 66 V122`" class="dg-line v" marker-end="url(#arrv-15)"/></g>
  <g v-click="1">
    <IxGlyph v-for="d in [[104, 176], [140, 176], [104, 214], [140, 214], [176, 214], [104, 252], [140, 252], [176, 252]]" :key="d.join()" kind="doc" tone="grey" :x="d[0]" :y="d[1]" :s="1.2" />
    <IxGlyph kind="doc" :tone="$clicks === 1 ? 'violet' : 'grey'" :x="176" :y="176" :s="1.2" />
    <path :d="`M182 156 C 214 90, 290 ${[72, 72, 96, 148, 148, 148][$clicks]}, 334 ${[72, 72, 96, 148, 148, 148][$clicks]}`" style="transition: d 0.5s" :class="$clicks === 1 ? 'dg-line v' : 'dg-line g'" :marker-end="$clicks === 1 ? 'url(#arrv-15)' : 'url(#arrg-15)'"/>
    <text x="140" y="306" text-anchor="middle" class="dg-b" :style="{ fill: $clicks === 1 ? '#543edc' : $clicks === 5 ? '#080635' : '#8a88a3', fontSize: '17px' }">Load it just in time</text>
    <text x="140" y="326" text-anchor="middle" class="dg-note">your documents and data</text>
  </g>
  <g v-click="2">
    <path d="M530 172 C 552 172, 556 226, 566 226" :class="$clicks === 2 ? 'dg-line v' : $clicks === 3 ? 'dg-line v dash' : 'dg-line g'" :marker-end="$clicks === 2 || $clicks === 3 ? 'url(#arrv-15)' : 'url(#arrg-15)'"/>
    <IxGlyph kind="doc" :tone="$clicks === 2 || $clicks === 3 ? 'violet' : 'grey'" :x="590" :y="226" :s="1.6" />
    <text x="618" y="222" class="dg-b" :style="{ fill: $clicks === 2 ? '#543edc' : $clicks === 5 ? '#080635' : '#8a88a3', fontSize: '17px' }">Write it outside</text>
    <text x="618" y="242" class="dg-note">the plan goes to a file</text>
  </g>
  <g v-click="3">
    <text x="548" y="306" class="dg-b" :style="{ fill: $clicks === 3 ? '#543edc' : $clicks === 5 ? '#080635' : '#8a88a3', fontSize: '17px' }">Shrink what is there</text>
    <text x="548" y="326" class="dg-note">summary can go to the file</text>
  </g>
  <g v-click="4">
    <path d="M530 78 H640" :class="$clicks === 4 ? 'dg-line v dash' : 'dg-line g dash'" :marker-end="$clicks === 4 ? 'url(#arrv-15)' : 'url(#arrg-15)'"/>
    <rect x="650" y="56" width="130" height="84" rx="12" class="dg-window" :style="{ stroke: $clicks === 4 ? '#543edc' : '#b4b2c6' }"/>
    <g :class="$clicks === 4 ? 'dg-slab-v' : 'dg-slab-s'"><rect v-for="y in [118, 104, 90, 76, 62]" :key="y" x="662" :y="y" width="106" height="10" rx="3"/></g>
    <IxGlyph kind="agent" :tone="$clicks === 4 ? 'violet' : 'grey'" :x="806" :y="98" :s="1.1" />
    <path d="M646 124 H536" :class="$clicks === 4 ? 'dg-line v' : 'dg-line g'" :marker-end="$clicks === 4 ? 'url(#arrv-15)' : 'url(#arrg-15)'"/>
    <text x="715" y="164" text-anchor="middle" class="dg-b" :style="{ fill: $clicks === 4 ? '#543edc' : $clicks === 5 ? '#080635' : '#8a88a3', fontSize: '17px' }">Isolate it</text>
    <text x="715" y="184" text-anchor="middle" class="dg-note">a second agent reads</text>
  </g>
  <g v-click="5">
    <text x="24" y="44" class="dg-serif dg-violet">More of what</text>
    <text x="24" y="72" class="dg-serif dg-violet">the task needs</text>
    <text x="548" y="34" class="dg-serif dg-violet">Less of what it doesn’t</text>
  </g>
</svg>

<!--
What follows holds for any agent, so this window has general labels: the instructions, the tool list, the question, the agent's plan for its next steps, and two tool results. For the trip planner, the question is the trip request, and the tool results are search results. The window is close to full, and you can do four things to it.

[click] Load it just in time. Your documents, your tables and anything newer than the model's training stay outside the window. When a step needs a piece, only that piece comes in. This move adds to the window.

[click] Write it outside. The agent's plan leaves the window and goes to a file. In the file it doesn't sink into the middle of the pile, and it doesn't count against the limit. The pile drops.

[click] Shrink what is there. The two old tool results become one short summary, and the pile drops further. The summary can also be written to the same file, so a later step can read it back.

[click] Isolate it. Work that needs a lot of reading goes to a second agent with a window of its own. Only a short result comes back to ours.

[click] So loading just in time brings in more of what the task needs, and the other three keep out what it doesn't. Some moves you build into the harness, for example shrinking the pile when it gets near the limit. Others the model makes itself, by calling a tool you gave it, such as a search or a tool that writes a note. You decide which moves your agent has. Two of them repair the trip planner at the end of this part, and the other two come back later in the course.
-->
