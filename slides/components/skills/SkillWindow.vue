<!-- Skills, the chapter's window: the support agent's context window (DgWindow) with what the chapter puts in it. Used by "The instructions grow", "One procedure per ticket", "Three levels", "A script runs outside the window" and later slides.
  Use it inside <svg class="dg">. Bottom up: the instructions, then procs (each procedure pasted into the instructions: a tall navy slab) or descs (each skill's description: a thin navy slab, mono), then the tool list, the ticket, then more (what the slide adds: a tool call, a procedure, a reference, a script's output).
  x, y, w, h, cap: the frame, as DgWindow. muted: the base slabs, procs and descs grey (a callback); more keeps its own tones.
  base: [instructions, tool list, ticket]. procs, descs: strings, or DgWindow slabs ({ label, hi, at, ... }). procH (28), descH (18): their heights. more: DgWindow slabs.
  Default slot: { s, frame, ix } with s the slab boxes bottom up (as DgWindow), ix: { procs, descs (lists of indexes into s), tools, ticket, more (index of the first slab of more) }.
  diagram: none of its own; the slide component passes the words. -->
<script setup lang="ts">
import { computed } from 'vue'

type Slab = Record<string, any>
const p = withDefaults(defineProps<{
  x?: number, y?: number, w?: number, h?: number, cap?: string, muted?: boolean,
  base: string[], procs?: (string | Slab)[], descs?: (string | Slab)[], procH?: number, descH?: number, more?: Slab[],
}>(), { x: 330, y: 30, w: 210, h: 310, cap: 'CONTEXT WINDOW', procs: () => [], descs: () => [], procH: 28, descH: 18, more: () => [] })

const grey = (s: Slab) => (p.muted ? { ...s, tone: 'soft', muted: true } : s)
const norm = (v: string | Slab, d: Slab) => (typeof v === 'string' ? { label: v, ...d } : { ...d, ...v })
const slabs = computed(() => [
  grey({ label: p.base[0], tone: 'navy' }),
  ...p.procs.map((v) => grey(norm(v, { tone: 'navy', h: p.procH }))),
  ...p.descs.map((v) => grey(norm(v, { tone: 'navy', h: p.descH, size: 13, mono: true }))),
  grey({ label: p.base[1], tone: 'navy' }),
  grey({ label: p.base[2], h: 22 }),
  ...p.more,
])
const ix = computed(() => {
  const np = p.procs.length, nd = p.descs.length
  return {
    procs: Array.from({ length: np }, (_, i) => 1 + i),
    descs: Array.from({ length: nd }, (_, i) => 1 + np + i),
    tools: 1 + np + nd, ticket: 2 + np + nd, more: 3 + np + nd,
  }
})
</script>

<template>
  <DgWindow :x="x" :y="y" :w="w" :h="h" :cap="cap" :muted="muted" :slabs="slabs">
    <template #slab="sp"><slot name="slab" v-bind="sp" /></template>
    <template #default="{ s, frame }"><slot :s="s" :frame="frame" :ix="ix" /></template>
  </DgWindow>
</template>
