---
layout: default
outline: 15
label: 'Designing a good RAG'
class: sm
clicks: 3
notes: rag/notes/15-embedding-models-differ.md
diagram:
  rows:
    - { k: Languages, v: "English only, or more than 100", why: "The model must know the language of your documents and users." }
    - { k: Domain, v: "general text, or code, law, finance", why: "A domain model knows the words of the field." }
    - { k: Vector size, v: "384 to 3,072 numbers per text", why: "More numbers can express finer differences between texts." }
    - { k: Input length, v: "512 to 32,000 tokens per text", why: "A longer limit lets you embed a longer chunk as a whole." }
---

# Embedding: models differ in four ways

<RagEmbeddingDiffer />
