<!-- The context window, as in the Subagents and MCP chapters: a white frame with the cap CONTEXT WINDOW above it, filled with slabs from the floor up.
  Use it inside <svg class="dg">; never draw the window by hand. Order of the slabs, bottom up: instructions, tool list, ticket, then what the slide adds (tool calls, tool results, the reply).
  x, y, w, h: the frame (330, 30, 210, 310). cap: the caption above it ('CONTEXT WINDOW'; '' for none). muted: grey frame (a callback).
  slabs: bottom up, 4 apart, 12 in from the sides and 8 up from the floor. Each slab: { label, sub, h, tone, at, hi, gap, size, mono }.
    label: one string or one per line. sub: a second, smaller line (13px). h: height (26). size: font size (15). mono: label in monospace.
    tone: navy (the system: instructions, tool list) | soft (default: ticket, tool calls, tool results) | violet | coral (danger only).
    at: the click where it drops into the window, violet at that click, then its tone. Without at it is there from the start.
    hi: a click or a list of clicks where it is violet. gap: extra space under it. muted: grey text (done).
  Slot `slab` (props i, box, now, past): drawn inside slab i, so it drops and appears with it (rows, a mark).
  Default slot (props s: the slab boxes bottom up { x, y, w, h }, frame): drawn on top, for brackets and notes beside a slab. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'

type Slab = {
  label?: string | string[], sub?: string, h?: number, size?: number, mono?: boolean,
  tone?: 'navy' | 'soft' | 'violet' | 'coral', at?: number, hi?: number | number[], gap?: number, muted?: boolean,
}
const p = withDefaults(defineProps<{ x?: number, y?: number, w?: number, h?: number, cap?: string, muted?: boolean, slabs?: Slab[] }>(), {
  x: 330, y: 30, w: 210, h: 310, cap: 'CONTEXT WINDOW', slabs: () => [],
})
const { clicks, now, past } = useDg()

const boxes = computed(() => {
  let floor = p.y + p.h - 8
  return p.slabs.map((s) => {
    const sh = s.h ?? 26
    floor -= s.gap ?? 0
    const box = { x: p.x + 12, y: floor - sh, w: p.w - 24, h: sh }
    floor = box.y - 4
    return box
  })
})
const toneOf = (s: Slab) => {
  const hi = s.hi == null ? [] : Array.isArray(s.hi) ? s.hi : [s.hi]
  if ((s.at != null && now(s.at)) || hi.includes(clicks.value)) return 'violet'
  return s.tone ?? 'soft'
}
const drop = (s: Slab) => (s.at == null ? undefined : {
  transform: clicks.value >= s.at ? 'none' : 'translateY(-36px)', transition: 'transform 0.5s ease-out',
})
const textStyle = (s: Slab, sz: number) => ({ fontSize: `${sz}px`, ...(s.mono ? { fontFamily: 'ui-monospace, Menlo, monospace' } : {}), ...(s.muted ? { fill: '#8a88a3' } : {}) })
</script>

<template>
  <g>
    <text v-if="cap" :x="x + w / 2" :y="y - 10" text-anchor="middle" class="dg-cap">{{ cap }}</text>
    <rect :x="x" :y="y" :width="w" :height="h" rx="12" class="dg-window" :style="muted ? { stroke: '#b4b2c6' } : undefined" />
    <template v-for="(s, i) in slabs" :key="i">
      <DgStep :at="s.at ?? 0" :appear="s.at != null">
        <g :style="drop(s)">
          <DgSlab :x="boxes[i].x" :y="boxes[i].y" :w="boxes[i].w" :h="boxes[i].h" :tone="toneOf(s)">
            <template v-if="s.label != null && s.sub == null">
              <text v-for="(l, j) in (Array.isArray(s.label) ? s.label : [s.label])" :key="j" :x="boxes[i].x + boxes[i].w / 2"
                :y="Math.round(boxes[i].y + (boxes[i].h - ((Array.isArray(s.label) ? s.label.length : 1) - 1) * ((s.size ?? 15) + 5)) / 2 + (s.size ?? 15) * 0.35 + j * ((s.size ?? 15) + 5))"
                text-anchor="middle" :style="textStyle(s, s.size ?? 15)">{{ l }}</text>
            </template>
            <template v-else-if="s.label != null">
              <text :x="boxes[i].x + boxes[i].w / 2" :y="Math.round(boxes[i].y + boxes[i].h / 2 - 3)" text-anchor="middle" :style="textStyle(s, s.size ?? 15)">{{ s.label }}</text>
              <text :x="boxes[i].x + boxes[i].w / 2" :y="Math.round(boxes[i].y + boxes[i].h / 2 + 15)" text-anchor="middle" :style="textStyle(s, 13)">{{ s.sub }}</text>
            </template>
            <slot name="slab" :i="i" :box="boxes[i]" :now="s.at != null && now(s.at)" :past="s.at != null && past(s.at)" />
          </DgSlab>
        </g>
      </DgStep>
    </template>
    <slot :s="boxes" :frame="{ x, y, w, h }" />
  </g>
</template>
