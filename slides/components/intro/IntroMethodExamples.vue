<!-- Introduction, "You already use these methods in your daily tools". One row per method: its name (serif), where the room has seen it (bold), and what happens there (one line). Generic labels, no product names. HTML, not SVG.
  State 01: row 1 (Select). Clicks: 1 to 3 one row each. The current row's name is violet; done rows turn navy.
  diagram: cols: [3 caps], rows: [{ name, where, does }] (four, in the order select, write, compress, isolate). -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
</script>

<template>
  <div style="margin-top: 18px">
    <div style="display: grid; grid-template-columns: 170px 250px 1fr; gap: 20px; padding: 0 16px 10px">
      <span v-for="c in t.cols" :key="c" class="sm-cap">{{ c }}</span>
    </div>
    <div v-for="(r, i) in t.rows" :key="i" :style="{ visibility: clicks >= i ? 'visible' : 'hidden' }"
      style="display: grid; grid-template-columns: 170px 250px 1fr; gap: 20px; align-items: baseline; padding: 16px 16px; border-top: 1px solid #e4e3ec">
      <span style="font-family: 'El Messiri', Georgia, serif; font-weight: 700; font-size: 28px; line-height: 1; transition: color 0.4s" :style="{ color: clicks === i ? '#543edc' : '#080635' }">{{ r.name }}</span>
      <b style="font-size: 19px; line-height: 1.3; color: #080635">{{ r.where }}</b>
      <span style="font-size: 18px; line-height: 1.35; color: #080635">{{ r.does }}</span>
    </div>
  </div>
</template>
