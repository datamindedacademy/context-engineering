<!-- Introduction: the traveller's trip request, a tag with two serif lines at x 90, y 76 (390 x 84).
  Shared by "A trip request" (full size) and "An agent is a model in a loop" (scaled down by the page's component, grey).
  Words from the page's frontmatter `diagram:`: request: [2 lines]. Props: done: text and bar grey (ix-done). -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
defineProps<{ done?: boolean }>()
const { t } = useDg()
</script>

<template>
  <g :class="{ 'ix-done': done }">
    <DgTag :x="90" :y="76" :w="390" :h="84" :rx="8" :lines="t.request" :size="20" :lh="30" :px="22" serif />
  </g>
</template>
