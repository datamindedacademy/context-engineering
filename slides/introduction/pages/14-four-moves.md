---
layout: default
outline: 14
label: 'Four strategies'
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
  <g class="dg-slab-s"><rect x="356" y="244" width="156" height="28" rx="5"/><text x="434" y="263" text-anchor="middle">instructions</text><rect x="356" y="212" width="156" height="28" rx="5"/><text x="434" y="231" text-anchor="middle">tool list</text></g>
  <g v-for="s in [{ t: 'question', on: true, y: $clicks >= 3 ? 190 : 184, h: $clicks >= 3 ? 18 : 24, v: false }, { t: 'result', on: true, y: $clicks >= 3 ? 168 : $clicks >= 2 ? 138 : 114, h: $clicks >= 3 ? 18 : 42, v: false }, { t: 'piece it needs', on: $clicks >= 1, y: $clicks >= 3 ? 146 : $clicks >= 2 ? 116 : 92, h: 18, v: $clicks === 1 }, { t: 'short result', on: $clicks >= 4, y: 126, h: 16, v: $clicks === 4 }].filter(s => s.on)" :key="s.t" :class="s.v ? 'dg-slab-v' : 'dg-slab-s'">
    <rect x="356" width="156" rx="4" :style="{ y: s.y + 'px', height: s.h + 'px', transition: 'y 0.5s, height 0.5s' }"/>
    <text x="434" y="0" text-anchor="middle" :style="{ transform: `translateY(${s.y + s.h / 2 + (s.h < 20 ? 4.5 : 5)}px)`, fontSize: s.h < 20 ? '13px' : '15px', transition: 'transform 0.5s' }">{{ s.t }}</text>
  </g>
  <g :class="$clicks >= 2 ? 'dg-slab-v' : 'dg-slab-s'" :style="{ transform: $clicks >= 2 ? 'translate(132px, -94px)' : 'none', opacity: $clicks >= 2 ? 0 : 1, transition: 'transform 0.6s, opacity 0.6s' }"><rect x="356" y="160" width="156" height="20" rx="4"/><text x="434" y="175" text-anchor="middle" style="font-size:13px">plan</text></g>
  <g v-click="1">
    <IxGlyph v-for="d in [[104, 176], [140, 176], [104, 214], [140, 214], [176, 214], [104, 252], [140, 252], [176, 252]]" :key="d.join()" kind="doc" tone="grey" :x="d[0]" :y="d[1]" :s="1.2" />
    <IxGlyph kind="doc" :tone="$clicks === 1 ? 'violet' : 'grey'" :x="176" :y="176" :s="1.2" />
    <path d="M182 156 C 214 88, 290 102, 334 102" :class="$clicks === 1 ? 'dg-line v' : 'dg-line g'" :marker-end="$clicks === 1 ? 'url(#arrv-15)' : 'url(#arrg-15)'"/>
    <text x="140" y="304" text-anchor="middle" class="dg-b" :style="{ fill: $clicks === 1 || $clicks === 5 ? '#543edc' : '#8a88a3', fontSize: '17px' }">Load it just in time</text>
  </g>
  <g v-click="2">
    <IxGlyph kind="doc" :tone="$clicks === 2 ? 'violet' : 'grey'" :x="566" :y="76" :s="1.4" />
    <text x="590" y="82" class="dg-b" :style="{ fill: $clicks === 2 || $clicks === 5 ? '#543edc' : '#8a88a3', fontSize: '17px' }">Write it outside</text>
  </g>
  <g v-click="3">
    <g v-if="$clicks === 3"><path v-for="x in [404, 464]" :key="x" :d="`M${x} 104 V136`" class="dg-line v" marker-end="url(#arrv-15)"/></g>
    <text x="548" y="124" class="dg-b" :style="{ fill: $clicks === 3 || $clicks === 5 ? '#543edc' : '#8a88a3', fontSize: '17px' }">Shrink what is there</text>
  </g>
  <g v-click="4">
    <path d="M532 250 H640" :class="$clicks === 4 ? 'dg-line v dash' : 'dg-line g dash'" :marker-end="$clicks === 4 ? 'url(#arrv-15)' : 'url(#arrg-15)'"/>
    <rect x="650" y="180" width="130" height="102" rx="12" class="dg-window" :style="{ stroke: $clicks === 4 ? '#543edc' : '#b4b2c6' }"/>
    <g class="dg-slab-s"><rect v-for="y in [260, 245, 230, 215, 200, 185]" :key="y" x="662" :y="y" width="106" height="12" rx="3"/></g>
    <path d="M648 200 C 600 200, 586 134, 538 134" :class="$clicks === 4 ? 'dg-line v' : 'dg-line g'" :marker-end="$clicks === 4 ? 'url(#arrv-15)' : 'url(#arrg-15)'"/>
    <text x="715" y="310" text-anchor="middle" class="dg-b" :style="{ fill: $clicks === 4 || $clicks === 5 ? '#543edc' : '#8a88a3', fontSize: '17px' }">Isolate it</text>
  </g>
  <g v-click="5">
    <text x="24" y="44" class="dg-serif dg-violet">More of what</text>
    <text x="24" y="72" class="dg-serif dg-violet">the task needs</text>
    <text x="548" y="44" class="dg-serif dg-violet">Less of what it doesn't</text>
  </g>
</svg>

<!--
Here is the window again, with its stack. Each move is something you do to this one picture.

[click] First: load it just in time. Everything the model never saw in training, your documents, your tables, anything newer than its training, stays outside the window. Only the piece a step needs comes in, when the step needs it.

[click] Second: write it outside. The agent's own plan leaves the pile and goes to a file, where it doesn't sink and doesn't count against the limit.

[click] Third: shrink what is there. When the pile grows anyway, press it down.

[click] Fourth: isolate it. Work that needs a lot of reading fills a second window, and only a short result comes back to ours.

[click] The first move brings in more of what the task needs. The other three keep out what it doesn't. Who makes the moves? Some you build into the harness, like shrinking the pile as it gets near the limit. Others the model makes itself, by calling a tool you gave it: a search, writing a note. Either way, you decide which moves your agent has. These are strategies, not products: other people give these four jobs other names, and every technology you meet later in this course is one of them, or a few together. One at a time, then, starting with the data the model has never seen.
-->
