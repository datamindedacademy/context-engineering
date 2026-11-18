<!-- Introduction, "Just enough". Draws the anchor map (IxMap), one part per click, the part of the current click in violet.
  Clicks: 1 more of what the task needs comes in, 2 less of what it doesn't goes out, 3 the sliding scale.
  diagram: none (the map's words live in IxMap). -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { clicks } = useDg()
const lit = computed(() => [[], ['in'], ['out'], ['scale']][clicks.value])
</script>

<template>
  <IxMap :show="clicks" :lit="lit" />
</template>
