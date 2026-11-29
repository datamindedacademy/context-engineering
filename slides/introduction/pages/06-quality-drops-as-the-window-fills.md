---
layout: default
outline: 6
label: 'Why more context makes answers worse'
class: sm
clicks: 2
notes: introduction/notes/06-quality-drops-as-the-window-fills.md
diagram:
  test: ["same model, same task:", pick the right one of, 8 look-alike requests]
  y: SCORE
  x: TOKENS IN THE WINDOW
  ticks: [8K, 16K, 32K, 64K, 128K, 256K, 512K, 1M]
  scores: [97.3, 91.4, 97.2, 90.5, 86.0, 79.3, 57.5, 36.6]
  first: "97%"
  last: "37%"
---

# Quality drops as the window fills

<IntroQualityDrops />

<p class="sm-src" v-click="1">Source: OpenAI, <a href="https://openai.com/index/introducing-gpt-5-4/">Introducing GPT-5.4</a>, Mar 2026</p>
