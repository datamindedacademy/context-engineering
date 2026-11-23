# Context engineering: Introduction

The story of the Introduction: what it argues, its spine, and why each decision was made. Once the storyboard is approved, the cards live in `outline.md`; change a slide there and log the reason here.

## Decision log

### Pre-flight (20 November 2026)

`preflight.md`: every point of the 18 November dry-run transcript about the Introduction (with line numbers and quotes), what was decided, what changed (the support agent replaced the trip planner), the current 24 slides against the feedback, and primary sources on context engineering.

### First round (20 November 2026, user decisions)

- Way: generated (three proposals and a judge), as for RAG.
- Shape: principle, then example: each part opens with a principle and then shows it on the support agent.
- Main message: the right context at the right time; remove fluff and keep only what is necessary. Evaluation is mentioned, not a driving force.
- The central picture is the window with the four moves around it; it must be a better picture, designed later; for now the same picture and move names must hold across chapters.
- The four moves are named once, with no slide per move; the close gives no chapter one move; no links between chapters on the slides.
- "Do in code what needs no model" belongs here, under the main message.

### Generated storyboard (20 November 2026)

Three proposals and a judge (`.rework/intro-rework/restructure/`): 15 slides (24 today). Working copy below, for the user's feedback; not yet written into `outline.md`.

### Second round (20 November 2026, user decisions)

- The storyboard stays a working copy until the user gives feedback on the Introduction and RAG together.
- Slide 11 (the orders tool returns one order, not the whole history) is "load it just in time", in every chapter; "shrink what is there" means cutting what is already in the window. The example file's Introduction row calls it shrink: the slides follow this decision.
- The Summary shows the four moves with none lit; each technology chapter's Summary lights its own.
- The ticket stays general (a broken item), the same across the Introduction, RAG and Skills.

### Rework to Mario's shape (23 November 2026, user decisions)

- The 20 November storyboard is superseded (copy in `.rework/intro-rework-2/story-2026-11-20.md`).
- Three parts with dividers, like Mario's chapters, then "What to remember": 1) What the agent sees, 2) Why more context makes answers worse, 3) Context engineering: the rule and the four moves together.
- Principle first, then the support agent shows it. The context window is on the first slide.
- One slide on the tool as a function (name, description, result).
- One plain slide names the four moves; the diagram is designed later, separately.
- The ticket and its values wait for the exercises: placeholders, no invented numbers.
- Way: the interview started, then the user chose generated (three proposals and a judge, `.rework/intro-rework-2/restructure/`).
- The user likes the flow of the 14 slides (23 November 2026).
- Extras: a section after "What to remember" holds slides that are not in the flow but can be integrated later. First extra: context compaction ("shrink what is there"), which no technology chapter covers. The judge's backups go there too (how much an agent reads, attention is shared, the middle is read worst, more tools worse choices).
- AGENTS.md is an extra too (user, 23 November 2026): something the speaker may mention.
- "Measure every method on your own tickets": spoken on "What to remember" only (it points to the test that closes each technology chapter); no slide text in the Introduction.

### Written down (23 November 2026)

- Written down on 23 November 2026; flow approved by the presenter.
- Clean start: the old pages, notes and chapter components were removed (backup branch backup/pre-clean-2026-11-23); new slides follow the look of Mario's chapters.
- The part dividers and the Extras divider are cards in `outline.md` (Type: Section divider) with their own pages, so the deck shows them in order. The cards are renumbered with the dividers: 20 slides and 4 dividers, 24 cards.

## The story

**Question.** What does the model read at each step, and how do you keep only what that step needs?

**Big idea.** The right context at the right time: keep only what the step needs in the window.

**Promise.** After the Introduction, you can look at an agent's window at one step, say what that step needs, and keep the rest out: in code, in a smaller tool result, or in notes outside the window.

From: they give the agent a tool that returns all the data and trust the big window. To: they ask of each piece in the window "does this step need it?".

| Part | Question | GOAL | TRADE-OFF | Slides | Minutes |
| --- | --- | --- | --- | --- | --- |
| 1 What the agent sees | What does the model have to work with at each step? | Know what is in the window at each step. | Tools let the model act and see the store's data, and all they return stays in the window for every later step. | 1 to 5 | 9 |
| 2 Why more context makes answers worse | It all fits, so why not give the model everything? | Answers that stay right for the whole ticket. | Each piece you add may help one step, and it is one more thing to mix up at every later step. | 6 to 8 | 5 |
| 3 Context engineering: the rule and the four moves together | What belongs in the window, and how do you keep the rest out? | The right context at the right time. | Too little and the model guesses; too much and it gets lost. `[added]` What you keep out must be easy to bring back. | 9 to 15 | 12 |
| What to remember | What do you take away? | | | 16 | 2 |
| Extras | Good slides outside the flow, for the presenter to integrate later. | | | 17 to 23 | |

Each Part opens with a divider ("Introduction · Part N of 3"), and the Extras open with one. The dividers are cards in `outline.md`: 1, 6, 10 and 18. The slide ranges above count them.

## The cards

The cards are in `outline.md`: one copy of each card. Change a slide there, and log the reason here.

### Visual plan (23 November 2026, user decisions)

- The main picture is the context window, drawn like Mario's (vertical frame, fills from the floor, slabs: instructions, tool list, ticket, then tool results and the reply).
- The tool slide is abstract, not code: a procedure with an input and an output, and how it meets the context window (description in, result in).
- The evidence chart is redrawn in the deck's style, with the source cited.
- Writers use the impeccable skill for visual design. The user gives feedback on the pictures after the slides are rendered, not before.
- Visual lines are in the cards (`outline.md`).

### Research picks (23 November 2026, user decisions)

- The evidence for "more to read, worse results" is OpenAI's own MRCR test (GPT-5.4, 97% down to 37%), redrawn as a chart. LOCA-bench stays in the notes.
- The slide "A similar but wrong fact misleads more than unrelated text" is dropped: a weak motivator. Part 2 is the chart, then the reply from the wrong order. The look-alike point is spoken on the chart slide.
- The real bug report for the orders tool slide is in the notes only.
- "Code costs no tokens" was too strong: only the script's output costs tokens.
- The history of the term "context engineering" is one spoken line (the term took off in 2025).
- Research files: `research/A.md`, `research/B.md`, `research/B-alternatives.md`, `research/C.md`.

