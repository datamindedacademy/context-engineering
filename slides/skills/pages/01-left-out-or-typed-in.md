---
layout: default
outline: 1
label: 'The problem'
class: sm
clicks: 4
notes: skills/notes/01-left-out-or-typed-in.md
diagram:
  ticket: ["“My headphones from order 4417", "arrived broken. I'd like", "my money back.”"]
  customer: Lena Vos
  agent: support agent
  runs:
    - cap: RUN 1
      main: Refunds 89 euro at once
      note: never checks the delivery date or the policy
    - cap: RUN 2
      main: Asks for a photo and the item back
      note: the policy asks for neither under 150 euro
    - cap: RUN 3
      main: Counts 34 days from the order date
      note: "past the 30 days: no refund"
  typed:
    cap: TYPED IN
    main: Each colleague types it from memory
    note: the steps change with who types them
---

# Left out or typed in, the procedure changes with every ticket

<SkillThreeRuns />
