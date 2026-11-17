---
layout: default
outline: 4
label: 'How a skill loads'
clicks: 3
---

# A skill is a folder

<svg class="dg" viewBox="0 0 868 380">
  <path d="M40 46 V40 a4 4 0 0 1 4 -4 H58 L64 42 H84 a4 4 0 0 1 4 4 V64 a4 4 0 0 1 -4 4 H44 a4 4 0 0 1 -4 -4 Z" style="fill:#e8e8f0;stroke:#080635;stroke-width:2;stroke-linejoin:round"/>
  <text x="102" y="60" class="dg-b" style="font-size:19px">trip-planning/</text>
  <g v-click="1">
    <path d="M64 76 V104 H90" class="dg-line g"/>
    <IxGlyph kind="doc" :tone="$clicks === 1 ? 'violet' : 'navy'" :x="112" :y="104" :s="1.1" />
    <text x="134" y="110" class="dg-b" style="font-size:17px">SKILL.md</text>
    <g :class="{ 'ix-done': $clicks > 1 }">
      <rect x="610" y="84" width="240" height="40" rx="6" class="ix-tag"/><rect x="610" y="84" width="4" height="40" class="ix-bar"/>
      <text x="628" y="109" class="dg-b">metadata and procedure</text>
    </g>
  </g>
  <g v-click="2">
    <path d="M64 104 V244 M64 150 H90 M64 196 H90 M64 244 H90" class="dg-line g"/>
    <IxGlyph kind="doc" :tone="$clicks === 2 ? 'violet' : 'navy'" :x="112" :y="150" :s="1.1" />
    <IxGlyph kind="doc" :tone="$clicks === 2 ? 'violet' : 'navy'" :x="112" :y="196" :s="1.1" />
    <IxGlyph kind="doc" :tone="$clicks === 2 ? 'violet' : 'navy'" :x="112" :y="244" :s="1.1" />
    <text x="134" y="156" class="dg-b" style="font-size:17px">itinerary-format.md</text>
    <text x="134" y="202" class="dg-b" style="font-size:17px">multi-city.md</text>
    <text x="134" y="250" class="dg-b" style="font-size:17px">children.md</text>
    <text x="330" y="156" class="dg-note">the format of the itinerary</text>
    <text x="330" y="202" class="dg-note">only for trips with more than one city</text>
    <text x="330" y="250" class="dg-note">only for trips with children</text>
    <path d="M590 138 h8 V256 h-8" class="dg-line g"/>
    <g :class="{ 'ix-done': $clicks > 2 }">
      <rect x="610" y="177" width="240" height="40" rx="6" class="ix-tag"/><rect x="610" y="177" width="4" height="40" class="ix-bar"/>
      <text x="628" y="202" class="dg-b">resources</text>
    </g>
  </g>
  <g v-click="3">
    <path d="M64 244 V292 H90" class="dg-line g"/>
    <rect x="98" y="280" width="28" height="24" rx="4" :style="{ fill: '#fff', stroke: $clicks === 3 ? '#543edc' : '#080635', strokeWidth: 2 }"/>
    <path d="M105 288 L110 292 L105 296 M114 297 H120" :style="{ fill: 'none', stroke: $clicks === 3 ? '#543edc' : '#080635', strokeWidth: 1.6, strokeLinecap: 'round' }"/>
    <text x="134" y="298" class="dg-b" style="font-size:17px">scripts/</text>
    <path d="M112 306 V322 H130" class="dg-line g"/>
    <text x="138" y="327" class="dg-b" style="font-size:15px">budget_check.py</text>
    <text x="330" y="327" class="dg-note">adds up the costs</text>
    <rect x="610" y="278" width="240" height="40" rx="6" class="ix-tag"/><rect x="610" y="278" width="4" height="40" class="ix-bar"/>
    <text x="628" y="303" class="dg-b">scripts</text>
  </g>
</svg>

<p class="sm-src">Agent Skills specification (agentskills.io), 2026</p>

<!--
On disk, the drawer is a folder. The Agent Skills specification defines a skill as a folder with a SKILL.md file. Source: https://agentskills.io/specification. Here is the trip planner's folder, trip-planning.

[click] First, SKILL.md. Its top lines are the metadata: the name and the description. Under them comes the planning procedure. The format calls this part the instructions; in this course that word stays for the text at the start of every context.

[click] Next to it, three more files: the itinerary format, a file only for trips to more than one city, and a file only for trips with children. These are resources: files that SKILL.md points to, read only when a trip needs them. That keeps SKILL.md short. Two of the five sections, the planning steps and adding up the costs, are now in SKILL.md. The other three each get their own file.

[click] And a folder called scripts, with code in the skill that the agent can run. It holds one script, budget_check.py, which adds up the costs. The agent runs it with a tool that runs code, which the harness gives it in this chapter. We come back to why that step is code later in the chapter. Open SKILL.md. The first lines are the most important ones.
-->
