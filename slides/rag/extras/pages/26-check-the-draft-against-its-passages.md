---
layout: default
outline: 26
label: 'Extras'
class: sm
clicks: 3
notes: rag/extras/notes/26-check-the-draft-against-its-passages.md
diagram:
  ticket:
    cap: TICKET
    lines: ["“The vacuum cleaner I ordered arrived", "with a cracked dust container. I want a refund.”"]
  draft:
    cap: DRAFT REPLY
    claims: ["“You get a full refund.”", "“You can keep the vacuum cleaner.”"]
  source:
    cap: ITS SOURCE IN THE PASSAGES
    found: ["policy: broken on arrival", "full refund within 30 days"]
    none: ["same policy: only under 150 euro", "this vacuum cleaner: about 190 euro"]
  again:
    cap: SEARCH AGAIN
    query: "query: broken item of 150 euro or more"
    found: ["policy: items of 150 euro or more", "photo required, the item comes back"]
    fix: "reply: ask for a photo, send a return label"
---

# The agent checks its draft against its sources and searches again

<RagCheckDraft />
