<!-- One click step of a drawing. It appears at click `at`. Its cap is violet while `at` is the current click.
  Once a later click passes, `after` decides: none (default, stays as is) | done (text turns grey, class ix-done) | dim (opacity 0.4).
  at: the click. cap: optional caption in capitals, drawn at cx, cy with anchor (start | middle | end).
  appear: false draws the step from the start (only the cap and `after` follow the click).
  Slot props: now (this step is the current click), past (a later click has passed). -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
withDefaults(defineProps<{ at: number, cap?: string, cx?: number, cy?: number, anchor?: 'start' | 'middle' | 'end', after?: 'none' | 'done' | 'dim', appear?: boolean }>(), { cx: 0, cy: 0, anchor: 'start', after: 'none', appear: true })
const { now, past } = useDg()
</script>

<template>
  <g v-if="appear" v-click="at">
    <g :class="{ 'ix-done': after === 'done' && past(at), 'dg-dim': after === 'dim' && past(at) }">
      <text v-if="cap" :x="cx" :y="cy" :text-anchor="anchor" class="dg-cap" :class="{ 'dg-violet': now(at) }">{{ cap }}</text>
      <slot :now="now(at)" :past="past(at)" />
    </g>
  </g>
  <g v-else :class="{ 'ix-done': after === 'done' && past(at), 'dg-dim': after === 'dim' && past(at) }">
    <text v-if="cap" :x="cx" :y="cy" :text-anchor="anchor" class="dg-cap" :class="{ 'dg-violet': now(at) }">{{ cap }}</text>
    <slot :now="now(at)" :past="past(at)" />
  </g>
</template>
