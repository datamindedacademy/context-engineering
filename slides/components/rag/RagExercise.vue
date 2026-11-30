<!-- RAG, "Exercise: give the support agent a search". The lead-up to the exercise (exercises/1-rag/README.md), in HTML, in the exercise form shared with the Skills chapter's exercise slide (SkillExercise, same layout, same parts) and the number style of "Workshop setup". Left: the ticket (cap, the customer's words in serif) and what makes it hard (a coral tag, one bold line). Right: the five steps, one row each: a violet serif number, a small drawing of the chapter, a few words (a file for the notebook; the window with its instructions full; the search; a search inside a tool box; the window with one short passage). Under both: what to watch in the viewer, a tag with the path and the command that opens it, and one grey line. Rewritten 29 November 2026: fewer words, the steps drawn; what each step does is in the notes.
  State 01: the ticket and its tag. Clicks: 1 the steps (cap violet at this click); 2 the viewer tag (violet bar at this click, navy after). Each earlier part keeps its colours: the slide builds up.
  diagram: ticket { cap, text, file (optional, a path in monospace under the text), tag (one line, optional) }, steps { cap, from (the number of the first row, default 1), rows: [{ icon: notebook | stuffed | search | tool | repair | chunk | vector | index, text }] }, viewer { main, cmd, note }. Since 30 November 2026 the notebook has its own slide in the same form ("Notebook: build a search by hand": the four steps of the notebook, icons chunk, vector, index, repair), and this slide starts at step 2. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
const MONO = 'ui-monospace, Menlo, monospace'
const N = '#080635', V = '#543edc'
</script>

<template>
  <div style="display: grid; grid-template-columns: 0.9fr 1.1fr; gap: 44px; margin-top: 4px; align-items: start">
    <!-- the ticket, and what makes it hard or what tests it -->
    <div style="min-width: 0">
      <div class="sm-cap">{{ t.ticket.cap }}</div>
      <p style="font-family: 'El Messiri', Georgia, serif; font-weight: 700; font-size: 22px; line-height: 1.3; color: #080635; margin: 8px 0 16px">{{ t.ticket.text }}</p>
      <code v-if="t.ticket.file" style="display: inline-block; background: #f3f3f7; border-radius: 6px; padding: 6px 10px; margin-bottom: 16px" :style="{ fontFamily: MONO, fontSize: '15px', color: N }">{{ t.ticket.file }}</code>
      <div v-if="t.ticket.tag" class="sm-tag sm-coral"><b>{{ t.ticket.tag }}</b></div>
      <template v-if="t.tests">
        <div class="sm-cap">{{ t.tests.cap }}</div>
        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 8px; margin-top: 8px">
          <span v-for="(id, i) in t.tests.ids" :key="i" style="background: #f3f3f7; border-radius: 6px; padding: 6px 10px; white-space: nowrap" :style="{ fontFamily: MONO, fontSize: '14px', color: N }">{{ id }}</span>
        </div>
      </template>
    </div>

    <!-- the steps, each with a small drawing of the chapter -->
    <div v-click="1" style="min-width: 0">
      <div class="sm-cap" :style="{ color: now(1) ? V : undefined }">{{ t.steps.cap }}</div>
      <div v-for="(r, i) in t.steps.rows" :key="i" style="display: grid; grid-template-columns: 22px 48px 1fr; gap: 14px; align-items: center; padding: 6px 0; border-bottom: 1px solid #e4e3ec">
        <b style="font-family: 'El Messiri', Georgia, serif; font-size: 22px; line-height: 1; color: #543edc">{{ i + (t.steps.from ?? 1) }}</b>
        <svg class="dg" viewBox="0 0 48 36" style="width: 48px; height: 36px">
          <!-- notebook: a file -->
          <IxGlyph v-if="r.icon === 'notebook'" kind="doc" :x="24" :y="18" :s="1.15" />
          <!-- the window, its instructions full -->
          <g v-else-if="r.icon === 'stuffed'">
            <rect x="14" y="2" width="20" height="32" rx="4" class="dg-window" />
            <rect x="17" y="7" width="14" height="24" rx="2" style="fill:#e8e8f0; stroke:#080635; stroke-width:1.2" />
            <rect v-for="k in 4" :key="k" x="19.5" :y="7 + k * 4.6" width="9" height="1.8" rx="0.9" style="fill:#8a88a3" />
          </g>
          <!-- the window, five procedures in its instructions -->
          <g v-else-if="r.icon === 'five'">
            <rect x="14" y="2" width="20" height="32" rx="4" class="dg-window" />
            <rect x="17" y="9" width="14" height="22" rx="2" style="fill:#e8e8f0; stroke:#080635; stroke-width:1.2" />
            <rect v-for="k in 5" :key="k" x="19" :y="8 + k * 4" width="10" height="2.6" rx="1" style="fill:#fff; stroke:#080635; stroke-width:0.6" />
          </g>
          <!-- a search -->
          <g v-else-if="r.icon === 'search'">
            <circle cx="21" cy="15" r="8" style="fill:none; stroke:#080635; stroke-width:2.5" />
            <path d="M27 21 l8 8" style="stroke:#080635; stroke-width:3; stroke-linecap:round" />
          </g>
          <!-- your own tool: a search inside a tool box -->
          <g v-else-if="r.icon === 'tool'">
            <rect x="5" y="7" width="38" height="22" rx="5" style="fill:#e8e8f0; stroke:#080635; stroke-width:1.5" />
            <circle cx="22" cy="16.5" r="5" style="fill:none; stroke:#543edc; stroke-width:2" />
            <path d="M25.5 20 l4.5 4.5" style="stroke:#543edc; stroke-width:2.2; stroke-linecap:round" />
          </g>
          <!-- a repaired result: one short passage in the window -->
          <g v-else-if="r.icon === 'repair'">
            <rect x="14" y="2" width="20" height="32" rx="4" class="dg-window" />
            <rect x="17" y="24" width="14" height="6" rx="1.5" style="fill:#e8e8f0; stroke:#080635; stroke-width:1" />
            <rect x="17" y="16" width="14" height="6" rx="1.5" style="fill:#ece9fc; stroke:#543edc; stroke-width:1.2" />
          </g>
          <!-- chunking: a page cut into three chunks -->
          <g v-else-if="r.icon === 'chunk'">
            <rect v-for="k in 3" :key="k" x="12" :y="-6 + k * 10.5" width="24" height="8" rx="2" style="fill:#e8e8f0; stroke:#080635; stroke-width:1.2" />
          </g>
          <!-- embedding: a vector -->
          <text v-else-if="r.icon === 'vector'" x="24" y="23" text-anchor="middle" class="dg-b" :style="{ fontFamily: MONO, fontSize: '11px' }">[···]</text>
          <!-- the index: chunks as points -->
          <g v-else-if="r.icon === 'index'">
            <rect x="8" y="3" width="32" height="30" rx="5" style="fill:#f3f3f7; stroke:#080635; stroke-width:1.2" />
            <circle v-for="(c, k) in [[15, 11], [20, 15], [31, 12], [28, 24], [16, 26], [33, 26]]" :key="k" :cx="c[0]" :cy="c[1]" r="2.2" :style="{ fill: k === 3 ? '#543edc' : '#080635' }" />
          </g>
          <!-- the skill folder -->
          <path v-else-if="r.icon === 'folder'" d="M7 9 H19 L22 12.5 H41 V30 H7 Z" style="fill:#fff; stroke:#080635; stroke-width:2; stroke-linejoin:round" />
          <!-- the description: the front matter of SKILL.md, its description line marked -->
          <g v-else-if="r.icon === 'desc'">
            <rect x="9" y="4" width="30" height="28" rx="3" class="ix-card" style="stroke:#080635" />
            <rect x="13" y="10" width="14" height="2.4" rx="1" style="fill:#8a88a3" />
            <rect x="13" y="16" width="22" height="3" rx="1" style="fill:#543edc" />
            <rect x="13" y="23" width="18" height="2.4" rx="1" style="fill:#8a88a3" />
          </g>
          <!-- a step moves out to a reference -->
          <g v-else-if="r.icon === 'ref'">
            <IxGlyph kind="doc" :x="12" :y="18" :s="0.85" />
            <path d="M21 18 H28" style="stroke:#080635; stroke-width:1.8" />
            <path d="M27 15 L31 18 L27 21 Z" style="fill:#080635" />
            <IxGlyph kind="doc" :x="38" :y="18" :s="0.85" tone="violet" />
          </g>
          <!-- a script: the code box -->
          <g v-else-if="r.icon === 'script'">
            <rect x="7" y="8" width="34" height="20" rx="5" style="fill:#e8e8f0; stroke:#080635; stroke-width:1.5" />
            <text x="24" y="22.5" text-anchor="middle" class="dg-b" :style="{ fontFamily: MONO, fontSize: '12px' }">{ }</text>
          </g>
        </svg>
        <span style="font-size: 18px; line-height: 1.3; color: #080635">{{ r.text }}</span>
      </div>
    </div>
  </div>

  <!-- what to watch -->
  <div v-click="2" style="margin-top: 18px">
    <div class="sm-tag" :class="{ 'sm-navy': !now(2) }">
      <b style="display: flex; justify-content: space-between; align-items: baseline; gap: 16px">
        <span>{{ t.viewer.main }}</span>
        <code :style="{ fontFamily: MONO, fontSize: '15px', fontWeight: 400, color: N, background: 'none' }">{{ t.viewer.cmd }}</code>
      </b>
      <span>{{ t.viewer.note }}</span>
    </div>
  </div>
</template>
