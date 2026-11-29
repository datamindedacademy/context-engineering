<!-- Frame, "Workshop setup". The path the room follows live, in four steps, each a few words and what to click or type, drawn simply. Left: the repository, as a QR code of its URL (public/images/frame/repo-qr.svg, made with CoreImage and checked to decode to exactly https://github.com/datamindedacademy/context-engineering) and the URL under it in monospace. Right, a two by two grid. Top row: 1 open it in Codespaces (the buttons to click: Code, then New with options), 2 paste the OpenRouter key (the MODEL_API_KEY field, then Create codespace). Bottom row: 3 check that it runs (the commands in a pale monospace box), 4 open the viewer (its path). The Allow step for automatic tasks is in the notes only (30 November 2026). The button to click is violet; a button passed on the way is grey. Every step has the number style of the exercise slides (violet serif). HTML, not SVG. No clicks: the slide stays up while the room works. What each step does is in the notes (rewritten 29 November 2026: fewer words, the path drawn).
  diagram: repo { cap, url: [lines], qr (the image path) }, steps: [{ b (a few words), btn?: [labels, the last one is clicked], field? (the name of the secret), code?: [lines], path? }] (four). -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t } = useDg()
const MONO = 'ui-monospace, Menlo, monospace'
const btn = (last: boolean) => ({
  display: 'inline-block', padding: '4px 9px', borderRadius: '6px', fontSize: '14px', fontWeight: 700, lineHeight: 1.3, whiteSpace: 'nowrap',
  border: `1.5px solid ${last ? '#543edc' : '#b4b2c6'}`, background: last ? '#ece9fc' : '#fff', color: last ? '#543edc' : '#5f5b78',
})
</script>

<template>
  <div style="display: grid; grid-template-columns: 150px 1fr; gap: 36px; margin-top: 20px; align-items: start">
    <!-- the repository -->
    <div>
      <div class="sm-cap">{{ t.repo.cap }}</div>
      <img :src="t.repo.qr" alt="QR code of the course repository" style="display: block; width: 150px; height: 150px; margin: 10px 0 8px; image-rendering: pixelated">
      <div v-for="(l, j) in t.repo.url" :key="j" :style="{ fontFamily: MONO, fontSize: '13px', lineHeight: 1.45, color: '#080635' }">{{ l }}</div>
    </div>

    <!-- the four steps, two by two -->
    <div style="display: grid; grid-template-columns: repeat(2, 1fr); column-gap: 32px; row-gap: 30px">
      <div v-for="(st, i) in t.steps" :key="i" :style="{ borderTop: '1px solid #e4e3ec', paddingTop: '12px', minWidth: 0 }">
        <div style="display: flex; align-items: baseline; gap: 12px">
          <b style="font-family: 'El Messiri', Georgia, serif; font-size: 26px; line-height: 1; color: #543edc">{{ i + 1 }}</b>
          <span style="font-size: 19px; font-weight: 700; line-height: 1.25; color: #080635">{{ st.b }}</span>
        </div>
        <div style="margin-top: 14px; display: flex; flex-wrap: wrap; align-items: center; gap: 6px">
          <template v-if="st.field">
            <div style="width: 100%; font-family: ui-monospace, Menlo, monospace; font-size: 13px; color: #8a88a3">{{ st.field }}</div>
            <div style="width: 100%; box-sizing: border-box; border: 1.5px solid #b4b2c6; border-radius: 6px; padding: 5px 10px; font-size: 15px; letter-spacing: 0.2em; color: #543edc; background: #fff">••••••••••</div>
          </template>
          <template v-for="(b, k) in (st.btn ?? [])" :key="k">
            <span v-if="k > 0" style="color: #8a88a3; font-size: 16px">›</span>
            <span :style="btn(k === st.btn.length - 1)">{{ b }}</span>
          </template>
          <div v-if="st.code" style="background: #f5f5f8; border: 1px solid #e4e3ec; border-radius: 8px; padding: 9px 16px">
            <div v-for="(c, j) in st.code" :key="j" :style="{ fontFamily: MONO, fontSize: '14.5px', lineHeight: 1.6, color: '#080635', whiteSpace: 'pre' }">{{ c }}</div>
          </div>
          <div v-if="st.path" style="background: #f5f5f8; border: 1px solid #e4e3ec; border-radius: 8px; padding: 9px 14px" :style="{ fontFamily: MONO, fontSize: '15px', color: '#080635', whiteSpace: 'nowrap' }">{{ st.path }}</div>
        </div>
      </div>
    </div>
  </div>
</template>
