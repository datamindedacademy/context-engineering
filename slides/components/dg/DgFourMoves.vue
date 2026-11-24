<!-- The four moves of context engineering in one picture: one context window, and one mark on a fixed side for each move. Every chapter returns to it. Use it inside <svg class="dg">.
  Large form (default): the 868 x 380 drawing, each move with its name and line beside its mark. Small form (small): the window and the four marks only, no words inside, and the lit moves' names under it.
  The marks: load (left, top): a slab comes into the window from a data stack. write (right, bottom): a slab goes out to a notepad, and a dashed arrow reads it back (small form: the arrow out only). shrink (inside, bracket on the left): three old slabs press into one, their dashed outlines stay. isolate (right, top): a side window with its own agent sends back one slab.
  x, y: large form, the offset of the drawing (0, 0); small form, the top left of the small drawing. s: small form scale (0.3, about 134 x 100, plus the caption).
  lit: a move key or a list ('load' | 'write' | 'shrink' | 'isolate'): those marks violet, the others grey. Without lit, all marks navy. quiet: the lit marks navy instead of violet (a done column, a callback).
  at: large form only: the moves appear one per click from click `at` (load, write, shrink, isolate), each violet at its click, then navy; the old slabs press into one at the shrink click.
  names, lines: each move's name and line (one string or one per line); default: the course's names. base: the floor slabs (instructions, tool list, ticket), large form only. data: the note under the data stack, large form only ('data'). cap: the window cap (CONTEXT WINDOW). caption: small form, the lit moves' names under the drawing (true).
  ticket: the slide form (large form with at, the Introduction's four moves slide): the four moves on the support agent's ticket, in an 868 x 384 drawing with the marks further from the window and larger words, and the window changes with each move. State 01: the floor slabs and the turns so far (two slabs). Click at: load, one slab comes in from the order history; at + 1: write, that slab leaves to the notepad (the case notes); at + 2: shrink, the two turns press into one slab, the case notes read back (dashed arrow); at + 3: isolate, a side window that holds the whole history sends back one slab. The lit move violet; earlier names navy, their marks grey. Beside each mark: the name, its line, and what it does on this ticket. ticket: { doing: [four lines, one string or one per line], history, turns: [2 labels], order, notes, result }. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'

type Key = 'load' | 'write' | 'shrink' | 'isolate'
const KEYS: Key[] = ['load', 'write', 'shrink', 'isolate']
const p = withDefaults(defineProps<{
  x?: number, y?: number, small?: boolean, s?: number, lit?: Key | Key[], quiet?: boolean, at?: number,
  names?: string[], lines?: (string | string[])[], base?: string[], cap?: string, data?: string, caption?: boolean,
  ticket?: { doing: (string | string[])[], history: string, turns: string[], order: string, notes: string, result: string },
}>(), {
  data: 'data',
  x: 0, y: 0, small: false, s: 0.3, caption: true, cap: 'CONTEXT WINDOW',
  names: () => ['Load it just in time', 'Write it outside', 'Shrink what is there', 'Isolate it'],
  lines: () => [['bring in only what', 'the step needs'], ['keep the facts outside,', 'read them back when needed'], ['cut what the window', 'already holds'], ['do it in its own window,', 'take back only the result']],
  base: () => ['instructions', 'tool list', 'ticket'],
})
const { clicks, now } = useDg()

const INK = { v: '#543edc', n: '#080635', g: '#b4b2c6' }
const TEXT = { v: '#543edc', n: '#080635', g: '#8a88a3' }
const SLAB = { v: 'violet', n: 'soft', g: 'soft' } as const
const ROW = { v: 'dg-slab-v', n: 'dg-slab', g: 'dg-slab-s' }

const stepped = computed(() => !p.small && p.at != null)
const litSet = computed(() => (p.lit == null ? null : new Set(Array.isArray(p.lit) ? p.lit : [p.lit])))
const tone = (i: number): 'v' | 'n' | 'g' => {
  if (stepped.value) return now((p.at as number) + i) ? 'v' : 'n'
  if (litSet.value) return litSet.value.has(KEYS[i]) ? (p.quiet ? 'n' : 'v') : 'g'
  return 'n'
}
const arrowTone = (i: number) => ({ v: 'violet', n: 'navy', g: 'grey' } as const)[tone(i)]
const arrived = (i: number) => !stepped.value || clicks.value >= (p.at as number) + i
const lineList = (l: string | string[]) => (Array.isArray(l) ? l : [l])

// the small form: the marks' box in the large drawing's coordinates
const X0 = 206, Y0 = 12, W = 446, H = 334
const outer = computed(() => (p.small ? `translate(${p.x - X0 * p.s} ${p.y - Y0 * p.s}) scale(${p.s})` : `translate(${p.x} ${p.y})`))
const sw = computed(() => (p.small ? 1.3 / p.s : 2))
const captions = computed(() => (p.small && p.caption && litSet.value ? KEYS.map((k, i) => (litSet.value!.has(k) ? p.names[i] : null)).filter(Boolean) as string[] : []))

const floor = computed(() => [
  { label: p.small ? undefined : p.base[0], tone: 'navy' as const },
  { label: p.small ? undefined : p.base[1], tone: 'navy' as const },
  { label: p.small ? undefined : p.base[2], h: 22 },
])
// slabs inside the window (x 346, w 156), from the window's floor up: three old turns, the facts, the loaded slab, the isolated result
const OLD = [228, 206, 184]
const SX = 346, SW = 156
// a slab flies in from its mark at its click (large form with at): from the stack row, from the side window
const fly = (i: number, dx: number, dy: number, k: number) => (stepped.value
  ? { transformBox: 'fill-box', transformOrigin: 'center', transform: arrived(i) ? 'none' : `translate(${dx}px, ${dy}px) scale(${k})`, transition: 'transform 0.8s ease-in-out' }
  : undefined)
// the slide form (ticket): moves from click A, the current move violet, earlier marks grey
const A = computed(() => p.at ?? 1)
const at4 = (i: number) => A.value + i
const wNow = (i: number) => clicks.value === at4(i)
const wIn = (i: number) => clicks.value >= at4(i)
const wInk = (i: number) => (wNow(i) ? INK.v : INK.g)
const wTone = (i: number) => (wNow(i) ? 'violet' : 'grey') as 'violet' | 'grey'
const wName = (i: number) => ({ fontSize: '24px', fill: wNow(i) ? TEXT.v : TEXT.n, transition: 'fill 0.4s' })
const wDoing = (i: number) => ({ fontSize: '16px', fontWeight: wNow(i) ? 700 : 400, fill: wNow(i) ? TEXT.v : '#5f5b78', transition: 'fill 0.4s' })
const wLine = { fontSize: '15px' }
const move = (show: boolean, dx: number, dy: number, k: number, d = 0.7) => ({
  transformBox: 'fill-box', transformOrigin: 'center', transition: `transform ${d}s ease-in-out, opacity ${d}s`,
  transform: show ? 'none' : `translate(${dx}px, ${dy}px) scale(${k})`, opacity: show ? 1 : 0,
})
// the order slab: in from the stack at load, out to the notepad at write
const orderStyle = computed(() => (!wIn(0) ? move(false, -110, 0, 0.45) : wIn(1) ? move(false, 168, 44, 0.45) : move(true, 0, 0, 1)))
const press = (j: number) => ({ transform: arrived(2) ? `translateY(${OLD[0] - OLD[j]}px)` : 'none', opacity: arrived(2) ? 0 : 1, transition: 'transform 0.6s ease-in, opacity 0.3s 0.4s' })
</script>

<template>
  <g v-if="small || !ticket" :class="{ 'dg-4m-small': small }">
    <g :transform="outer">
      <DgWindow :x="334" :y="40" :w="180" :h="300" :cap="small ? '' : cap" :slabs="floor" />

      <!-- shrink: the old turns, pressed into one at the shrink click -->
      <DgSlab :x="SX" :y="OLD[0]" :w="SW" :h="18" :tone="arrived(2) ? SLAB[tone(2)] : 'soft'" />
      <g v-for="j in [1, 2]" :key="j" :style="stepped ? press(j) : { opacity: 0 }">
        <DgSlab :x="SX" :y="OLD[j]" :w="SW" :h="18" tone="soft" />
      </g>
      <g v-if="arrived(2)">
        <rect v-for="j in [1, 2]" :key="'o' + j" :x="SX" :y="OLD[j]" :width="SW" height="18" rx="5" :style="{ fill: 'none', stroke: '#b4b2c6', strokeWidth: 1.5, strokeDasharray: small ? `${3 / s} ${3 / s}` : '4 4' }" />
      </g>
      <!-- write: the facts slab, there from the start -->
      <DgSlab :x="SX" :y="158" :w="SW" :h="20" :tone="arrived(1) ? SLAB[tone(1)] : 'soft'" />

      <!-- 0 load it just in time: a data stack on the left; one slab comes in -->
      <DgStep :at="(at ?? 0) + 0" :appear="stepped">
        <rect x="212" y="84" width="76" height="96" rx="5" style="fill:#efeef4; stroke:none" />
        <rect v-for="r in [0, 1, 2, 4, 5, 6]" :key="r" x="224" :y="94 + r * 12" width="52" height="6" rx="3" style="fill:#d9d8e3; stroke:none" />
        <g :class="ROW[tone(0)]"><rect x="220" y="129" width="60" height="12" rx="3" /></g>
        <DgArrow d="M294 142 H342" :tone="arrowTone(0)" :width="sw" />
        <g :style="fly(0, -174, -7, 0.38)">
          <DgSlab :x="SX" :y="132" :w="SW" :h="20" :tone="SLAB[tone(0)]" />
        </g>
        <template v-if="!small">
          <text x="250" y="74" text-anchor="middle" class="dg-note">{{ data }}</text>
          <text x="196" y="122" text-anchor="end" class="dg-serif" :style="{ fontSize: '20px', fill: TEXT[tone(0)], transition: 'fill 0.4s' }">{{ names[0] }}</text>
          <text v-for="(l, k) in lineList(lines[0])" :key="k" x="196" :y="146 + k * 19" text-anchor="end" class="dg-note">{{ l }}</text>
        </template>
      </DgStep>

      <!-- 1 write it outside: a notepad on the right, out and read back -->
      <DgStep :at="(at ?? 0) + 1" :appear="stepped">
        <rect x="566" y="148" width="80" height="88" rx="8" class="ix-card" :style="tone(1) === 'v' ? { stroke: INK.v } : undefined" />
        <IxGlyph v-if="!small" kind="doc" :x="584" :y="168" :s="0.9" :tone="arrowTone(1)" />
        <rect v-for="r in 3" :key="r" x="578" :y="small ? 160 + r * 16 : 176 + r * 13" width="56" height="6" rx="3" :style="{ fill: tone(1) === 'v' ? '#cacdf9' : '#d9d8e3', stroke: 'none' }" />
        <DgArrow :d="small ? 'M506 168 H560' : 'M506 163 H560'" :tone="arrowTone(1)" :width="sw" />
        <DgArrow v-if="!small" d="M560 176 H508" :tone="arrowTone(1)" dash />
        <template v-if="!small">
          <text x="662" y="182" class="dg-serif" :style="{ fontSize: '20px', fill: TEXT[tone(1)], transition: 'fill 0.4s' }">{{ names[1] }}</text>
          <text v-for="(l, k) in lineList(lines[1])" :key="k" x="662" :y="206 + k * 19" class="dg-note">{{ l }}</text>
        </template>
      </DgStep>

      <!-- 2 shrink what is there: a bracket on the old turns -->
      <DgStep :at="(at ?? 0) + 2" :appear="stepped">
        <path d="M330 184 H322 V246 H330" class="dg-line" :style="{ stroke: INK[tone(2)], strokeWidth: sw, transition: 'stroke 0.4s' }" />
        <template v-if="!small">
          <DgArrow d="M316 196 V208" :tone="arrowTone(2)" />
          <DgArrow d="M316 234 V222" :tone="arrowTone(2)" />
          <text x="302" y="212" text-anchor="end" class="dg-serif" :style="{ fontSize: '20px', fill: TEXT[tone(2)], transition: 'fill 0.4s' }">{{ names[2] }}</text>
          <text v-for="(l, k) in lineList(lines[2])" :key="k" x="302" :y="236 + k * 19" text-anchor="end" class="dg-note">{{ l }}</text>
        </template>
      </DgStep>

      <!-- 3 isolate it: a side window with its own agent; one slab comes back -->
      <DgStep :at="(at ?? 0) + 3" :appear="stepped">
        <IxGlyph kind="agent" :x="606" :y="24" :s="0.8" :tone="arrowTone(3)" />
        <rect x="566" y="40" width="80" height="88" rx="8" class="dg-window" :style="{ stroke: INK[tone(3) === 'g' ? 'g' : 'n'] }" />
        <DgSlab :x="574" :y="106" :w="64" :h="14" :rx="3" tone="soft" />
        <DgSlab :x="574" :y="70" :w="64" :h="32" :rx="3" tone="soft" />
        <DgArrow d="M562 116 H508" :tone="arrowTone(3)" :width="sw" />
        <g :style="fly(3, 182, -54, 0.4)">
          <DgSlab :x="SX" :y="106" :w="SW" :h="20" :tone="SLAB[tone(3)]" />
        </g>
        <template v-if="!small">
          <text x="662" y="76" class="dg-serif" :style="{ fontSize: '20px', fill: TEXT[tone(3)], transition: 'fill 0.4s' }">{{ names[3] }}</text>
          <text v-for="(l, k) in lineList(lines[3])" :key="k" x="662" :y="100 + k * 19" class="dg-note">{{ l }}</text>
        </template>
      </DgStep>
    </g>

    <text v-for="(c, k) in captions" :key="'c' + k" :x="x + (W * s) / 2" :y="y + H * s + 18 + k * 19" text-anchor="middle" class="dg-b dg-violet" style="font-size:14px">{{ c }}</text>
  </g>
  <!-- the slide form: the four moves on the ticket, one per click -->
  <g v-else :transform="`translate(${x} ${y})`">
    <DgWindow :x="350" :y="34" :w="168" :h="342" :cap="cap"
      :slabs="[{ label: base[0], tone: 'navy', h: 28 }, { label: base[1], tone: 'navy', h: 28 }, { label: base[2], h: 28 }]" />

    <!-- the turns so far: pressed into one at shrink -->
    <g v-for="(ty, j) in [244, 212]" :key="'t' + j" :style="move(!wIn(2), 0, 244 - ty, 1, 0.6)">
      <DgSlab :x="362" :y="ty" :w="144" :h="28" tone="soft" :label="ticket.turns[j]" :size="14" muted />
    </g>
    <!-- the order slab: in at load, out to the case notes at write; its outline while it is gone -->
    <rect v-if="clicks === at4(1)" x="362" y="178" width="144" height="30" rx="5" :style="{ fill: 'none', stroke: INK.g, strokeWidth: 1.5, strokeDasharray: '4 4' }" />
    <g :style="orderStyle">
      <DgSlab :x="362" :y="178" :w="144" :h="30" tone="violet" :label="ticket.order" :size="14" />
    </g>
    <!-- shrink: the freed space, then the case notes read back in one slab -->
    <rect v-if="clicks === at4(2)" x="362" y="212" width="144" height="28" rx="5" :style="{ fill: 'none', stroke: INK.g, strokeWidth: 1.5, strokeDasharray: '4 4' }" />
    <g :style="move(wIn(2), 0, -16, 1, 0.6)">
      <DgSlab :x="362" :y="244" :w="144" :h="28" :tone="wNow(2) ? 'violet' : 'soft'" :label="ticket.notes" :size="14" />
    </g>
    <!-- isolate: the side task's result comes back -->
    <g :style="move(wIn(3), 150, -110, 0.45)">
      <DgSlab :x="362" :y="212" :w="144" :h="28" :tone="wNow(3) ? 'violet' : 'soft'" :label="ticket.result" :size="14" />
    </g>

    <!-- 0 load it just in time: the order history on the left; one row comes in -->
    <DgStep :at="at4(0)">
      <text x="286" y="94" text-anchor="middle" class="dg-note" style="font-size:15px">{{ ticket.history }}</text>
      <rect x="252" y="104" width="68" height="122" rx="6" style="fill:#efeef4; stroke:none" />
      <rect v-for="r in [0, 1, 2, 3, 4, 5, 7, 8]" :key="r" x="262" :y="114 + r * 12" width="48" height="6" rx="3" style="fill:#d9d8e3; stroke:none" />
      <rect x="258" y="186" width="56" height="12" rx="3" :style="{ fill: wNow(0) ? '#ece9fc' : '#efeef4', stroke: wInk(0), strokeWidth: 1.5, transition: 'all 0.4s' }" />
      <DgArrow d="M324 192 H356" :tone="wTone(0)" />
      <text x="236" y="134" text-anchor="end" class="dg-serif" :style="wName(0)">{{ names[0] }}</text>
      <text v-for="(l, k) in lineList(lines[0])" :key="k" x="236" :y="160 + k * 20" text-anchor="end" class="dg-note" :style="wLine">{{ l }}</text>
      <text v-for="(l, k) in lineList(ticket.doing[0])" :key="'d' + k" x="236" :y="210 + k * 21" text-anchor="end" :style="wDoing(0)">{{ l }}</text>
    </DgStep>

    <!-- 1 write it outside: the slab leaves to the case notes, a notepad on the right -->
    <DgStep :at="at4(1)">
      <rect x="560" y="182" width="84" height="110" rx="8" class="ix-card" :style="{ stroke: wNow(1) ? INK.v : INK.g, transition: 'stroke 0.4s' }" />
      <IxGlyph kind="doc" :x="580" :y="202" :s="0.9" :tone="wTone(1)" />
      <rect v-for="r in 3" :key="r" x="574" :y="214 + r * 16" width="56" height="7" rx="3" :style="{ fill: wNow(1) ? '#cacdf9' : '#d9d8e3', stroke: 'none', transition: 'fill 0.4s' }" />
      <text x="602" y="312" text-anchor="middle" class="dg-note" style="font-size:15px">{{ ticket.notes }}</text>
      <DgArrow d="M522 192 H556" :tone="wTone(1)" />
      <text x="664" y="216" class="dg-serif" :style="wName(1)">{{ names[1] }}</text>
      <text v-for="(l, k) in lineList(lines[1])" :key="k" x="664" :y="242 + k * 20" class="dg-note" :style="wLine">{{ l }}</text>
      <text v-for="(l, k) in lineList(ticket.doing[1])" :key="'d' + k" x="664" :y="292 + k * 21" :style="wDoing(1)">{{ l }}</text>
    </DgStep>

    <!-- 2 shrink what is there: a bracket on the turns, which press into one; the case notes read back -->
    <DgStep :at="at4(2)">
      <path :d="clicks === at4(2) ? 'M346 212 H338 V272 H346' : 'M346 244 H338 V272 H346'" class="dg-line" :style="{ stroke: wInk(2), transition: 'stroke 0.4s' }" />
      <template v-if="clicks === at4(2)">
        <DgArrow d="M327 214 V230" tone="violet" />
        <DgArrow d="M327 270 V254" tone="violet" />
      </template>
      <DgArrow d="M556 258 H512" :tone="wTone(2)" dash />
      <text x="306" y="270" text-anchor="end" class="dg-serif" :style="wName(2)">{{ names[2] }}</text>
      <text v-for="(l, k) in lineList(lines[2])" :key="k" x="306" :y="296 + k * 20" text-anchor="end" class="dg-note" :style="wLine">{{ l }}</text>
      <text v-for="(l, k) in lineList(ticket.doing[2])" :key="'d' + k" x="306" :y="346 + k * 21" text-anchor="end" :style="wDoing(2)">{{ l }}</text>
    </DgStep>

    <!-- 3 isolate it: a side window with its own agent holds the whole history; one slab comes back -->
    <DgStep :at="at4(3)">
      <IxGlyph kind="agent" :x="602" :y="34" :s="0.9" :tone="wTone(3)" />
      <rect x="560" y="50" width="84" height="110" rx="10" class="dg-window" :style="{ stroke: wNow(3) ? INK.n : INK.g, transition: 'stroke 0.4s' }" />
      <rect x="568" y="84" width="68" height="68" rx="4" style="fill:#efeef4; stroke:none" />
      <rect v-for="r in 5" :key="r" x="576" :y="82 + r * 12" width="52" height="5" rx="2.5" style="fill:#d9d8e3; stroke:none" />
      <DgSlab :x="568" :y="62" :w="68" :h="16" :rx="3" :tone="wNow(3) ? 'violet' : 'soft'" />
      <DgArrow d="M556 70 H494 Q482 70 482 82 V206" :tone="wTone(3)" />
      <text x="664" y="78" class="dg-serif" :style="wName(3)">{{ names[3] }}</text>
      <text v-for="(l, k) in lineList(lines[3])" :key="k" x="664" :y="104 + k * 20" class="dg-note" :style="wLine">{{ l }}</text>
      <text v-for="(l, k) in lineList(ticket.doing[3])" :key="'d' + k" x="664" :y="154 + k * 21" :style="wDoing(3)">{{ l }}</text>
    </DgStep>
  </g>
</template>

<style>
.dg .dg-4m-small rect { vector-effect: non-scaling-stroke; }
</style>
