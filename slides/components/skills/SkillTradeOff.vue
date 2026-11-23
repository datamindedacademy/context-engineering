<!-- Skills, "What you get, what you pay". Mario's form (Subagents, "Isolation buys a clean context, and costs a handoff"): two columns of tags, WHAT YOU GET and WHAT YOU PAY.
  State 01: the get column (its cap violet). Clicks: 1 the pay column appears; the get column turns grey (said).
  diagram: get: { cap, rows: [{ b, s }] }, pay: { cap, rows: [{ b, s }] }. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
</script>

<template>
  <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 48px; margin-top: 16px">
    <div :class="{ 'ix-done': clicks >= 1 }">
      <div class="ix-cap" :style="{ color: clicks >= 1 ? '#8a88a3' : '#543edc', transition: 'color 0.4s' }">{{ t.get.cap }}</div>
      <div style="display: flex; flex-direction: column; gap: 12px; margin-top: 12px">
        <div v-for="(r, i) in t.get.rows" :key="i" class="sm-tag"><b>{{ r.b }}</b><span>{{ r.s }}</span></div>
      </div>
    </div>
    <div v-click="1">
      <div class="ix-cap">{{ t.pay.cap }}</div>
      <div style="display: flex; flex-direction: column; gap: 12px; margin-top: 12px">
        <div v-for="(r, i) in t.pay.rows" :key="i" class="sm-tag"><b>{{ r.b }}</b><span>{{ r.s }}</span></div>
      </div>
    </div>
  </div>
</template>
