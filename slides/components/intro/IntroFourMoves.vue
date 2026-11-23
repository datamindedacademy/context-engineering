<!-- Introduction, "Four moves". Words only: the four move names, one line each. The diagram of the moves is designed later.
  Clicks: 1 to 4 one move each (its name violet at its click, the row grey once the next click passes).
  diagram: moves: [{ name, line }] (four). -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t } = useDg()
</script>

<template>
  <svg class="dg" viewBox="0 0 868 360">
    <DgStep v-for="(m, i) in t.moves" :key="i" :at="i + 1" after="done">
      <template #default="{ now }">
        <text x="70" :y="62 + i * 84" class="dg-serif" :class="{ 'dg-violet': now }" style="font-size:28px">{{ m.name }}</text>
        <text x="380" :y="60 + i * 84" style="font-size:20px">{{ m.line }}</text>
        <path :d="`M70 ${92 + i * 84} H800`" class="dg-line g" style="stroke-width:1" />
      </template>
    </DgStep>
  </svg>
</template>
