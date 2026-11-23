<!-- RAG, "What you get, what you pay". The trade-off of the method in the form of the Subagents chapter: two columns of tags (sm-tag), WHAT YOU GET on the left, WHAT YOU PAY on the right. HTML, not SVG.
  State 01: the left column. Clicks: 1 the right column appears and the left one turns grey (ix-done).
  diagram: get { cap, items: [{ b, s }] }, pay { cap, items: [{ b, s }] } (three items each, b bold, s one grey line). -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
</script>

<template>
  <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 48px; margin-top: 16px">
    <div :class="{ 'ix-done': clicks >= 1 }">
      <div class="ix-cap" :style="{ color: clicks >= 1 ? '#8a88a3' : '#543edc', transition: 'color 0.4s' }">{{ t.get.cap }}</div>
      <div style="display: flex; flex-direction: column; gap: 12px; margin-top: 12px">
        <div v-for="(it, i) in t.get.items" :key="i" class="sm-tag"><b>{{ it.b }}</b><span>{{ it.s }}</span></div>
      </div>
    </div>
    <div v-click="1">
      <div class="ix-cap">{{ t.pay.cap }}</div>
      <div style="display: flex; flex-direction: column; gap: 12px; margin-top: 12px">
        <div v-for="(it, i) in t.pay.items" :key="i" class="sm-tag"><b>{{ it.b }}</b><span>{{ it.s }}</span></div>
      </div>
    </div>
  </div>
</template>
