---
layout: default
outline: 14
label: 'In the agent'
clicks: 4
---

# The agent decides when to search

<svg class="dg" viewBox="0 0 868 380">
  <defs>
    <marker id="arrg-r14" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#b4b2c6"/></marker>
    <marker id="arr-r14" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
    <marker id="arrv-r14" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
  </defs>
  <g class="ix-done">
    <IxGlyph kind="head" tone="grey" :x="36" :y="150" :s="2" />
    <text x="36" y="198" text-anchor="middle" class="dg-note">traveller</text>
    <text x="119" y="124" text-anchor="middle">trip request</text>
    <text x="119" y="188" text-anchor="middle">itinerary</text>
    <IxGlyph kind="agent" tone="grey" :x="204" :y="150" :s="2.6" />
    <text x="204" y="210" text-anchor="middle" class="dg-b">model</text>
    <text x="270" y="48" text-anchor="middle">asks for a tool</text>
    <text x="270" y="268" text-anchor="middle">tool result</text>
    <text x="288" y="146" text-anchor="middle" class="dg-serif" style="font-size:18px">again</text>
    <text x="288" y="168" text-anchor="middle" class="dg-serif" style="font-size:18px">and again</text>
  </g>
  <g class="dg-line g">
    <path d="M70 138 H168" marker-end="url(#arrg-r14)"/>
    <path d="M168 164 H70" marker-end="url(#arrg-r14)"/>
    <path d="M228 120 C 262 56, 304 52, 334 78" marker-end="url(#arrg-r14)"/>
    <path d="M334 222 C 304 248, 262 244, 228 182" marker-end="url(#arrg-r14)"/>
  </g>
  <rect x="340" y="56" width="240" height="190" rx="16" class="dg-frame"/>
  <text x="340" y="46" class="dg-cap">HARNESS</text>
  <g class="dg-slab-s">
    <rect x="352" y="72" width="100" height="28" rx="6"/><text x="402" y="91" text-anchor="middle" style="font-size:14px">file tool</text>
    <rect x="352" y="108" width="100" height="28" rx="6"/><text x="402" y="127" text-anchor="middle" style="font-size:14px">runs code</text>
    <rect x="352" y="144" width="100" height="28" rx="6"/><text x="402" y="163" text-anchor="middle" style="font-size:14px">subagents</text>
    <rect x="470" y="72" width="98" height="28" rx="6"/><text x="519" y="91" text-anchor="middle" style="font-size:14px">clients</text>
  </g>
  <path d="M568 86 H604" class="dg-line g"/>
  <rect x="604" y="46" width="264" height="80" rx="12" class="dg-frame"/>
  <text x="616" y="66" class="dg-cap">MCP SERVERS</text>
  <text x="616" y="90" style="font-size:14px;fill:#8a88a3">flights · hotels · calendar</text>
  <text x="616" y="112" style="font-size:14px;fill:#8a88a3">weather · maps</text>
  <g v-click="1">
    <g class="dg-slab-s"><rect x="470" y="186" width="98" height="28" rx="6"/><text x="519" y="205" text-anchor="middle" style="font-size:14px">client</text></g>
    <path d="M568 200 H616" class="dg-line g"/>
    <g :class="$clicks === 1 ? 'dg-slab-v' : 'dg-slab'">
      <rect x="616" y="180" width="240" height="46" rx="8"/>
      <text x="736" y="199" text-anchor="middle" style="font-size:14px;font-weight:700">search_travel_documents</text>
      <text x="736" y="217" text-anchor="middle" style="font-size:14px;font-weight:700">(query)</text>
    </g>
    <text x="736" y="245" text-anchor="middle" class="dg-note">the five knobs, inside</text>
  </g>
  <g v-click="2">
    <rect x="604" y="150" width="264" height="104" rx="12" :style="{ fill: 'none', stroke: $clicks === 2 ? '#543edc' : '#080635', strokeWidth: 2, transition: 'stroke 0.4s' }"/>
    <text x="616" y="170" class="dg-cap" :style="{ fill: $clicks === 2 ? '#543edc' : '#080635' }">MCP SERVER</text>
    <IxGlyph kind="doc" :tone="$clicks === 2 ? 'violet' : 'navy'" :x="140" :y="268" :s="1.5" />
    <path d="M148 246 L170 186" class="dg-line" :class="{ v: $clicks === 2 }" :marker-end="$clicks === 2 ? 'url(#arrv-r14)' : 'url(#arr-r14)'"/>
    <text x="118" y="264" text-anchor="end" class="dg-b" :style="{ fill: $clicks === 2 ? '#543edc' : '#080635' }">planning skill</text>
    <text x="118" y="284" text-anchor="end" class="dg-note">when to search</text>
  </g>
  <g v-click="3">
    <g :style="{ fill: $clicks === 3 ? '#543edc' : '#8a88a3', transition: 'fill 0.4s' }">
      <text x="604" y="286" class="dg-serif" style="fill:inherit;font-size:22px">1</text>
      <text x="628" y="284" class="dg-b" style="fill:inherit">past trips: what we liked</text>
      <text x="604" y="314" class="dg-serif" style="fill:inherit;font-size:22px">2</text>
      <text x="628" y="312" class="dg-b" style="fill:inherit">saved guides: that area</text>
      <text x="604" y="342" class="dg-serif" style="fill:inherit;font-size:22px">3</text>
      <text x="628" y="340" class="dg-b" style="fill:inherit">hotel search, in that area</text>
    </g>
  </g>
  <g v-click="4">
    <text x="0" y="326" class="dg-b dg-violet" style="font-size:17px">Search results are tool results.</text>
    <text x="0" y="350" class="dg-b dg-violet" style="font-size:17px">They spend budget too.</text>
  </g>
</svg>

<!--
The loop of the Introduction comes back, in grey: the traveller, the trip request, the model, asking for a tool, the tool result, the harness, the itinerary. The harness holds what the earlier chapters gave the agent: the file tool, the tool that runs code, the subagents, and one client for each of the five MCP servers outside it.

[click] The whole pipeline becomes one tool, search_travel_documents, with the query as its input. The five knobs sit inside it. It runs outside the harness, and one new client inside the harness connects to it.

[click] Like the five providers, the tool sits behind an MCP server. The server runs the search, and the planning skill says when to search. The planning procedure gets one new line: before you choose a hotel, search the travel documents for earlier trips to this city.

[click] Now the itinerary question runs as a chain. The agent searches the past trips and finds "We loved the area below the castle" and "Small family hotel, we walked everywhere". The first search follows the link from the last Lisbon trip to the area below the castle. It searches the saved guides for that area. It runs the hotel search in that area. It drafts day 2 uphill, checks the draft against the note "too many hills", and swaps the day. The plain pipeline searched once. Here the agent rewrites the query, searches again and picks the source, so knobs two and five are now its own decisions. A fixed pipeline is still the right choice for a question-and-answer assistant with one source.

[click] Search results are tool results, and they spend budget. Five searches of 20 passages put 100 passages in the window. Return compact results, or hand a long search to a subagent, which the trip planner already has. The hotel and map reviews are tool results too: the subagent that runs the hotel search returns a shortlist and leaves the reviews behind. [speaker: optional pointer to the RAG workshop that wraps a vector store in an MCP server] The search now runs on its own, and whatever the index holds can reach the window. What happens when a stranger can add documents to an index?
-->
