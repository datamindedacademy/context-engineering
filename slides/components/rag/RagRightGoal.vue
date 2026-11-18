<!-- RAG, knob 4 ("Give the generator the right goal"). Draws the slide; the words come from the page's frontmatter `diagram:`.
  Clicks: 1 instructions, 2 the order in the window (question last), 3 images, 4 fine-tuning.
  diagram: window, generator, instructions { cap, lines: [3] }, order { passage, sources: [2, top to bottom], question, note }, images { cap, doc, line }, finetune { cap, label }. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t } = useDg()
// the source tag on each passage, top to bottom: tag box x, width, text centre
const SRC = [{ y: 166, x: 112, w: 168, cx: 196 }, { y: 210, x: 150, w: 130, cx: 215 }]
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <text x="0" y="100" class="dg-cap">{{ t.window }}</text>
    <rect x="0" y="110" width="300" height="230" rx="12" class="dg-window" />
    <DgArrow d="M300 190 H384" />
    <IxGlyph kind="agent" :x="420" :y="190" :s="2.4" />
    <text x="420" y="242" text-anchor="middle" class="dg-b">{{ t.generator }}</text>

    <DgStep :at="1" :cap="t.instructions.cap" :cx="316" :cy="300">
      <DgSlab :x="12" :y="254" :w="276" :h="74" :label="t.instructions.lines" :size="14" :lh="20" anchor="start" />
    </DgStep>

    <DgStep :at="2" v-slot="{ now: on }">
      <template v-for="(s, i) in SRC" :key="i">
        <DgSlab :x="12" :y="s.y" :w="276" :h="38" :label="t.order.passage" anchor="start" />
        <rect :x="s.x" :y="s.y + 8" :width="s.w" height="22" rx="4" style="fill:#fff;stroke:#b4b2c6;stroke-width:1.2" />
        <text :x="s.cx" :y="s.y + 24" text-anchor="middle" class="dg-note" style="font-size:13px">{{ t.order.sources[i] }}</text>
      </template>
      <DgSlab :x="12" :y="122" :w="276" :h="38" :label="t.order.question" :tone="on ? 'violet' : 'navy'" />
      <text x="316" y="146" class="dg-note">{{ t.order.note }}</text>
    </DgStep>

    <DgStep :at="3" :cap="t.images.cap" :cx="560" :cy="84" v-slot="{ now: on }">
      <rect x="560" y="96" width="250" height="112" rx="6" style="fill:#fff;stroke:#080635;stroke-width:1.5" />
      <rect x="574" y="110" width="48" height="58" rx="4" style="fill:#e4e3ec" />
      <text x="636" y="122" class="dg-cap">{{ t.images.doc }}</text>
      <g style="fill:#e4e3ec"><rect x="636" y="134" width="150" height="6" rx="3" /><rect x="636" y="148" width="120" height="6" rx="3" /><rect x="636" y="162" width="100" height="6" rx="3" /></g>
      <text x="574" y="194" style="font-size:14px">{{ t.images.line }}</text>
      <DgArrow d="M556 152 C 510 152, 490 176, 456 184" :tone="on ? 'violet' : 'navy'" />
    </DgStep>

    <DgStep :at="4" :cap="t.finetune.cap" :cx="560" :cy="262">
      <DgSlab :x="560" :y="272" :w="308" :h="30" :label="t.finetune.label" :size="14" tone="soft" />
    </DgStep>
  </svg>
</template>
