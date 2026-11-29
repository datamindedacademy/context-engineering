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

### Feedback round 1 (24 November 2026, user decisions)

- The first content slide shows three limits of a model, each leading to a tool: it can't act (it only writes text); it knows only its training (up to a date, and nothing of yours); it predicts, so an exact answer can be wrong. Said with care: the step that runs in code is exact; whether the model calls the tool, and with which input, is still a prediction. The context window stays on this slide. Title: "A model only writes text".
- The tool slide answers the three limits: a tool lets the model act, look up what it was not trained on, and compute exactly. Its drawing stays abstract (a box with input and output, its description in the tool list, its result into the window). Title: "A tool does what the model can't".
- The loop slide shows that the window also holds the user's message (in the support agent's case, the ticket) and the model's own outputs of each turn (its tool calls and its reply), and that the model keeps nothing between calls, so the harness resends the whole window every turn. This is the main point of Part 1. Title: "The whole window is reread every turn". Floor slabs, labels and order as in Mario's chapters (instructions, tool list, ticket; then tool call, tool result; the reply last).
- New slide before the first example: the support agent on its own short slide (the store, the agent, its one tool that reads a customer's orders, what a ticket is and what the agent does for it). Then "The tool returns every order" as before.
- Part 2 stays as it is.
- Part 3, new order: the right context at the right time; do in code what needs no model (moved before the four moves); four moves shape the window, with the new diagram; one order, not the history, and the case notes, each with the small diagram and its move lit; back to the ticket; what to remember (kept; its drawings change only where a referenced slide changed).
- The four moves diagram: "one window with four marks". One context window; a slab comes in from a data stack (load it just in time); a notepad beside the window (write it outside); old slabs press into one (shrink what is there); a side window sends back one slab (isolate it). Each move with its name and one line. One shared component, `components/dg/DgFourMoves.vue`, with props for the lit moves and a small size, so the technology chapters redraw it small with their own move lit. On the four moves slide the moves appear one per click; "isolate it" as clear as the other three; the notes say a later chapter drills it down, without one chapter per move.
- Every technology chapter finds something to link back to, by name on the slides: RAG: "knows only its training" and the load mark; MCP: "can't act", the tool list reread every turn, the load mark; Skills: the instructions slab reread every turn, "do in code what needs no model", the load mark; Subagents: the reply written in the fullest window, the isolate mark, the case notes. No later chapter is named on the slides.
- Not decided by the presenter, written by the implementer (`[added]`, to confirm): the Part 1 trade-off "Tools let the model act, look up and compute, and everything stays in the window for every later turn"; the small diagram appears at an extra last click on the repair slides and on the compaction extra; column 3 of "What to remember" draws the small diagram with load and write lit.
- Numbers in the example (presenter, 24 November 2026: "within the examples, we do not name the order id ... all the numbers add cognitive load"; round numbers; relative forms). No order or customer ids on the slides. The right order is "last month's order", the words of the ticket; the look-alike is "the 2022 order". The wrong reply names the headphones "you bought in December 2022" while the ticket says last month, so it is visibly wrong without an id. The tool call is drawn as `read_orders(customer)`, and the repaired one as `read_orders(customer, item, month)`. The history is "about 90 orders", the rest "the other orders"; "about 15,000 tokens" stays. The customer is "a long-time customer" (no year), and the slides show no dates or prices of the order. The case notes hold short facts in words (last month's order, headphones, arrived broken). Published numbers with a citation stay exact (97% and 37%, the Extras charts). The exact values stay in one line at the end of each notes file ("Exact values, for the presenter") and in the cards' Sources or Open. Slides changed: 5, 6, 9, 14, 15, 16, 19; the remember slide names no order and stays as it is.
- New slide after "Back to the ticket" (presenter, 24 November 2026: "a word of advice on evaluation and the importance of it, to emphasize and refer to the future course on agent evaluation: changes that you do to alleviate the context engineering need to be validated"). Title "One ticket is not proof: measure the change": one repaired ticket is not proof; run the same set of your own tickets before and after each change to the context, and compare (the reply right or wrong, and the tokens it cost). The picture: five tickets of the exercise, a tick or a cross per run, the right replies counted as ticks; the marks are an illustration. One line points to the agent evaluation course by its role; its name is a `[speaker: ...]` marker. "What to remember" stays exactly as it is. This replaces the decision of 23 November 2026 that the test is spoken on "What to remember" only. The slides after it move one number up (What to remember 18, Extras 19 to 25).
- Part 3, second pass (presenter, 24 November 2026: "I still do not understand what happens after [the four moves slide] onwards. I don't see a proper flow there."). Diagnosis: the diagram named four moves, then one slide showed load and one showed write, shrink came in passing and isolate not at all, and the case notes had no motive. New Part 3: the right context at the right time; do in code what needs no model; four moves shape the window, now the heart of the part: one slide shows all four moves on the support agent's ticket, one per click (load it just in time: the orders tool returns one order; write it outside: the facts go to the case notes; shrink what is there: the old turns are cleared, the window holds the notes, not the turns; isolate it: a side task in its own window, only its result comes back); back to the ticket, with all four applied; one ticket is not proof: measure the change. Then What to remember, unchanged. "One order, not the history" and "The case notes" leave the flow and become Extras (18 and 19), with notes that stand alone. The diagram gets the whole slide, larger words, and the window changes with each move (DgFourMoves, new slide form; the small form is unchanged). "Do in code" leads into the first move in its Bridge. Not decided by the presenter (`[added]`, to confirm): the side task for isolate reads the whole order history in its own window and brings back one line (the customer bought the same headphones before; true in the fixtures), since the fixtures hold no thread and no photo. Part 3 is about 12 min; the deck about 30 min.

### Feedback round 2 (24 November 2026, user decisions)

The room is short on time: no bloat, few words per slide.

- New order. Part 1, What the agent sees: the limits of a model; Instructions (new); a tool; the whole window is reread. Part 2, Why more context makes answers worse: quality drops as the window fills. Part 3, Context engineering: the right context at the right time; four moves shape the window; then two practices that hold for every move, titled "For every move: do in code what needs no model" and "For every move: measure the change". Then the example block behind its own divider, "Before we move on: an example": the support agent; the whole order history; the reply comes last; back to the ticket. Then What to remember, and the Extras.
- Concepts first, example after: everything before the example block uses general labels (user message, tool, data, notes, task); no store, ticket or order words. The example terms appear in the example block, What to remember and the Extras.
- New slide "Instructions tell the model its job", right before the tool: the instructions are made of the system prompt (role, rules, tone and format) and files such as AGENTS.md (correction, same day: AGENTS.md is a row inside the one instructions block, not a separate slab); AGENTS.md files in the home folder, the repo and a subfolder add to them; read at every turn. It replaces the AGENTS.md extra.
- The tool slide ends on the model's reply to the user, after the tool result.
- The whole window slide: three context windows side by side, turn 1, turn 2, turn 3, each fuller than the last, all reread.
- The right context slide: everything available against what this step needs, no tool-specific labels.
- The four moves slide: no third line per move, general labels.
- Back to the ticket shows the moves used on the ticket (load it just in time, write it outside, shrink what is there) with the small diagram, since the four moves slide no longer shows the ticket. The side task (isolate it) left the example.
- No customer name on the slides.
- Every context window shows only the blocks the slide's point needs.
- Follow-up, same day (presenter: the example slides are introductory, "what is the agent, and what is the problem? Then we go to RAG and see some solutions swiftly"): "The tool returns every order" and "The reply comes last" merge into one slide, "Every order goes in, the reply comes last". "Back to the ticket" leaves the flow and becomes the first Extra, without the four moves diagram; no example slide shows that diagram. The example block is the divider, the support agent and the problem slide; its Bridge leads to What to remember, whose Bridge hands over to RAG. What to remember lights all four moves.
- Second follow-up, same day: no label under the ticket quote. The ticket asks "I want a refund for the broken headphones I bought last month." and the reply, added last, says "These headphones were already refunded in December 2022.", a fact from a look-alike entry, so the error shows at first sight. `[verify]` the fixtures have no refunded 2022 order yet.
- Implementer's choices (`[added]`, to confirm): the divider for the example block (not a title on the support agent slide); no divider before the two practices, the shared title start "For every move:" links them instead; the measure slide's rows "the task you fixed, task 2 to 5"; the Instructions slide's title and three chips.

### Action points, second feedback round (27 November 2026, user decisions via `slides/ACTION-POINTS.md`)

- Link the example to Part 3 (decided form): keep the slide order; after "Every order goes in, the reply comes last", one new slide shows the support agent's full window with the four moves on it and names the chapter that repairs each part (RAG, MCP, Skills, Subagents). This lifts the rule "no chapter names on the slides" for that one slide. The example divider and the notes' bridges read as Part 3 applied.
- The Part 1 divider leaves the flow, as part of reducing the opening slides; the part name stays the label of its slides. The Part 2, Part 3 and example dividers stay.
- The testing approach is stated in the Introduction once ("For every move: measure the change") and at the end of the deck; What to remember does not repeat it.
- Implementer's choices (`[added]`, to confirm): the slide title "Each later chapter repairs one part of this window"; the example divider's title "Context engineering on the support agent". After the review of the same day: slide 15 agrees with the deck's final recap (slots passages, procedure, findings; the recap's moves per technology), MCP joins the tool list and the order history, Subagents is work that reads many records, the tags name the moves in words (no small diagrams); slides 1 to 4 carry the label "Part 1 of 3 · What the agent sees"; on the four moves slide the loaded slab stays in the window from write on.

### Reorder of the last slides (30 November 2026, presenter decision)

- New order of the end of the chapter: "For every move: measure the change", then "Each later chapter repairs one part of this window" (the map of the course, last slide of Part 3), then "What to remember about context engineering", then the example: its divider, "The support agent answers the store's tickets" and "Every order goes in, the reply comes last". The Introduction ends on the example; the next slide in the deck is the "Workshop setup" divider.
- The slides of the two example slides do not change; the notes of the moved slides and their neighbours follow the new order.
- `[open]` The map's drawing names example terms (support agent, ticket, `read_orders(customer)`, order history) before the example introduces them; a proposal is in outline card 12.

## The story

**Question.** What does the model read at each step, and how do you keep only what that step needs?

**Big idea.** The right context at the right time: keep only what the step needs in the window.

**Promise.** After the Introduction, you can look at an agent's window at one step, say what that step needs, and keep the rest out: in code, in a smaller tool result, or in notes outside the window.

From: they give the agent a tool that returns all the data and trust the big window. To: they ask of each piece in the window "does this step need it?".

| Part | Question | GOAL | TRADE-OFF | Slides | Minutes |
| --- | --- | --- | --- | --- | --- |
| 1 What the agent sees | What does the model have to work with at each step? | Know what is in the window at each step. | Tools let the model act, look up and compute, and everything stays in the window for every later turn. `[added]` | 1 to 5 | 7 |
| 2 Why more context makes answers worse | It all fits, so why not give the model everything? | Answers that stay right for the whole task. | Each piece you add may help one step, and it is one more thing to mix up at every later step. | 6 to 7 | 3 |
| 3 Context engineering: the rule, the four moves, two practices for every move | What belongs in the window, and how do you keep the rest out? | The right context at the right time. | Too little and the model guesses; too much and it gets lost. `[added]` What you keep out must be easy to bring back. | 8 to 12 | 9 |
| An example | What is the agent, and what is its problem? | See the problem on one ticket. | | 13 to 15 | 4 |
| What to remember | What do you take away? | | | 16 | 2 |
| Extras | Good slides outside the flow, for the presenter to integrate later. | | | 17 to 25 | |

Each Part opens with a divider ("Introduction · Part N of 3"); the example block and the Extras open with one too. The dividers are cards in `outline.md`: 1, 6, 8, 13 and 17. The slide ranges above count them.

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

