---
layout: default
outline: 12
label: 'Designing a good RAG'
class: sm
clicks: 4
notes: rag/notes/12-chunking.md
diagram:
  page:
    cap: A WHOLE PAGE
    note: ["many ideas, one point", fills the window]
  chunks:
    cap: ONE IDEA PER CHUNK
    note: [one point each, only the match enters]
  methods: Chunking methods differ, and so do the results.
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
    note: a return rule? for which items?
    lines: ["If a size does not fit, the customer can", return the item and order another size.]
  context:
    cap: "WITH ITS DOCUMENT'S CONTEXT"
    lines: ["From the size guide, “Clothing sizes”;", the time limit is in the returns policy.]
---

# Chunking: one idea per chunk

<RagChunking />
