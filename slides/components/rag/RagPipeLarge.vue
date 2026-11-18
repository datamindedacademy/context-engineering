<!-- RAG: the large RagPipe, centred under the title, 700 wide (slides "The core idea is easy" and "Five knobs").
  Passes every attribute to RagPipe (stage, knob, lit, grey, halves, bare); see RagPipe.vue for their meaning. -->
<script setup lang="ts">
defineOptions({ inheritAttrs: false })
</script>

<template>
  <div style="width: 700px; margin: 44px auto 0"><RagPipe v-bind="$attrs" /></div>
</template>
