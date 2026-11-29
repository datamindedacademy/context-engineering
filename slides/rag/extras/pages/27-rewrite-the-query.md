---
layout: default
outline: 27
label: 'Extras'
class: sm
clicks: 3
notes: rag/extras/notes/27-rewrite-the-query.md
diagram:
  ticket:
    cap: THE TICKET AS THE QUERY
    lines: ["“The merino sweater I bought last month", "is too small. Can I send it back?”"]
  rewrite: the model rewrites it
  query: { cap: "REWRITTEN: WHAT TO LOOK FOR", text: how many days to return an item }
  first: FIRST RESULT
  results:
    - { label: ["past case: another customer,", "the same sweater, too small"] }
    - { label: ["policy: returns"], note: "a rule, not another customer’s story" }
  say: "The tool’s description tells the model: ask for the rule, don’t paste the ticket."
---

# Rewrite the ticket into a query before you search

<RagRewriteQuery />
