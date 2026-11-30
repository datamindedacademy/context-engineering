---
layout: default
outline: 24
label: 'When to use RAG, or not'
class: sm
clicks: 2
notes: rag/notes/24-how-you-retrieve-depends-on-the-use-case.md
diagram:
  cols: [WHAT IT LOOKS FOR, HOW IT RETRIEVES, WHAT COMES BACK]
  support:
    cap: SUPPORT AGENT
    query: "“send the sweater back”"
    method: [search by meaning, an index of vectors]
    result: "returns: 30 days of delivery"
  coding:
    cap: CODING AGENT
    query: "class UserSession"
    method: [grep, an exact search of the files]
    result: "auth/session.py:18"
  say: "Both are RAG: the agent retrieves first, then generates."
---

# How you retrieve depends on your use case

<RagUseCase />
