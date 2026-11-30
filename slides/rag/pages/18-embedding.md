---
layout: default
outline: 18
label: 'Designing a good RAG'
class: sm
clicks: 3
notes: rag/notes/18-embedding.md
diagram:
  differ:
    cap: EMBEDDING MODELS DIFFER IN
    rows:
      - { k: Languages, v: "English only, or more than 100 languages" }
      - { k: Domain, v: "general text, or code, law, finance" }
      - { k: Vector size, v: "384 to 3,072 numbers per chunk" }
      - { k: Input length, v: "512 to 32,000 tokens per chunk" }
      - { k: Where it runs, v: "on your own machine, or a paid API" }
  ranks:
    cap: "RANK OF THE RETURNS RULE, 44 PAGES"
    groups:
      - q: "“can I return a sweater that is too small”"
        rows:
          - { model: small English model, rank: 8, bad: true }
          - { model: larger English model, rank: 2 }
      - q: "The same question in Dutch"
        rows:
          - { model: small English model, rank: 22, bad: true }
          - { model: multilingual model, rank: 3 }
  rule: "A new model means a new index."
---

# Embedding: the model changes the results

<RagEmbedding />
