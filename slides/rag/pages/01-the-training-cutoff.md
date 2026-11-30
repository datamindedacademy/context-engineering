---
layout: default
outline: 1
label: 'The problem'
class: sm
clicks: 2
notes: rag/notes/01-the-training-cutoff.md
diagram:
  years: [2023, 2026]
  legend: [training cutoff, release]
  models:
    - { name: GPT-4o, cutoff: 2023-10, release: 2024-05 }
    - { name: Claude 3.7 Sonnet, cutoff: 2024-10, release: 2025-02 }
    - { name: Gemini 2.5 Pro, cutoff: 2025-01, release: 2025-03 }
    - { name: GPT-5, cutoff: 2024-10, release: 2025-08 }
    - { name: Claude Opus 4.5, cutoff: 2025-05, release: 2025-11 }
    - { name: GPT-5.5, cutoff: 2025-12, release: 2026-04 }
    - { name: Claude Opus 5.5, cutoff: 2026-06, release: 2026-09 }
    - { name: Gemini 4 Carbon, cutoff: 2026-03, release: 2026-11 }
    - { name: GPT-6.2 Sol, cutoff: 2026-06, release: 2026-11 }
  mark: 3
  gap: released 10 months after its cutoff
  yours: ["Your own documents are not in the training data of any model."]
---

# Every model stops learning at its training cutoff

<RagCutoff />

<p class="sm-src">Sources: the model pages of <a href="https://developers.openai.com/api/docs/models/gpt-5">OpenAI</a>, <a href="https://www.anthropic.com/transparency">Anthropic</a> and <a href="https://aistudio.google.com/docs/models/gemini-2.5-pro">Google</a>, November 2026</p>
