<!-- RAG, "Exercise: give the support agent a search". The lead-up to the exercise (exercises/1-rag/README.md), in HTML, not SVG. Left: the ticket (cap, the customer's words in serif) and what makes it hard (a coral tag, one bold line: an old page still has the old rule; the change of the rule is in the notes). Right: the steps of the exercise, one numbered row each. Under the ticket: what to watch in the viewer (cap with the page's path, three short rows). State 01: the ticket and its tag. Clicks: 1 the steps (cap violet at this click); 2 the viewer rows (cap violet at this click). Each earlier part keeps its colours: the slide builds up.
  diagram: ticket { cap, text, tag (one line) }, steps { cap, rows: [lines] } (one line per exercise), viewer { cap, path, rows: [lines] }. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
</script>

<template>
  <div style="display: grid; grid-template-columns: 0.9fr 1.1fr; gap: 48px; margin-top: 8px">
    <div>
      <div class="sm-cap">{{ t.ticket.cap }}</div>
      <p style="font-family: 'El Messiri', Georgia, serif; font-weight: 700; font-size: 22px; line-height: 1.3; color: #080635; margin: 8px 0 14px">{{ t.ticket.text }}</p>
      <div class="sm-tag sm-coral"><b>{{ t.ticket.tag }}</b></div>

      <div v-click="2" style="margin-top: 20px">
        <div class="sm-cap" :style="{ color: now(2) ? '#543edc' : undefined }">{{ t.viewer.cap }} <code style="font-size: 13px; letter-spacing: 0; text-transform: none">{{ t.viewer.path }}</code></div>
        <div v-for="(r, i) in t.viewer.rows" :key="i" style="font-size: 17px; line-height: 1.3; color: #080635; padding: 6px 0; border-bottom: 1px solid #e4e3ec">{{ r }}</div>
      </div>
    </div>

    <div v-click="1">
      <div class="sm-cap" :style="{ color: now(1) ? '#543edc' : undefined }">{{ t.steps.cap }}</div>
      <div v-for="(r, i) in t.steps.rows" :key="i" style="display: flex; align-items: baseline; gap: 16px; padding: 11px 0; border-bottom: 1px solid #e4e3ec; font-size: 19px; line-height: 1.3; color: #080635">
        <b style="font-family: 'El Messiri', Georgia, serif; font-size: 22px; color: #543edc; min-width: 14px">{{ i + 1 }}</b><span>{{ r }}</span>
      </div>
    </div>
  </div>
</template>
