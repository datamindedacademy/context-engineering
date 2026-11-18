<!-- Introduction, evidence for context rot ("Same tasks, worse results with more to read"). Draws the slide; the words come from the page's frontmatter `diagram:`.
  Left: the published LOCA-bench chart (a white veil over every line but one, the kept line violet, a circle at each end). Right: one stat per click.
  Clicks: 1 the violet line and the 8K mark, with the first stat; 2 the 256K mark, the stat becomes the drop (grey from click 3); 3 context rot; 4 the bigger window.
  The chart image, the line points and the veil stay here.
  diagram: yLabel, xLabel, alt, marks: [2, the start and the end of the line], drop { value: [2], label: [2] } (from click 1, from click 2), rot { cap, line }, bigger { cap, value, label }. -->
<script setup lang="ts">
import { useId } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
const mask = `m-${useId()}`
const LINE = '157,190 191,197 256,256 385,301 514,345 643,376 1161,473'
</script>

<template>
  <div style="display: flex; gap: 2.4rem; align-items: flex-start; margin-top: 0.8rem">
    <figure class="ix-ev" style="width: 64%; margin: 0; flex: none; position: relative">
      <div style="position: absolute; left: -26px; top: 0; height: 92%; display: flex; justify-content: center; align-items: center; writing-mode: vertical-rl; transform: rotate(180deg); font-size: 14px; color: #8a88a3; white-space: nowrap">{{ t.yLabel }}</div>
      <div style="position: relative; overflow: hidden; border: 1px solid #e4e3ec; border-radius: 8px; box-shadow: 0 10px 30px -12px rgba(8, 6, 53, 0.25)">
        <img src="/images/intro/loca-bench-fig1.png" :alt="t.alt" style="width: 102.5%; max-width: none; border: none; border-radius: 0; box-shadow: none">
        <svg viewBox="0 0 1240 690" preserveAspectRatio="none" style="position: absolute; left: 0; top: 0; width: 102.5%; height: 100%">
          <defs>
            <mask :id="mask">
              <rect width="1240" height="690" fill="#fff" />
              <polyline :points="LINE" style="fill:none;stroke:#000;stroke-width:14;stroke-linejoin:round;stroke-linecap:round" />
            </mask>
          </defs>
          <rect x="880" y="34" width="336" height="222" fill="#fff" />
          <rect width="1240" height="690" :mask="`url(#${mask})`" :style="{ fill: '#fff', opacity: clicks >= 1 ? 0.78 : 0, transition: 'opacity 0.4s' }" />
          <polyline v-click="1" :points="LINE" style="fill:none;stroke:#543edc;stroke-width:5;stroke-linejoin:round" />
          <g v-click="1"><circle cx="157" cy="190" r="26" style="fill:none;stroke:#543edc;stroke-width:6" /><text x="157" y="142" text-anchor="middle" style="font-size:32px;font-weight:700;fill:#543edc">{{ t.marks[0] }}</text></g>
          <g v-click="2"><circle cx="1161" cy="473" r="26" style="fill:none;stroke:#543edc;stroke-width:6" /><text x="1161" y="425" text-anchor="middle" style="font-size:32px;font-weight:700;fill:#543edc">{{ t.marks[1] }}</text></g>
        </svg>
      </div>
      <div style="font-size: 14px; color: #8a88a3; text-align: center; margin-top: 2px">{{ t.xLabel }}</div>
    </figure>
    <div style="flex: 1">
      <div v-click="1">
        <div style="font-family: 'El Messiri', Georgia, serif; font-weight: 700; font-size: 36px; line-height: 1.1; transition: color 0.4s" :style="{ color: clicks > 2 ? '#8a88a3' : '#543edc' }">{{ clicks >= 2 ? t.drop.value[1] : t.drop.value[0] }}</div>
        <div style="font-size: 15px; color: #8a88a3; margin-top: 2px">{{ clicks >= 2 ? t.drop.label[1] : t.drop.label[0] }}</div>
      </div>
      <div v-click="3" style="margin-top: 1.2rem">
        <div class="ix-cap" :style="{ color: clicks > 3 ? '#8a88a3' : '#543edc' }">{{ t.rot.cap }}</div>
        <div style="font-family: 'El Messiri', Georgia, serif; font-weight: 700; font-size: 22px; line-height: 1.25; color: #080635; margin-top: 4px">{{ t.rot.line }}</div>
      </div>
      <div v-click="4" style="margin-top: 1.2rem">
        <div class="ix-cap">{{ t.bigger.cap }}</div>
        <div style="font-family: 'El Messiri', Georgia, serif; font-weight: 700; font-size: 36px; line-height: 1.1; color: #543edc; margin-top: 4px">{{ t.bigger.value }}</div>
        <div style="font-size: 15px; color: #8a88a3; margin-top: 2px">{{ t.bigger.label }}</div>
      </div>
    </div>
  </div>
</template>
