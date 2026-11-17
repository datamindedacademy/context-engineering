<script setup lang="ts">
// Interactive fixed-size chunker. The presenter moves the sliders.
// Chunks of a document that is not yet retrieved are neutral (faded and track
// alternate); the key fact underline is the one accent of the slide.
import { computed, ref } from 'vue'

const props = withDefaults(defineProps<{
  text: string
  fact?: string
  size?: number
  overlap?: number
  minSize?: number
  maxSize?: number
  controls?: boolean
}>(), { size: 20, overlap: 0, minSize: 6, maxSize: 40, controls: true })

const size = ref(props.size)
const overlap = ref(props.overlap)
const maxOverlap = computed(() => Math.max(0, Math.floor(size.value / 2)))
const ov = computed(() => Math.min(overlap.value, maxOverlap.value))

const norm = (w: string) => w.toLowerCase().replace(/[^\p{L}\p{N}%-]/gu, '')
const words = computed(() => props.text.trim().split(/\s+/))

const chunks = computed(() => {
  const n = words.value.length
  const stride = Math.max(1, size.value - ov.value)
  const res: { start: number, end: number }[] = []
  for (let s = 0; s < n; s += stride) {
    res.push({ start: s, end: Math.min(n, s + size.value) })
    if (s + size.value >= n) break
  }
  return res
})

const factRange = computed(() => {
  if (!props.fact) return null
  const f = props.fact.trim().split(/\s+/).map(norm)
  const w = words.value.map(norm)
  for (let i = 0; i + f.length <= w.length; i++) {
    if (f.every((x, j) => w[i + j] === x)) return { start: i, end: i + f.length }
  }
  return null
})

const view = computed(() => words.value.map((word, i) => {
  const inChunks = chunks.value.map((c, ci) => (i >= c.start && i < c.end ? ci : -1)).filter(c => c >= 0)
  const startOf = chunks.value.findIndex(c => c.start === i)
  const fact = !!factRange.value && i >= factRange.value.start && i < factRange.value.end
  return {
    word, fact, startOf,
    cls: inChunks.length > 1 ? 'both' : inChunks[0] % 2 === 0 ? 'even' : 'odd',
  }
}))

const status = computed(() => {
  const r = factRange.value
  if (!r) return ''
  const whole = chunks.value.findIndex(c => c.start <= r.start && c.end >= r.end)
  if (whole >= 0) return `✓ Key fact intact in chunk ${whole + 1}`
  const hit = chunks.value.map((c, ci) => (c.start < r.end && c.end > r.start ? ci + 1 : 0)).filter(Boolean)
  return `✗ Key fact split over chunks ${hit[0]} and ${hit[hit.length - 1]}`
})
</script>

<template>
  <div class="ce-chunker" :class="{ static: !controls }">
    <div v-if="controls" class="ce-ch-controls">
      <label>Chunk size <b>{{ size }} words</b>
        <input v-model.number="size" type="range" :min="minSize" :max="maxSize" step="1">
      </label>
      <label>Overlap <b>{{ ov }} words</b>
        <input v-model.number="overlap" type="range" min="0" :max="maxOverlap" step="1">
      </label>
    </div>
    <p class="ce-ch-text">
      <template v-for="(w, i) in view" :key="i">
        <span v-if="w.startOf >= 0" class="ce-ch-start">{{ w.startOf + 1 }}</span><span class="ce-ch-word" :class="[w.cls, { fact: w.fact }]">{{ w.word }}{{ ' ' }}</span>
      </template>
    </p>
    <div v-if="status" class="ce-ch-status">{{ status }}</div>
  </div>
</template>

<style scoped>
.ce-chunker { display: flex; flex-direction: column; gap: 12px; }
.ce-ch-controls { display: flex; gap: 40px; font-size: 20px; color: var(--ce-ink); }
.ce-ch-controls label { display: flex; align-items: center; gap: 12px; font-weight: 600; color: var(--ce-muted); }
.ce-ch-controls b { color: var(--ce-ink); font-weight: 700; min-width: 96px; }
.ce-ch-controls input { width: 180px; height: 20px; accent-color: var(--ce-ink); }
.ce-ch-text { font-size: 24px !important; line-height: 1.7 !important; margin: 0 !important; }
.ce-chunker.static .ce-ch-text { font-size: 28px !important; }
.ce-ch-word { padding: 3px 0; white-space: pre-wrap; }
.ce-ch-word.even { background: var(--ce-faded); }
.ce-ch-word.odd { background: var(--ce-track); }
.ce-ch-word.both { background: repeating-linear-gradient(135deg, var(--ce-faded) 0 6px, var(--ce-track) 6px 12px); }
.ce-ch-word.fact { font-weight: 700; box-shadow: inset 0 -3px 0 var(--ce-accent); }
.ce-ch-start {
  display: inline-block;
  border-left: 3px solid var(--ce-ink);
  padding: 0 6px 0 5px;
  margin-right: 0;
  font-size: 18.4px;
  font-weight: 700;
  line-height: 1.3;
  color: var(--ce-ink);
  background: var(--ce-white);
}
.ce-ch-status {
  align-self: flex-start;
  background: var(--ce-surface);
  border-radius: 6px;
  padding: 6px 14px;
  font-size: 22px;
  font-weight: 600;
  color: var(--ce-ink);
}
</style>
