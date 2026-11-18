---
layout: default
outline: 11
label: 'Knob 4'
clicks: 4
diagram:
  window: WINDOW
  generator: generator
  instructions:
    cap: INSTRUCTIONS
    lines:
      - Answer from the passages.
      - If they don't hold the answer, say so.
      - Name the source of each claim.
  order:
    passage: passage
    sources: [saved guide · entry rules, passport · current]
    question: question
    note: last, after the passages
  images:
    cap: IMAGES
    doc: PASSPORT
    line: Date of expiry 14 MAR 2031
  finetune:
    cap: FINE-TUNING
    label: "training on your domain: rarely first"
notes: rag/notes/11-give-the-generator-the-right-goal.md
---

# Give the generator the right goal

<RagPipe :knob="4" small />
<RagRightGoal />

<p v-click="2" class="sm-src">Anthropic, Prompting best practices, 2026<span v-click="3"> · Faysse et al., ColPali, ICLR 2025</span></p>
