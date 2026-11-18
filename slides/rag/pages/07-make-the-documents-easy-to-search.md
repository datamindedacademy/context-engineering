---
layout: default
outline: 7
label: 'Knob 1'
clicks: 3
diagram:
  tokenize:
    cap: TOKENIZATION
    tokens: [We, loved, the, area, below, the, castle, "."]
    note: "tokens: pieces of words"
    size: [chunk size is, counted in tokens]
  chunk:
    cap: CHUNKING
    chunk: We loved the area below the castle.
    question: Which city? Which trip?
    context: "From the trip file of the last Lisbon trip:"
    note: context per chunk
  index:
    cap: INDEXING TIME
    steps: [chunk, embed, store]
    when: "once,"
    whenSub: at indexing time
    note: [when a document, is added]
notes: rag/notes/07-make-the-documents-easy-to-search.md
---

# Make the documents easy to search

<RagPipe :knob="1" small />
<RagEasyToSearch />

<p v-click="2" class="sm-src">Anthropic, Introducing Contextual Retrieval, 2024</p>
