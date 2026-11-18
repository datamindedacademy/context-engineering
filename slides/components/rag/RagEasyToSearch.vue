<!-- RAG, knob 1 ("Make the documents easy to search"). Draws the slide; the words come from the page's frontmatter `diagram:`.
  Clicks: 1 tokenization, 2 chunking (each dims once the next one is said), 3 indexing time.
  diagram: tokenize { cap, tokens: [8], note, size: [2] }, chunk { cap, chunk, question, context, note }, index { cap, steps: [3], when, whenSub, note: [2] }.
  The 8 token boxes have fixed positions and widths here (two rows of four); the context card repeats chunk.chunk under chunk.context. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t } = useDg()
// token boxes: x, y, width (one per word of tokenize.tokens)
const BOX = [[0, 120, 40], [46, 120, 62], [114, 120, 42], [162, 120, 52], [0, 158, 62], [68, 158, 42], [116, 158, 66], [188, 158, 26]]
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <DgStep :at="1" :cap="t.tokenize.cap" :cx="0" :cy="104" after="dim" v-slot="{ now: on }">
      <DgSlab v-for="(b, i) in BOX" :key="i" :x="b[0]" :y="b[1]" :w="b[2]" :h="30" :label="t.tokenize.tokens[i]" :tone="on ? 'violet' : 'soft'" />
      <text x="0" y="216" class="dg-note">{{ t.tokenize.note }}</text>
      <text v-for="(l, i) in t.tokenize.size" :key="i" x="0" :y="250 + i * 22" class="dg-b">{{ l }}</text>
    </DgStep>

    <DgStep :at="2" :cap="t.chunk.cap" :cx="262" :cy="104" after="dim">
      <DgArrow d="M222 154 H250" tone="grey" />
      <rect x="262" y="116" width="50" height="92" rx="4" style="fill:#fff;stroke:#b4b2c6;stroke-width:1.5" />
      <g style="fill:#e4e3ec"><rect x="269" y="125" width="36" height="5" rx="2" /><rect x="269" y="134" width="28" height="5" rx="2" /><rect x="269" y="153" width="36" height="5" rx="2" /><rect x="269" y="162" width="32" height="5" rx="2" /><rect x="269" y="185" width="36" height="5" rx="2" /><rect x="269" y="194" width="26" height="5" rx="2" /></g>
      <DgArrow d="M256 145 H318 M256 177 H318" tone="violet" dash :width="1.5" :head="false" />
      <DgSlab :x="330" :y="147" :w="260" :h="30" :label="t.chunk.chunk" :size="14" anchor="start" :px="14" tone="paper">
        <rect x="330" y="147" width="4" height="30" style="fill:#543edc" />
      </DgSlab>
      <text x="330" y="206" class="dg-serif dg-violet" style="font-size:20px">{{ t.chunk.question }}</text>
      <rect x="262" y="226" width="328" height="52" rx="5" style="fill:#fff;stroke:#b4b2c6;stroke-width:1.5" /><rect x="262" y="226" width="4" height="52" style="fill:#543edc" />
      <text x="276" y="247" class="dg-b dg-violet" style="font-size:14px">{{ t.chunk.context }}</text>
      <text x="276" y="268" style="font-size:14px">{{ t.chunk.chunk }}</text>
      <text x="262" y="300" class="dg-note">{{ t.chunk.note }}</text>
    </DgStep>

    <DgStep :at="3" :cap="t.index.cap" :cx="630" :cy="104">
      <DgArrow d="M594 162 H624" />
      <DgSlab v-for="(s, i) in t.index.steps" :key="i" :x="630" :y="146 + i * 58" :w="96" :h="32" :rx="6" :label="s" />
      <DgArrow d="M678 178 V198" /><DgArrow d="M678 236 V256" />
      <text x="744" y="226" class="dg-serif dg-violet" style="font-size:30px">{{ t.index.when }}</text>
      <text x="744" y="252" class="dg-b dg-violet">{{ t.index.whenSub }}</text>
      <text v-for="(l, i) in t.index.note" :key="i" x="744" :y="276 + i * 20" class="dg-note">{{ l }}</text>
    </DgStep>
  </svg>
</template>
