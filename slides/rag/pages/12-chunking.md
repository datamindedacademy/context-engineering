---
layout: default
outline: 12
label: 'Designing a good RAG'
class: sm
clicks: 3
notes: rag/notes/12-chunking.md
diagram:
  bySize:
    cap: CUT EVERY 200 CHARACTERS
    chunks:
      - "… Clothing may be tried on. Tags must"
      - "still be attached. Underwear, …"
    note: the rule is cut in half
  byHeading:
    cap: CUT AT EACH HEADING
    chunk: "… Clothing may be tried on. Tags must still be attached. …"
    note: the rule stays whole
  alone:
    cap: A CHUNK ALONE
    note: which page? still valid?
    lines: [You can return most items, within 14 days of delivery.]
  context:
    cap: "WITH ITS DOCUMENT'S CONTEXT"
    lines: ["Returns policy, archived:", replaced on 15 January 2026.]
---

# Chunking: cut where the meaning holds, and give each chunk its document's context

<RagChunking />
