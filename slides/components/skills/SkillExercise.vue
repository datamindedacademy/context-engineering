<!-- Skills, "Exercise" (the lead-up to the exercise, the last slide of the chapter). HTML, not SVG. Left: the ticket of the exercise (serif quote) and the test tickets (their ids in monospace, a grey note each). Right: the steps of the exercise, one row each (sm-kv: the step's key, one line). Under both: what to watch in the viewer (an sm-tag; the command that opens it on the right of its main line, monospace). Since the polish of 29 November 2026 the text is larger (the ticket 22px, the test tickets 16px) and the rows have more room.
  State 01: the left column. Clicks: 1 the steps, 2 the viewer tag; the left column and the steps turn grey once the next click passes (said).
  diagram: ticket: { cap, text }, tests: { cap, rows: [{ id, note }] }, steps: { cap, rows: [{ key, text }] }, watch: { main, cmd?, note }. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
const MONO = { fontFamily: 'ui-monospace, Menlo, monospace', fontSize: '16px' }
const grey = (c: number) => ({ color: clicks.value >= c ? '#8a88a3' : undefined, transition: 'color 0.4s' })
</script>

<template>
  <div style="margin-top: 4px">
    <div style="display: grid; grid-template-columns: 1fr 1.15fr; gap: 44px">
      <div>
        <div class="ix-cap" :style="grey(1)">{{ t.ticket.cap }}</div>
        <p style="font-family: 'El Messiri', Georgia, serif; font-weight: 700; font-size: 22px; line-height: 1.3; margin: 8px 0 0" :style="grey(1)">{{ t.ticket.text }}</p>
        <div class="ix-cap" style="margin-top: 18px; margin-bottom: 4px" :style="grey(1)">{{ t.tests.cap }}</div>
        <div v-for="(r, i) in t.tests.rows" :key="i" style="display: flex; align-items: baseline; gap: 12px; padding: 5px 0; border-top: 1px solid #e4e3ec">
          <span :style="{ ...MONO, ...grey(1) }" style="min-width: 184px">{{ r.id }}</span>
          <span style="font-size: 16px; color: #8a88a3">{{ r.note }}</span>
        </div>
      </div>
      <div v-click="1">
        <div class="ix-cap" :style="grey(2)">{{ t.steps.cap }}</div>
        <div style="margin-top: 8px">
          <div v-for="(r, i) in t.steps.rows" :key="i" class="sm-kv" style="padding: 7px 0"><i>{{ r.key }}</i><span :style="grey(2)">{{ r.text }}</span></div>
        </div>
      </div>
    </div>
    <div v-click="2" style="margin-top: 18px">
      <div class="sm-tag"><b style="display: flex; justify-content: space-between; align-items: baseline; gap: 16px">{{ t.watch.main }}<code v-if="t.watch.cmd" style="font-size: 15px; font-weight: 400; color: #080635">{{ t.watch.cmd }}</code></b><span>{{ t.watch.note }}</span></div>
    </div>
  </div>
</template>
