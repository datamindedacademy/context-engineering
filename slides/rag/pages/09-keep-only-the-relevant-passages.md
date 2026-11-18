---
layout: default
outline: 9
label: 'Knob 3'
clicks: 4
diagram:
  retriever: retriever
  passages: passages
  generator: generator
  rerank:
    cap: RERANKING
    keep: [passport · current, saved guide · entry rules]
    drop: passport · old
    note: [reads the question and, each passage together]
  compress:
    cap: COMPRESSION
    file: trip file · last Lisbon trip
    line: We loved the area below the castle.
  correct:
    cap: CORRECTIVE RETRIEVAL
    drop: saved guide · tram routes
    note: "every grade low: search again"
  takeaway: Search wide, pass on few.
notes: rag/notes/09-keep-only-the-relevant-passages.md
---

# Keep only the relevant passages

<RagPipe :knob="3" small />
<RagKeepRelevant />

<p v-click="1" class="sm-src">Anthropic, Introducing Contextual Retrieval, 2024<span v-click="3"> · Yan et al., Corrective Retrieval Augmented Generation, 2024</span></p>
