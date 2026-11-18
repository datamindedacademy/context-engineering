---
layout: default
outline: 8
label: 'Knob 2'
clicks: 3
diagram:
  when: "every time,"
  whenSub: at query time
  question: [Can I travel to Japan, with my passport?]
  retriever: retriever
  rewrite:
    cap: QUERY REWRITING
    queries:
      - current passport, date of expiry
      - entry rules for Japan
  route:
    cap: ROUTING
    sources: [identity papers, past trips, saved guides]
    note: or a provider, over MCP
  hybrid:
    cap: HYBRID SEARCH
    modes: [by meaning, by exact words]
    note:
      - a passport number,
      - a country name
notes: rag/notes/08-search-in-the-right-direction.md
---

# Search in the right direction

<RagPipe :knob="2" small />
<RagRightDirection />
