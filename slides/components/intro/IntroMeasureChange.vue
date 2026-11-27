<!-- Introduction, "For every move: measure the change". The same small set of tasks run twice (general labels since feedback round 2; the row key stays `ticket`), before a change to the context and after it: a tick (right reply) or a cross (wrong reply, coral) per task and run, and the right replies counted as ticks under each run. The marks are an illustration, not a measurement.
  State 01: the column caps of the two runs and the first row only, the task you fixed (a tag): a cross before, a tick after (violet). Clicks: 1 the cap of the task column and the other rows, each with its mark before the change; 2 their marks after the change (new ticks violet), and the task that was right before and is wrong after gets its note (coral); 3 under a rule, the count row: its label and the ticks of each run as a tally (the after tally violet), and under the drawing the two lines: the rule (serif, violet) and the pointer to the later course (navy).
  diagram: cols: [3 caps: tasks, before, after], rows: [{ ticket (the task's label), before (true | false), after (true | false) }] (five rows; the first is the task you fixed), broke (the note of a task that was right and broke), total (the label of the count row), say (the rule), more (the pointer to the later course). -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, now, clicks } = useDg()
const X = { before: 470, after: 650 }
const TOP = 46, STEP = 40, H = 30
const rows = computed(() => (t.value.rows ?? []).map((r: any, i: number) => ({ ...r, y: TOP + i * STEP, cy: TOP + i * STEP + H / 2 })))
const count = (k: 'before' | 'after') => rows.value.filter((r: any) => r[k]).length
const lineY = computed(() => TOP + rows.value.length * STEP + 4)
// a tick and a cross centred on (x, y), at scale s
const tick = (x: number, y: number, s = 1) => `M${x - 10 * s} ${y} l${7 * s} ${7 * s} l${13 * s} ${-15 * s}`
const cross = (x: number, y: number, s = 1) => `M${x - 7 * s} ${y - 7 * s} l${14 * s} ${14 * s} M${x + 7 * s} ${y - 7 * s} l${-14 * s} ${14 * s}`
// x of tally mark k of n, centred under the column
const tallyX = (cx: number, n: number, k: number) => cx + (k - (n - 1) / 2) * 26
</script>

<template>
  <div>
    <svg class="dg" viewBox="0 0 868 300" style="margin-top: 14px">
      <text :x="X.before" y="26" text-anchor="middle" class="dg-cap">{{ t.cols[1] }}</text>
      <text :x="X.after" y="26" text-anchor="middle" class="dg-cap">{{ t.cols[2] }}</text>
      <DgStep :at="1">
        <text x="4" y="26" class="dg-cap">{{ t.cols[0] }}</text>
      </DgStep>

      <g v-for="(r, i) in rows" :key="i">
        <!-- the repaired ticket: from the start; the others: at click 1, with their mark before the change -->
        <DgStep :at="1" :appear="i > 0">
          <DgTag :x="4" :y="r.y" :w="300" :h="H" :lines="r.ticket" :size="16" :bar="(i === 0 ? clicks === 0 : now(1)) ? 'violet' : 'navy'" />
          <path v-if="r.before" :d="tick(X.before, r.cy)" class="dg-line" :class="{ v: now(1) }" style="stroke-width:3" />
          <path v-else :d="cross(X.before, r.cy)" class="dg-line" style="stroke:#c2412a; stroke-width:3" />
        </DgStep>
        <!-- the mark after the change: the repaired ticket from the start, the others at click 2 -->
        <DgStep :at="2" :appear="i > 0">
          <path v-if="r.after" :d="tick(X.after, r.cy)" class="dg-line" :class="{ v: i === 0 ? clicks === 0 : now(2) && !r.before }" style="stroke-width:3" />
          <path v-else :d="cross(X.after, r.cy)" class="dg-line" style="stroke:#c2412a; stroke-width:3" />
          <text v-if="r.before && !r.after" :x="X.after + 30" :y="r.cy + 5" class="dg-b" style="font-size:16px; fill:#c2412a">{{ t.broke }}</text>
        </DgStep>
      </g>

      <DgStep :at="3">
        <path :d="`M4 ${lineY} H760`" class="dg-line g" style="stroke-width:1.5" />
        <text x="4" :y="lineY + 32" class="dg-b" style="font-size:16px">{{ t.total }}</text>
        <path v-for="k in count('before')" :key="'b' + k" :d="tick(tallyX(X.before, count('before'), k - 1), lineY + 25, 0.8)" class="dg-line" style="stroke-width:2.5" />
        <path v-for="k in count('after')" :key="'a' + k" :d="tick(tallyX(X.after, count('after'), k - 1), lineY + 25, 0.8)" class="dg-line v" style="stroke-width:2.5" />
      </DgStep>
    </svg>

    <p v-click="3" class="sm-say" style="margin-top: 6px">{{ t.say }}</p>
    <p v-click="3" class="ix-line" style="font-size: 19px; margin-top: 8px">{{ t.more }}</p>
  </div>
</template>
