<!-- RAG, evidence for knobs 1 to 3 ("Fewer failed retrievals"). Draws the slide; the words come from the page's frontmatter `diagram:`.
  Left: the published chart (crop, white veil over the other path, a violet circle that moves to the bar of the current click). Right: one stat per click.
  Clicks: 1 to 3 add the next stat; the stat of the current click is violet, earlier ones grey. The chart image and the circle positions stay here.
  diagram: caption, stats: [{ value, label }] (4: before any click, then one per click). -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
const CX = [493, 1250, 1485, 1720], CY = [116, 372, 481, 596]
</script>

<template>
  <div style="display: flex; gap: 2rem; align-items: flex-start; margin-top: -0.4rem">
    <figure class="ix-ev" style="width: 66%; margin: 0; flex: none">
      <div style="overflow: hidden; background: #fff; border: 1px solid #e4e3ec; border-radius: 8px; box-shadow: 0 10px 30px -12px rgba(8, 6, 53, 0.25)">
        <svg viewBox="320 46 1570 840" style="display: block; width: 100%">
          <image href="/images/rag/contextual-retrieval-results.png" x="0" y="0" width="2000" height="1125" />
          <rect x="612" y="170" width="470" height="800" style="fill:#fff;opacity:0.78" />
          <circle :cx="CX[clicks]" :cy="CY[clicks]" r="58" style="fill:none;stroke:#543edc;stroke-width:9;transition:cx 0.4s, cy 0.4s" />
        </svg>
      </div>
      <figcaption>{{ t.caption }}</figcaption>
    </figure>
    <div style="flex: 1; margin-top: 84px">
      <template v-for="(s, i) in t.stats" :key="i">
        <div v-if="i === 0">
          <div style="font-family: 'El Messiri', Georgia, serif; font-weight: 700; font-size: 34px; line-height: 1; transition: color 0.4s" :style="{ color: clicks > i ? '#8a88a3' : '#543edc' }">{{ s.value }}</div>
          <div style="font-size: 15px; color: #8a88a3; margin-top: 2px">{{ s.label }}</div>
        </div>
        <div v-else v-click="i" style="margin-top: 0.5rem">
          <div style="font-family: 'El Messiri', Georgia, serif; font-weight: 700; font-size: 34px; line-height: 1; transition: color 0.4s" :style="{ color: clicks > i ? '#8a88a3' : '#543edc' }">{{ s.value }}</div>
          <div style="font-size: 15px; color: #8a88a3; margin-top: 2px">{{ s.label }}</div>
        </div>
      </template>
    </div>
  </div>
</template>
