<!-- RAG, the chapter's pipeline (shared: "Index once, search every time" builds it, "The components you can tune" marks its four components, the Part 2 slides show it small with their component lit). Pages use it and never redraw it.
  Two rows. INDEXING TIME (once, and again when documents change): documents -chunking-> chunks -embedding-> index. SEARCH TIME (on every search): query -embedding-> search (fed by the index) -closest few | refining-> passages -> the context window.
  The four components, with general names: 1 chunking, 2 embedding (on both rows), 3 the search method (the search box reads "search method" once knobs are on), 4 refining (the search-to-passages step: everything done to the results after the search, reranking first; labelled once knobs are on).
  Large (default): sized by its wrapper, viewBox 868 x 320. Small: the corner version, 300 px wide (top 100 px, right 56 px, under a one-line title), placed top right by the component itself (position absolute), all grey, no words, the knob numbers only, the lit component violet.
  lit: chunking | embedding | search | refining: that component violet. knobs: show the four numbered markers, "search method" and "refining" (default false large, true small). knobsAt: the markers appear one per click from this click (1 at knobsAt, 2 at knobsAt + 1, ...), each violet at its click. build: the large picture builds from this click: 0 caps and documents, build chunking and chunks, build + 1 embedding and index, build + 2 the query and the search, build + 3 the passages (each with a grey source dot) and the window; each part is violet at its click and navy after (large only). grey: every part grey (a callback); lit stays violet.
  diagram (optional, defaults in the component): pipeline { indexing, indexingNote, query, queryNote, documents, chunking, chunks, embedding, index, queryBox, search, method: [2 lines], closest, refining, passages, window }. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'

type Comp = 'chunking' | 'embedding' | 'search' | 'refining'
const p = withDefaults(defineProps<{ small?: boolean, lit?: Comp | '', knobs?: boolean, knobsAt?: number, build?: number, grey?: boolean }>(), { lit: '', knobs: undefined })
const { t, now, clicks } = useDg()

const D = {
  indexing: 'INDEXING TIME', indexingNote: 'once, and again when documents change', query: 'SEARCH TIME', queryNote: 'on every search',
  documents: 'documents', chunking: 'chunking', chunks: 'chunks', embedding: 'embedding', index: 'index', queryBox: 'query',
  search: 'search', method: ['search', 'method'], closest: 'closest few', refining: 'refining', passages: 'passages', window: 'CONTEXT WINDOW',
}
const w = computed(() => ({ ...D, ...(t.value.pipeline ?? {}) }))
const showKnobs = computed(() => p.knobs ?? p.small)
const ORDER: Comp[] = ['chunking', 'embedding', 'search', 'refining']
const markerNow = (c: Comp) => p.knobsAt != null && now(p.knobsAt + ORDER.indexOf(c))
const hot = (c: Comp) => p.lit === c || markerNow(c)
const quiet = computed(() => p.grey || p.small)
const tone = (c?: Comp) => (c && hot(c) ? 'violet' : quiet.value ? 'grey' : 'navy')
// a box (index, search): the slab classes of introduction.css, white with a grey outline when quiet; thick strokes in the small version
const boxClass = (c?: Comp) => (c && hot(c) ? 'dg-slab-v' : quiet.value ? '' : 'dg-slab')
const boxStyle = (c?: Comp) => ({ ...(quiet.value && !(c && hot(c)) ? { fill: '#fff', stroke: '#b4b2c6' } : {}), strokeWidth: p.small ? 6 : 1.5 })
const ink = (c?: Comp) => (c && hot(c) ? '#543edc' : quiet.value ? '#8a88a3' : '#080635')
const lbl = (c?: Comp) => ({ fill: ink(c), fontWeight: c && hot(c) ? 700 : undefined })
const B = computed(() => p.build ?? 0)
const stepped = computed(() => p.build != null && !p.small)
const markerShown = (c: Comp) => p.knobsAt == null || clicks.value >= p.knobsAt + ORDER.indexOf(c)
const R = computed(() => (p.small ? 32 : 13))
// build step k is the current click: its parts are violet ("look here now"), navy after; the large build only
const live = (k: number) => stepped.value && now(B.value + k)
const toneK = (k: number, c?: Comp) => (live(k) ? 'violet' : c ? tone(c) : quiet.value ? 'grey' : 'navy')
const lblK = (k: number, c?: Comp) => (live(k) ? { fill: '#543edc', fontWeight: 700 } : lbl(c))
const boxK = (k: number, c?: Comp) => (live(k) ? 'dg-slab-v' : boxClass(c))
// the small version has no words: marker 3 sits in the middle of the search box
const mx = (m: { c: Comp, x: number }) => (p.small && m.c === 'search' ? 450 : m.x)
const my = (m: { c: Comp, y: number }) => (p.small && m.c === 'search' ? 256 : m.y)
const MARKERS: { c: Comp, n: number, x: number, y: number }[] = [
  { c: 'chunking', n: 1, x: 159, y: 96 }, { c: 'embedding', n: 2, x: 353, y: 96 }, { c: 'embedding', n: 2, x: 258, y: 256 },
  { c: 'search', n: 3, x: 400, y: 230 }, { c: 'refining', n: 4, x: 543, y: 256 },
]
</script>

<template>
  <div :style="small ? { position: 'absolute', top: '100px', right: '56px', width: '300px' } : { width: '100%' }">
    <svg class="dg" viewBox="0 0 868 320" style="display: block; width: 100%; height: auto">
      <g v-if="!small">
        <text x="0" y="24" class="dg-cap">{{ w.indexing }}</text>
        <text x="146" y="24" class="dg-note">{{ w.indexingNote }}</text>
        <text x="0" y="186" class="dg-cap">{{ w.query }}</text>
        <text x="118" y="186" class="dg-note">{{ w.queryNote }}</text>
      </g>

      <!-- indexing time: documents -->
      <g>
        <template v-if="!small"><IxGlyph v-for="(d, i) in [[52, 86], [70, 96], [88, 106]]" :key="i" kind="doc" :x="d[0]" :y="d[1]" :s="1.6" :tone="quiet ? 'grey' : 'navy'" /></template>
        <template v-else><rect v-for="(d, i) in [[36, 64], [54, 76], [72, 88]]" :key="i" :x="d[0]" :y="d[1]" width="36" height="44" rx="4" style="fill:#fff; stroke:#b4b2c6; stroke-width:5" /></template>
        <text v-if="!small" x="70" y="148" text-anchor="middle" :style="lbl()">{{ w.documents }}</text>
      </g>
      <DgStep :at="B" :appear="stepped">
        <DgArrow :width="small ? 6 : 2" d="M114 96 H204" :tone="toneK(0, 'chunking')" />
        <text v-if="!small" x="159" y="74" text-anchor="middle" :style="lblK(0, 'chunking')">{{ w.chunking }}</text>
        <g v-for="k in 4" :key="k" :class="live(0) || hot('chunking') ? 'dg-slab-v' : quiet ? '' : 'dg-slab'">
          <rect x="214" :y="66 + (k - 1) * 16" width="92" height="12" rx="3" :style="{ ...(quiet && !hot('chunking') ? { fill: '#fff', stroke: '#b4b2c6' } : {}), strokeWidth: small ? 4 : 1.5 }" />
        </g>
        <text v-if="!small" x="260" y="148" text-anchor="middle" :style="lblK(0)">{{ w.chunks }}</text>
      </DgStep>
      <DgStep :at="B + 1" :appear="stepped">
        <DgArrow :width="small ? 6 : 2" d="M314 96 H392" :tone="toneK(1, 'embedding')" />
        <text v-if="!small" x="353" y="74" text-anchor="middle" :style="lblK(1, 'embedding')">{{ w.embedding }}</text>
        <g :class="boxK(1)"><rect x="400" y="64" width="100" height="64" rx="8" :style="boxStyle()" /></g>
        <circle v-for="(d, i) in [[424, 82], [446, 90], [470, 80], [430, 108], [458, 112], [480, 100], [414, 98], [490, 116]]" :key="i" :cx="d[0]" :cy="d[1]" :r="small ? 6 : 3.5" :style="{ fill: live(1) ? '#543edc' : quiet ? '#b4b2c6' : '#080635' }" />
        <text v-if="!small" x="450" y="148" text-anchor="middle" :style="lblK(1)">{{ w.index }}</text>
      </DgStep>

      <!-- search time -->
      <DgStep :at="B + 2" :appear="stepped">
        <DgTag v-if="!small" :x="20" :y="238" :w="100" :h="36" :lines="w.queryBox" :hi="live(2)" :bar="live(2) ? 'violet' : quiet ? false : 'navy'" />
        <rect v-else x="20" y="238" width="100" height="36" rx="5" style="fill:#fff; stroke:#b4b2c6; stroke-width:5" />
        <DgArrow :width="small ? 6 : 2" d="M124 256 H392" :tone="toneK(2, 'embedding')" />
        <text v-if="!small" x="258" y="234" text-anchor="middle" :style="lblK(2, 'embedding')">{{ w.embedding }}</text>
        <DgArrow :width="small ? 6 : 2" d="M450 158 V222" :tone="toneK(2)" />
        <g :class="boxK(2, 'search')"><rect x="400" y="230" width="100" height="52" rx="8" :style="boxStyle('search')" /></g>
        <template v-if="!small">
          <text v-for="(l, i) in (showKnobs ? w.method : [w.search])" :key="i" x="450" :y="(showKnobs ? 252 : 261) + i * 19" text-anchor="middle" :style="lblK(2, 'search')">{{ l }}</text>
        </template>
      </DgStep>
      <DgStep :at="B + 3" :appear="stepped">
        <DgArrow :width="small ? 6 : 2" d="M504 256 H582" :tone="live(3) ? 'violet' : showKnobs ? tone('refining') : quiet ? 'grey' : 'navy'" />
        <text v-if="!small" x="543" y="234" text-anchor="middle" :style="live(3) ? lblK(3) : showKnobs ? lbl('refining') : lbl()">{{ showKnobs ? w.refining : w.closest }}</text>
        <g v-for="k in 3" :key="k" :class="quiet ? '' : 'dg-slab-v'">
          <rect x="590" :y="234 + (k - 1) * 16" width="80" height="12" rx="3" :style="{ ...(quiet ? { fill: '#fff', stroke: '#b4b2c6' } : {}), strokeWidth: small ? 4 : 1.5 }" />
        </g>
        <circle v-for="k in (small ? 0 : 3)" :key="`src${k}`" cx="660" :cy="240 + (k - 1) * 16" r="3" style="fill:#b4b2c6" />
        <text v-if="!small" x="630" y="308" text-anchor="middle" :style="lblK(3)">{{ w.passages }}</text>
        <DgArrow :width="small ? 6 : 2" d="M676 256 H718" :tone="toneK(3)" />
        <DgWindow :x="726" :y="200" :w="120" :h="112" :cap="small ? '' : w.window" :muted="quiet" :slabs="[
          { h: 12, tone: quiet ? 'soft' : 'navy' }, { h: 12, tone: quiet ? 'soft' : 'navy' }, { h: 10 }, { h: 26, tone: quiet ? 'soft' : 'violet' },
        ]" />
      </DgStep>

      <!-- the four components, numbered -->
      <template v-if="showKnobs">
        <g v-for="(m, i) in MARKERS" :key="i" :style="{ opacity: markerShown(m.c) ? 1 : 0, transition: 'opacity 0.4s' }">
          <circle :cx="mx(m)" :cy="my(m)" :r="R" :style="{ fill: hot(m.c) ? '#543edc' : quiet ? '#fff' : '#080635', stroke: hot(m.c) ? '#543edc' : quiet ? '#b4b2c6' : '#fff', strokeWidth: small ? 5 : 2 }" />
          <text :x="mx(m)" :y="my(m) + (small ? 13 : 5)" text-anchor="middle" class="dg-b" :style="{ fontSize: small ? '38px' : '14px', fill: hot(m.c) || !quiet ? '#fff' : '#8a88a3' }">{{ m.n }}</text>
        </g>
      </template>
    </svg>
  </div>
</template>
