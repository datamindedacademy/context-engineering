<!-- RAG, "Embedding: the model decides what is close" (Part 2, reworked 30 November 2026). Two planes side by side (RagPlot, bare: a pale panel with no axes), the same four texts and the same question on both: a general embedding model on the left, a model for one domain on the right (the example is medical: two texts about the heart, two about the stomach, and a question in the doctor's words). A drawing of the idea, not measured positions. The pipeline sits small in the corner, embedding lit.
  State 01: the left plane with its cap and the four texts close together. Clicks: 1 the question on the left plane (a violet point): it lands in the middle of the group, and the text nearest to it is not the answer (coral, with a line to the question); 2 the right plane with its cap: the same texts lie in two groups, by what they mean in the field; 3 the question on the right plane, next to the text that answers (violet, with a line).
  diagram: general { cap, miss (index of the nearest text on the left) }, domain { cap, hit (index of the text that answers) }, texts: [4 labels], question (the label of the violet point). The positions are in the component. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, clicks, now } = useDg()
type P = [number, number, 'r' | 'l']
// the same four texts on both planes: close together for the general model, apart for the domain model
const LEFT: P[] = [[-0.08, 0.1, 'l'], [0.09, -0.08, 'r'], [-0.08, -0.1, 'l'], [0.08, 0.1, 'r']]
const RIGHT: P[] = [[-0.26, 0.2, 'r'], [0.14, -0.12, 'r'], [-0.3, 0.06, 'r'], [0.2, -0.26, 'r']]
const QL = [0.02, 0.0], QR = [-0.32, 0.27]
const pts = (pos: P[], mark: number, on: boolean, tone: 'violet' | 'navy', bad: boolean) =>
  (t.value.texts ?? []).map((label: string, i: number) => ({ label, vx: pos[i][0], vy: pos[i][1], side: pos[i][2], tone: i === mark && on ? (bad ? 'navy' : tone) : 'navy' }))
const left = computed(() => pts(LEFT, t.value.general.miss, clicks.value >= 1, 'navy', true))
const right = computed(() => pts(RIGHT, t.value.domain.hit, clicks.value >= 3, now(3) ? 'violet' : 'navy', false))
</script>

<template>
  <RagPipeline small lit="embedding" />
  <svg class="dg" viewBox="0 0 868 350">
    <!-- a general model: the texts lie close together -->
    <text x="0" y="96" class="dg-cap" :class="{ 'dg-violet': now(0) || now(1) }">{{ t.general.cap }}</text>
    <RagPlot :x="0" :y="108" :w="400" :h="236" :points="left" bare>
      <template #default="{ px, py }">
        <g v-if="clicks >= 1">
          <path :d="`M${px(QL[0])} ${py(QL[1])} L${px(LEFT[t.general.miss][0])} ${py(LEFT[t.general.miss][1])}`" style="stroke:#c2412a; stroke-width:2" />
          <circle :cx="px(LEFT[t.general.miss][0])" :cy="py(LEFT[t.general.miss][1])" r="9" style="fill:none; stroke:#c2412a; stroke-width:2" />
          <circle :cx="px(QL[0])" :cy="py(QL[1])" r="7" style="fill:#543edc" />
          <text :x="px(QL[0]) - 12" :y="py(QL[1]) + 5" text-anchor="end" class="dg-b" style="font-size:14px; fill:#543edc; paint-order:stroke; stroke:#fff; stroke-width:4">{{ t.question }}</text>
        </g>
      </template>
    </RagPlot>

    <!-- 2 · a model for the domain: the same texts lie apart -->
    <DgStep :at="2">
      <text x="468" y="96" class="dg-cap" :class="{ 'dg-violet': now(2) || now(3) }">{{ t.domain.cap }}</text>
      <RagPlot :x="468" :y="108" :w="400" :h="236" :points="right" bare>
        <template #default="{ px, py }">
          <g v-if="clicks >= 3">
            <path :d="`M${px(QR[0])} ${py(QR[1])} L${px(RIGHT[t.domain.hit][0])} ${py(RIGHT[t.domain.hit][1])}`" style="stroke:#543edc; stroke-width:2" />
            <circle :cx="px(QR[0])" :cy="py(QR[1])" r="7" style="fill:#543edc" />
            <text :x="px(QR[0]) + 12" :y="py(QR[1]) - 8" class="dg-b" style="font-size:14px; fill:#543edc; paint-order:stroke; stroke:#fff; stroke-width:4">{{ t.question }}</text>
          </g>
        </template>
      </RagPlot>
    </DgStep>
  </svg>
</template>
