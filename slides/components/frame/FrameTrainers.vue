<!-- Frame, "Your trainers". The two trainers side by side: the name on top, then one picture with three short facts beside it. HTML, not SVG. No clicks. Since the polish of 29 November 2026 the picture is larger (166 x 222), the three facts spread over its height, and the block is centred on the slide.
  The picture is the file `public<photo>`. Until that file exists, a neutral frame (dashed grey) shows the path of the file to supply; once the file is there, the picture shows by itself.
  A fact in [square brackets] is a placeholder: it is drawn grey, so an unfilled slide is easy to spot.
  diagram: people: [{ name, photo (path under public/, e.g. /images/frame/ege-ozan-ozyedek.jpg), facts: [three short lines] }] (two people). -->
<script setup lang="ts">
import { reactive } from 'vue'
import { useDg } from '../../composables/useDg'
const { t } = useDg()
const missing = reactive<Record<number, boolean>>({})
const todo = (f: string) => /^\[.*\]$/.test(f.trim())
const dir = (path: string) => path.slice(0, path.lastIndexOf('/') + 1)
const file = (path: string) => path.slice(path.lastIndexOf('/') + 1)
</script>

<template>
  <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 44px; margin-top: 52px">
    <div v-for="(p, i) in t.people" :key="i" style="min-width: 0">
      <div style="font-family: 'El Messiri', Georgia, serif; font-weight: 700; font-size: 28px; line-height: 1.2; color: #080635">{{ p.name }}</div>
      <div style="display: grid; grid-template-columns: 166px 1fr; gap: 22px; align-items: stretch; margin-top: 16px">
        <div style="width: 166px; height: 222px; border-radius: 10px; overflow: hidden">
          <img v-if="!missing[i]" :src="p.photo" :alt="p.name" style="display: block; width: 100%; height: 100%; object-fit: cover" @error="missing[i] = true">
          <div v-else style="box-sizing: border-box; width: 100%; height: 100%; border: 1.5px dashed #b4b2c6; border-radius: 10px; background: #f5f5f8; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 8px; padding: 10px; text-align: center">
            <span class="sm-cap">Picture</span>
            <code style="font-size: 11.5px; line-height: 1.45; color: #8a88a3; background: none; padding: 0">public{{ dir(p.photo) }}<br>{{ file(p.photo) }}</code>
          </div>
        </div>
        <div style="display: flex; flex-direction: column; justify-content: space-between; gap: 10px; min-width: 0">
          <div v-for="(f, j) in p.facts" :key="j" class="sm-tag sm-navy" :class="{ 'sm-plain': todo(f) }" style="padding: 9px 14px">
            <b :style="{ fontSize: '17px', fontWeight: todo(f) ? 400 : 700, color: todo(f) ? '#8a88a3' : '#080635' }">{{ f }}</b>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>
