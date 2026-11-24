<!-- The RAG chapter's anchor: one pipeline with five numbered knobs (rag/outline.md, "The anchor: RagPipe"). Pages use it and never copy its SVG.
  Large (default): sized by its wrapper (viewBox 700 x 244), every label; the part added at the current stage is violet (not with grey). Once lit > 0 the arrow labels, the arc label and the caps hide (the room saw them on 4 and 6). Small: the corner version, about 252 x 58, placed top right by the component itself, all grey, knob numbers only.
  knob: 0-5, the knob drawn violet (0: none). lit: knobs 1..lit are drawn (default 0 large, 5 small); drawn knobs other than `knob` are navy in large mode, grey in small mode.
  stage: 0-3, large only (0 question -> generator -> answer; 1 + retriever and travel documents; 2 + passages and the top arc; 3 + the caps Retrieve, Augment, Generate, with a violet RAG left of them when not grey).
  halves: the two half caps, grey with `grey`, else navy; halves="violet" draws them violet (the click where they are said). grey: boxes, arrows and labels grey; knobs keep their colours.
  bare: large only; no arrow labels, no arc label, no Retrieve/Augment/Generate caps, and the viewBox ends under the doc stack (700 x 214), for a smaller callback (6). Box labels and the half caps stay.
  Large-mode knobs: 4 at the generator's top-right corner, 8 units clear (the top arc ends on the left third of the generator's top edge); 5 under the generator -> answer arrow, centred on it. -->
<script setup lang="ts">
import { computed, useId } from 'vue'
const p = withDefaults(defineProps<{ knob?: number, lit?: number, small?: boolean, stage?: number, halves?: boolean | 'violet', grey?: boolean, bare?: boolean }>(), { knob: 0, lit: undefined, stage: 3, halves: false })
const V = '#543edc', N = '#080635', G = '#b4b2c6', GT = '#8a88a3'
const id = `rp-${useId()}`
const st = computed(() => p.small ? 3 : p.stage)
const litN = computed(() => p.lit ?? (p.small ? 5 : 0))
const off = computed(() => p.small || p.grey)
const line = computed(() => off.value ? G : N)
const ink = computed(() => off.value ? GT : N)
const fade = (on: boolean) => ({ opacity: on ? 1 : 0, transition: 'opacity 0.4s' })
// the part added at the current stage is violet ("look here now"), navy one stage later
const isNew = (s: number) => !off.value && p.stage === s
const lc = (s: number) => isNew(s) ? V : line.value
const tc = (s: number) => isNew(s) ? V : ink.value
const mk = (s: number) => `url(#${id}${isNew(s) ? 'v' : 'a'})`
const tr = { transition: 'fill 0.4s, stroke 0.4s' }
// once knobs are drawn, the arrow labels and caps step back (hidden)
const quiet = computed(() => !p.small && (litN.value > 0 || p.bare))
// the main row
const Y = 104
// knobs: centre, label and label anchor (large mode only shows labels)
const KNOBS = [
  { n: 1, x: 300, y: Y + 80, label: ['easy to search'], lx: 320, ly: Y + 85, la: 'start' },
  { n: 2, x: 140, y: Y, label: ['the right direction'], lx: 140, ly: 76, la: 'middle' },
  { n: 3, x: 448, y: Y, label: ['only relevant passages'], lx: 405, ly: Y + 32, la: 'middle' },
  { n: 4, x: 571, y: Y - 41, label: ['the right goal'], lx: 590, ly: Y - 36, la: 'start' },
  { n: 5, x: 583, y: Y + 22, label: ['a relevant', 'answer'], lx: 656, ly: Y + 42, la: 'middle' },
]
// in the corner the circles are larger: knob 4 sits higher to clear knob 5, and knob 5 stays on its arrow
const kx = (k: { n: number, x: number }) => p.small && k.n === 4 ? 548 : p.small && k.n === 5 ? 584 : k.x
const ky = (k: { n: number, y: number }) => p.small && k.n === 4 ? 58 : p.small && k.n === 5 ? Y : k.y
const shown = (n: number) => n <= litN.value || n === p.knob
const kFill = (n: number) => n === p.knob ? V : p.small ? '#fff' : N
const kStroke = (n: number) => n === p.knob ? V : p.small ? G : '#fff'
const kText = (n: number) => n === p.knob || !p.small ? '#fff' : GT
const halfC = computed(() => p.halves === 'violet' ? V : off.value ? GT : N)
const halfL = computed(() => p.halves === 'violet' ? V : off.value ? G : N)
const sw = computed(() => p.small ? 4 : 2)
const bw = computed(() => p.small ? 4 : 1.5)
</script>

<template>
  <div :style="small ? { position: 'absolute', top: '110px', right: '56px', width: '252px' } : { width: '100%' }">
    <svg class="dg" :viewBox="small ? '-14 28 728 180' : bare ? '0 0 700 214' : '0 0 700 244'" style="display: block; width: 100%; height: auto">
      <defs>
        <marker :id="id + 'a'" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" :style="{ fill: line }" /></marker>
        <marker :id="id + 'v'" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" style="fill: #543edc" /></marker>
      </defs>
      <!-- the two half caps -->
      <g v-if="!small" :style="fade(!!halves)">
        <text x="0" y="13" class="dg-cap" :style="{ fill: halfC, fontSize: '14px' }">FIND THE MOST RELEVANT PASSAGES</text>
        <path d="M0 22 H470" :style="{ fill: 'none', stroke: halfL, strokeWidth: 1.5 }" />
        <text x="700" y="13" text-anchor="end" class="dg-cap" :style="{ fill: halfC, fontSize: '14px' }">MAKE GOOD USE OF THEM</text>
        <path d="M492 22 H700" :style="{ fill: 'none', stroke: halfL, strokeWidth: 1.5 }" />
      </g>
      <!-- question and answer -->
      <rect x="0" :y="Y - 20" width="88" height="40" rx="8" :style="{ fill: '#fff', stroke: line, strokeWidth: bw }" />
      <text v-if="!small" x="44" :y="Y + 5" text-anchor="middle" :style="{ fill: ink }">question</text>
      <rect x="612" :y="Y - 20" width="88" height="40" rx="8" :style="{ fill: '#fff', stroke: line, strokeWidth: bw }" />
      <text v-if="!small" x="656" :y="Y + 5" text-anchor="middle" :style="{ fill: ink }">answer</text>
      <!-- stage 0: the question straight to the generator -->
      <path :d="`M88 ${Y} H500`" :style="{ ...fade(st === 0), fill: 'none', stroke: line, strokeWidth: sw }" :marker-end="`url(#${id}a)`" />
      <!-- the generator and the way out -->
      <IxGlyph kind="agent" :x="530" :y="Y" :s="2.2" :tone="off ? 'grey' : 'navy'" />
      <text v-if="!small" x="530" :y="Y + 48" text-anchor="middle" class="dg-b" :style="{ fill: ink }">generator</text>
      <path :d="`M560 ${Y} H606`" :style="{ fill: 'none', stroke: line, strokeWidth: sw }" :marker-end="`url(#${id}a)`" />
      <!-- stage 1: the retriever and the travel documents -->
      <g :style="fade(st >= 1)">
        <path :d="`M88 ${Y} H190`" :style="{ ...tr, fill: 'none', stroke: lc(1), strokeWidth: sw }" :marker-end="mk(1)" />
        <path :d="`M310 ${Y} H500`" :style="{ ...tr, fill: 'none', stroke: lc(1), strokeWidth: sw }" :marker-end="mk(1)" />
        <rect x="194" :y="Y - 24" width="116" height="48" rx="8" :style="{ ...tr, fill: isNew(1) ? '#ece9fc' : off ? '#efeef4' : '#e8e8f0', stroke: lc(1), strokeWidth: bw }" />
        <text v-if="!small" x="252" :y="Y + 5" text-anchor="middle" class="dg-b" :style="{ ...tr, fill: tc(1) }">retriever</text>
        <path :d="`M236 ${Y + 26} V${Y + 56}`" :style="{ ...tr, fill: 'none', stroke: lc(1), strokeWidth: sw }" :marker-end="mk(1)" />
        <path :d="`M268 ${Y + 56} V${Y + 26}`" :style="{ ...tr, fill: 'none', stroke: lc(1), strokeWidth: sw }" :marker-end="mk(1)" />
        <g :style="{ ...tr, fill: '#fff', stroke: lc(1), strokeWidth: bw, strokeLinejoin: 'round' }">
          <rect x="216" :y="Y + 70" width="64" height="30" rx="4" />
          <rect x="220" :y="Y + 65" width="64" height="30" rx="4" />
          <rect x="224" :y="Y + 60" width="64" height="30" rx="4" />
        </g>
        <g v-if="!small">
          <g :style="fade(!quiet)">
            <text x="224" :y="Y + 50" text-anchor="end" style="font-size:14px" :style="{ ...tr, fill: tc(1) }">find the k closest</text>
            <text x="282" :y="Y + 50" style="font-size:14px" :style="{ ...tr, fill: tc(1) }">top-k passages</text>
          </g>
          <text x="206" :y="Y + 90" text-anchor="end" class="dg-b" :style="{ ...tr, fill: tc(1) }">travel documents</text>
        </g>
      </g>
      <!-- stage 2: the passages and the top arc -->
      <g :style="fade(st >= 2)">
        <g :style="{ ...tr, fill: '#fff', stroke: lc(2), strokeWidth: small ? 3 : 1.5 }">
          <rect x="352" :y="Y - 15" width="26" height="18" rx="3" />
          <rect x="357" :y="Y - 10" width="26" height="18" rx="3" />
          <rect x="362" :y="Y - 5" width="26" height="18" rx="3" />
        </g>
        <path :d="`M44 ${Y - 22} C 44 26, 516 26, 516 ${Y - 32}`" :style="{ ...tr, fill: 'none', stroke: lc(2), strokeWidth: sw }" :marker-end="mk(2)" />
        <g v-if="!small" :style="fade(!quiet)">
          <text x="370" :y="Y - 24" text-anchor="middle" style="font-size:14px" :style="{ ...tr, fill: tc(2) }">passages</text>
          <text x="287" y="62" text-anchor="middle" style="font-size:14px" :style="{ ...tr, fill: tc(2) }">question</text>
        </g>
      </g>
      <!-- stage 3: the three caps, and RAG beside them (not in the grey callbacks) -->
      <g v-if="!small" :style="fade(st >= 3 && !quiet)">
        <text v-if="!grey" x="180" y="238" text-anchor="end" class="dg-b" style="font-size:17px; fill: #543edc">RAG</text>
        <text x="252" y="238" text-anchor="middle" class="dg-cap" style="font-size:14px">RETRIEVE</text>
        <text x="370" y="238" text-anchor="middle" class="dg-cap" style="font-size:14px">AUGMENT</text>
        <text x="530" y="238" text-anchor="middle" class="dg-cap" style="font-size:14px">GENERATE</text>
      </g>
      <!-- the five knobs -->
      <g v-for="k in KNOBS" :key="k.n" :style="fade(shown(k.n))">
        <circle :cx="kx(k)" :cy="ky(k)" :r="small ? 27 : 13" :style="{ fill: kFill(k.n), stroke: kStroke(k.n), strokeWidth: small ? 4 : 2.5, transition: 'fill 0.4s, stroke 0.4s' }" />
        <text :x="kx(k)" :y="ky(k) + (small ? 13 : 5)" text-anchor="middle" class="dg-b" :style="{ fill: kText(k.n), fontSize: small ? '38px' : '14px', transition: 'fill 0.4s' }">{{ k.n }}</text>
        <g v-if="!small">
          <text v-for="(t, i) in k.label" :key="i" :x="k.lx" :y="k.ly + i * 18" :text-anchor="k.la" class="dg-b" :style="{ fill: k.n === knob ? V : N, transition: 'fill 0.4s' }">{{ t }}</text>
        </g>
      </g>
    </svg>
  </div>
</template>
