<!-- Frame, "Your trainers". The two trainers side by side, in the form of the speaker slide of the Agentic AI in production deck: a tall portrait with fully rounded ends (a pill, 150 x 214, with a soft shadow) on the left of each half; beside it the name (serif), the role line (violet), and rows of facts, each a small monospace label in violet with one line under it (bold) and an optional second line (smaller, grey), separated by thin rules. HTML, not SVG. No clicks.
  The picture is the file `public<photo>`, cropped to head and shoulders. Until that file exists, a dashed pill shows the path of the file to supply.
  A fact in [square brackets] is a placeholder: it is drawn grey, so an unfilled slide is easy to spot.
  diagram: people: [{ name, role, photo (path under public/), rows: [{ k (the label), v: [one or two lines] }] }] (two people). -->
<script setup lang="ts">
import { reactive } from 'vue'
import { useDg } from '../../composables/useDg'
const { t } = useDg()
const missing = reactive<Record<number, boolean>>({})
const todo = (f: string) => /^\[.*\]$/.test(f.trim())
const MONO = 'ui-monospace, Menlo, monospace'
</script>

<template>
  <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 40px; margin-top: 56px">
    <div v-for="(p, i) in t.people" :key="i" style="display: grid; grid-template-columns: 150px 1fr; gap: 26px; align-items: center; min-width: 0">
      <div style="width: 150px; height: 214px; border-radius: 9999px; overflow: hidden; box-shadow: 0 18px 40px -12px rgba(8, 6, 53, 0.35)">
        <img v-if="!missing[i]" :src="p.photo" :alt="p.name" style="display: block; width: 100%; height: 100%; object-fit: cover; object-position: 50% 20%" @error="missing[i] = true">
        <div v-else style="box-sizing: border-box; width: 100%; height: 100%; border: 1.5px dashed #b4b2c6; border-radius: 9999px; background: #f5f5f8; display: flex; align-items: center; justify-content: center; padding: 14px; text-align: center">
          <code style="font-size: 11px; line-height: 1.45; color: #8a88a3; background: none; padding: 0; word-break: break-all">public{{ p.photo }}</code>
        </div>
      </div>
      <div style="min-width: 0">
        <div style="font-family: 'El Messiri', Georgia, serif; font-weight: 700; font-size: 27px; line-height: 1.15; color: #080635">{{ p.name }}</div>
        <div style="margin-top: 4px; font-size: 15px; line-height: 1.3; color: #543edc; white-space: nowrap">{{ p.role }}</div>
        <div style="margin-top: 16px">
          <div v-for="(r, j) in p.rows" :key="j" style="padding: 10px 0; border-top: 1px solid #e4e3ec">
            <div :style="{ fontFamily: MONO, fontSize: '11.5px', letterSpacing: '0.14em', color: '#543edc' }">{{ r.k }}</div>
            <div v-for="(l, k) in r.v" :key="k" :style="{ marginTop: k ? '0' : '4px', fontSize: k ? '13.5px' : '16.5px', whiteSpace: k ? 'nowrap' : 'normal', lineHeight: 1.35, fontWeight: todo(l) || k ? 400 : 700, color: todo(l) ? '#8a88a3' : k ? '#5f5b78' : '#080635' }">{{ l }}</div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>
