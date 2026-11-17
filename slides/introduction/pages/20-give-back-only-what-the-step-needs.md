---
layout: default
outline: 20
label: 'Whatever you use'
clicks: 3
---

# Give back only what the step needs

<svg class="dg" viewBox="0 0 868 380">
  <defs>
    <marker id="arr-21" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
    <marker id="arrv-21" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
    <marker id="arrg-21" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#b4b2c6"/></marker>
  </defs>
  <text x="434" y="36" text-anchor="middle" class="dg-cap">CONTEXT WINDOW</text>
  <rect x="344" y="50" width="180" height="232" rx="12" class="dg-window" style="stroke:#b4b2c6"/>
  <g class="dg-slab-s"><rect x="356" y="244" width="156" height="28" rx="5"/><text x="434" y="263" text-anchor="middle">instructions</text><rect x="356" y="212" width="156" height="28" rx="5"/><text x="434" y="231" text-anchor="middle">tool list</text><rect x="356" y="184" width="156" height="24" rx="5"/><text x="434" y="201" text-anchor="middle">question</text></g>
  <g :class="$clicks >= 1 ? 'dg-slab-v' : 'dg-slab-s'">
    <rect x="356" :y="[62, 132, 150, 156][$clicks]" width="156" :height="[118, 48, 30, 24][$clicks]" rx="5"/>
    <text x="434" :y="[126, 161, 170, 173][$clicks]" text-anchor="middle">{{ ['everything it has', 'matching rows', 'short form', 'the count'][$clicks] }}</text>
  </g>
  <rect x="600" y="190" width="240" height="136" rx="8" class="ix-tag"/><rect x="600" y="190" width="4" height="136" class="ix-bar" style="fill:#b4b2c6"/>
  <text x="624" y="220" class="dg-b" style="font-size:17px">get_orders</text>
  <text x="624" y="252" class="dg-cap">FILTER</text>
  <text x="712" y="252" :class="$clicks === 1 ? 'dg-b dg-violet' : $clicks ? '' : 'dg-note'">{{ $clicks >= 1 ? 'one customer' : 'none' }}</text>
  <text x="624" y="280" class="dg-cap">LIMIT</text>
  <text x="712" y="280" :class="$clicks === 1 ? 'dg-b dg-violet' : $clicks ? '' : 'dg-note'">{{ $clicks >= 1 ? '20 rows, paged' : 'none' }}</text>
  <text x="624" y="308" class="dg-cap">FORMAT</text>
  <text x="712" y="308" :class="$clicks === 2 ? 'dg-b dg-violet' : $clicks > 2 ? '' : 'dg-note'">{{ $clicks >= 2 ? 'concise' : 'full' }}</text>
  <path v-if="$clicks < 3" :d="`M592 250 C 562 250, 566 ${[121, 156, 165][$clicks]}, 530 ${[121, 156, 165][$clicks]}`" :class="['dg-line', $clicks ? 'v' : 'g']" :marker-end="$clicks ? 'url(#arrv-21)' : 'url(#arrg-21)'"/>
  <g v-click="1">
    <text x="320" y="104" text-anchor="end" :class="$clicks === 1 ? 'dg-b dg-violet' : 'dg-b'" :style="{ fill: $clicks > 1 ? '#8a88a3' : undefined }">filtered, limited</text>
    <text x="320" y="126" text-anchor="end" class="dg-note">a page at a time</text>
  </g>
  <g v-click="2">
    <text x="320" y="164" text-anchor="end" class="dg-note">one provider's example</text>
    <text x="320" y="196" text-anchor="end" class="dg-b" :style="{ fontSize: '20px', fill: $clicks === 2 ? '#543edc' : '#8a88a3' }">~⅓ of the tokens</text>
    <text x="320" y="218" text-anchor="end" class="dg-note">in the concise form</text>
  </g>
  <g v-click="3">
    <rect x="600" y="60" width="240" height="70" rx="8" class="ix-tag"/><rect x="600" y="60" width="4" height="70" class="ix-bar" style="fill:#080635"/>
    <g transform="translate(630 95)" class="dg-line"><path d="M-6 -6 L0 0 L-6 6 M4 6 H12"/></g>
    <text x="656" y="90" class="dg-b" style="font-size:17px">code</text>
    <text x="656" y="112" class="dg-note">count, sort, check</text>
    <path d="M720 186 V140" class="dg-line" marker-end="url(#arr-21)"/>
    <path d="M592 95 C 562 95, 566 168, 530 168" class="dg-line v" marker-end="url(#arrv-21)"/>
    <text x="320" y="262" text-anchor="end" class="dg-b dg-violet">only the answer</text>
    <text x="320" y="284" text-anchor="end" class="dg-note">the rows stay outside</text>
  </g>
</svg>

<!--
The second thing: what comes back. Whatever a tool returns goes into the window, and it stays there for every later turn. Here a tool hands back everything it has, and it fills the window.

[click] So shape what comes back. Filter it to what the step asked for, limit how much, and hand it over a page at a time. Hand over the folder, not the whole cabinet. In practice that is a setting on the tool: a filter, and a default limit, say twenty rows, with the next page when the agent asks for it. One coding tool caps every tool response at twenty-five thousand tokens by default.

[click] Let the agent ask for a short form, too. In one provider's own example, a tool that could answer in a concise form used about a third of the tokens. And a result that is still too big goes to a file, with only a reference in the window, as we saw when writing outside it.

[click] Some work doesn't need the model at all: counting, sorting, checking a format. That goes in code. Code does it the same way every time, the rows stay outside, and only the answer comes in. One provider's guidance sums it up for every part of the context: keep it informative, yet tight. Here is something for Monday: pick your noisiest tool, look at what one call returns, and ask how much of it the next step actually used. But how tight is right for your agent? You can't know that in advance.
-->
