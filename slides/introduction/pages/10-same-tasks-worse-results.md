---
layout: default
outline: 10
label: 'Why not everything'
clicks: 4
diagram:
  yLabel: tasks solved
  xLabel: "tokens to read: 8K → 256K"
  alt: Accuracy of seven models falling as the environment description grows from 8K to 256K tokens
  marks: [8K, 256K]
  drop:
    value: ["72%", "72% → 21%"]
    label: [8K tokens to read, "8K → 256K tokens, same tasks"]
  rot:
    cap: CONTEXT ROT
    line: Everything fits, and the answers still get worse.
  bigger:
    cap: A BIGGER WINDOW
    value: "85% → 26%"
    label: finding hidden items, 128K → 1M tokens
notes: introduction/notes/10-same-tasks-worse-results.md
---

# Same tasks, worse results with more to read

<IntroContextRot />

<p class="sm-src">Zeng et al., LOCA-bench, ICML 2026 · Chroma, Context Rot, 2025 · Google DeepMind, Gemini 3.1 Pro model card, 2026</p>
