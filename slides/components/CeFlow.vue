<script setup lang="ts">
// A row of steps in the shared diagram grammar (ART-DIRECTION §5.1):
// boxes with 2 px ink stroke, straight arrows, notes under each box.
// `active` holds the indexes of the active boxes (accent fill).
withDefaults(defineProps<{ steps: { label: string; note?: string }[]; active?: number[] }>(), { active: () => [] })
</script>

<template>
  <div class="ce-flow" role="list">
    <template v-for="(s, i) in steps" :key="s.label">
      <div class="ce-flow-step" role="listitem">
        <div class="ce-flow-box" :class="{ on: active.includes(i), off: active.length > 0 && !active.includes(i) }">{{ s.label }}</div>
        <p v-if="s.note" class="ce-flow-note">{{ s.note }}</p>
      </div>
      <svg v-if="i < steps.length - 1" class="ce-flow-arrow" viewBox="0 0 40 52" aria-hidden="true">
        <line x1="4" y1="26" x2="30" y2="26" />
        <path d="M30,21 L40,26 L30,31 z" />
      </svg>
    </template>
  </div>
</template>

<style scoped>
.ce-flow { display: flex; align-items: flex-start; }
.ce-flow-step { flex: 1 1 0; min-width: 0; }
.ce-flow-box { height: 52px; display: flex; align-items: center; justify-content: center; text-align: center; border: 2px solid var(--ce-ink); border-radius: 6px; background: #fff; font-size: var(--ce-fs-label); font-weight: 600; color: var(--ce-ink); padding: 0 10px; transition: background-color .3s; }
.ce-flow-box.on { background: var(--ce-accent); border-color: var(--ce-accent); color: #fff; font-weight: 700; }
.ce-flow-box.off { border-color: var(--ce-line-off); color: var(--ce-muted); }
.ce-flow-note { font-size: var(--ce-fs-compact) !important; line-height: 1.32 !important; margin: 10px 2px 0 !important; text-align: center; color: var(--ce-ink); }
.ce-flow-arrow { flex: none; width: 40px; height: 52px; }
.ce-flow-arrow line { stroke: var(--ce-ink); stroke-width: 2; }
.ce-flow-arrow path { fill: var(--ce-ink); }
@media (prefers-reduced-motion: reduce) { .ce-flow-box { transition: none; } }
</style>
