---
layout: default
outline: 14
label: 'In the agent'
clicks: 3
diagram:
  index: an index
  indexNote: millions of texts
  window: WINDOW
  slots: [instructions, passage, passage]
  poisoned: 5 poisoned texts
  poisonedNote: for one target question
  poisonedSlot: poisoned text
  rate: 90%
  rateNote: attack success rate
  takeaway: A poisoned text reaches the window like any other passage.
notes: rag/notes/14-five-texts-among-millions.md
---

# Five texts among millions

<RagPoisoning />

<p v-click="1" class="sm-src">Zou et al., PoisonedRAG, USENIX Security 2025</p>
