---
layout: default
outline: 10
label: 'Knobs 1 to 3'
clicks: 3
diagram:
  caption: "failed retrievals: the right passage is not in the top 20"
  stats:
    - { value: "5.7%", label: embeddings alone }
    - { value: "3.7%", label: knob 1 · context per chunk }
    - { value: "2.9%", label: knob 2 · + keyword search }
    - { value: "1.9%", label: knob 3 · + reranking }
notes: rag/notes/10-fewer-failed-retrievals.md
---

# Fewer failed retrievals

<RagPipe :knob="$clicks" small />
<RagEvidence />

<p class="sm-src">Anthropic, Introducing Contextual Retrieval, 2024</p>
