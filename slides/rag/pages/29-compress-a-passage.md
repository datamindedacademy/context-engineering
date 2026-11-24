---
layout: default
outline: 29
label: 'Extras'
class: sm
clicks: 2
notes: rag/notes/29-compress-a-passage.md
diagram:
  ticket: { cap: TICKET, text: "“The merino sweater I bought last month is too small. Can I send it back?”" }
  passage:
    cap: "PASSAGE · POLICY: RETURNS"
    lines:
      - { text: ["You can return most items within 30 days of delivery", "for a full refund of the item price."], keep: true }
      - { text: The item must be unused and in its original packaging., keep: true }
      - { text: Clothing may be tried on. Tags must still be attached., keep: true }
      - { text: ["Underwear, opened hygiene products (such as toothbrush", "heads) and gift cards cannot be returned."] }
  window:
    cap: CONTEXT WINDOW
    base: [instructions, tool list, ticket]
    call: tool call
    query: a query about returns
    cut: ["returns: 30 days of delivery,", "unused, original packaging,", "tags still attached"]
  note: 3 lines of 4
---

# Cut each passage down to the lines that answer the ticket

<RagCompressPassage />
