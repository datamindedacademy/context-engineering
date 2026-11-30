---
layout: default
outline: 26
label: 'Exercise'
class: sm
clicks: 2
notes: rag/notes/26-notebook.md
diagram:
  ticket:
    cap: THE NOTEBOOK
    text: "You build the search of this chapter yourself, step by step."
    file: exercises/1-rag/rag_pipeline.ipynb
  steps:
    cap: THE FOUR STEPS
    rows:
      - { icon: chunk, text: 'Chunking: cut a policy page into chunks' }
      - { icon: vector, text: 'Embedding: turn a text into a vector' }
      - { icon: index, text: 'The pipeline: an index, and a search over it' }
      - { icon: repair, text: 'The answer: the passages go to the model' }
  viewer:
    main: 'Each step has one TODO'
    cmd: 'kernel: .venv'
    note: 'change one value, run the cell, read the result'
---

# Notebook: build a search by hand

<RagExercise />
