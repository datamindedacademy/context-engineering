---
layout: default
outline: 30
label: 'Extras'
class: sm
clicks: 2
notes: rag/extras/notes/30-a-long-window-against-rag.md
diagram:
  cap: "AVERAGE SCORE OF ONE MODEL ON NINE LONG-DOCUMENT TASKS"
  max: 50
  tokens: TOKENS
  bars:
    - { label: the whole document in the window, cost: all of them, share: 1, value: 48.7 }
    - { label: "RAG: five chunks", cost: a small part, value: 32.6 }
    - { label: a route between the two, cost: "61%", share: 0.614, value: 48.9 }
---

# A long enough window can beat RAG on quality, at a higher cost

<RagLongWindow />

<p class="sm-src">Source: Li et al., <a href="https://arxiv.org/abs/2407.16833">Retrieval Augmented Generation or Long-Context LLMs? A Comprehensive Study and Hybrid Approach</a>, Jul 2024</p>
