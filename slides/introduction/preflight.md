# Introduction: pre-flight

Rewritten on 23 November 2026 by the pre-flight reader (course-rework-v2), after the course brief was rewritten the same day to follow Mario's MCP and Subagents chapters. The first version (20 November) held the same transcript points; its decisions are now sorted into what still holds and what the new brief overrides. The Sources section at the end is the researcher's, unchanged since 20 November.

Read for this version: `slides/COURSE-BRIEF.md` (23 November, 94 lines), `slides/RUNNING-EXAMPLE.md` (19 November, 80 lines), `slides/introduction/story.md` (20 November, 158 lines), `.claude/course-rework.md`, `slides/parts/01-introduction.md`, Mario's `slides/parts/05-mcp.md` and `slides/parts/03-subagents.md` (grepped, not read whole), the branch `origin/exercises/setup` (commit 2935f12, 23 November), and git. Line numbers below are the lines of those files. "Transcript NN" is a line of the 18 November dry-run transcript (section 1).

## Decided

### Still holds

- **Course rule and main message:** the right context at the right time; remove fluff and keep only what is necessary (brief 30; story.md 15; transcript 266, 275 to 277).
- **The Introduction is introductory, not the technology pattern:** principle, then example (brief 56; story.md 14; transcript 66 to 69, 239 to 241).
- **What it teaches:** what the model reads at each step, why more in the window makes answers worse, the course rule, do in code what needs no model, and the four moves by name (brief 58).
- **Do in code what needs no model** is a principle of the Introduction; technology chapters name it and do not explain it again (brief 34; story.md 18; transcript 163 to 173).
- **Move names**, the same in every chapter and in the notes: load it just in time, write it outside, shrink what is there, isolate it. "Load it just in time" is a tool or search that brings in only what the step needs; "shrink what is there" cuts what is already in the window (brief 32).
- **The one-order tool is "load it just in time"** (story.md 27; it now matches the brief's definition, brief 32).
- **The four moves are named, with no slide per move**; the Introduction may say that later chapters drill each move down, and it gives no chapter one move on a slide (brief 60; story.md 17; transcript 41 to 45, 87, 96).
- **Previews of later chapters stay at goal level** (brief 60; user memory "Intro previews stay high level").
- **No links between chapters on the slides** (brief 51; story.md 17).
- **The running example** is the store's support agent, hypothetical, with the terms of `RUNNING-EXAMPLE.md` word for word (brief 66 to 67; RUNNING-EXAMPLE 5, 31 to 62).
- **The agent at the start:** a bare loop with one tool that reads the customer's orders (RUNNING-EXAMPLE 29, 72). The exercise agent matches: one function `read_orders(customer_id)` that returns every order of the customer (tools.py 18 to 27; `store/__init__.py` 72 to 75, "The whole order history").
- **The Introduction's row of the chain** (RUNNING-EXAMPLE 72): problem, the whole order history for one order, and many turns later all of it still in the window; obvious fix, give it everything; method, the window as a budget and the case notes; still wrong at the end, the agent answers from what models know about stores in general.
- **The repair leaves the case notes and the orders tool**: RAG, MCP and Subagents all start from them (RUNNING-EXAMPLE 73; MCP 23; Subagents 25).
- **The room:** data engineers who know agent, harness and tool from the precursor course (brief 14 to 15; transcript 36, 257).
- **Chapter order:** Introduction, RAG, MCP on day 1; recap, Skills, Subagents on day 2 (brief 7).
- **Keep simple concepts simple; cut rather than pad; no AI writing tics** (brief 23 to 24; transcript 36).
- **Evidence:** a citation line only on a slide with a picture from a source or a specific value; sourced numbers that are not the point go in the notes (brief 79, 81; repo profile, House rules; transcript 29 to 33, 247).
- **One everyday comparison per idea, spoken in the notes** (brief 83).

### New in the 23 November brief

- **It opens with the support agent and its first ticket** (brief 58).
- **It sets up the objects that the technology chapters reuse, drawn the way they come back** (brief 59):
  - the context window as a vertical frame that fills from the floor up;
  - the slabs for instructions, tool list and ticket;
  - the reply written at the end of a full window;
  - quality dropping as the window fills;
  - the orders tool;
  - the case notes.
- **It ends with a "What to remember" slide** in the technology chapters' form: four takeaways in four columns, each with one small drawing from the chapter, one per click, no example (brief 45, 61).
- **Concrete values from the exercise fixtures**: ticket text, order numbers, dates, record counts, store rules. Slides and exercises use the same tickets. A value the slides need and the fixtures lack is added with Mario, not invented (brief 68).
- **Notes may link back:** every technology chapter links back to the Introduction in its notes where it meets one of its objects (brief 51, 60).
- **Headlines are the slide titles:** one claim each, short, no title repeated (brief 50).
- **No fixed minutes per chapter:** quality decides; the first note still gives the minutes per part (brief 10).
- **Speaker notes in Mario's form** (brief 72 to 75): the divider's notes give owner, duration, the flow with minutes per part, the slides that can go fast, the takeaway, the running example; each slide's notes start with the minutes, mark `[click]`, and end with "Bridge:".
- **History is context, not a lecture:** years, a few lines, inside a slide (brief 25).
- **Visual style:** the Introduction's (`styles/introduction.css`, `introduction/patterns.md`), with the HTML helpers of `styles/subagents-mcp.css` (brief 87). Ege's chapters keep pages, notes files and components (brief 88).
- **The storyboard is made by interview** (coordinator, 23 November).

### Superseded

- "Examples stay general; the ticket stays a broken item, the same across the Introduction, RAG and Skills" (story.md 29; rag/story.md 23, 52) is superseded by concrete values from the fixtures (brief 68).
- "The Summary shows the four moves with none lit; each technology chapter's Summary lights its own" (story.md 28) is superseded by the "What to remember" form (brief 45, 61).
- "The central picture is the window with the four moves around it" (story.md 16) and "the four moves are the running diagram, each chapter lights its own" (preflight of 20 November) are superseded: the diagram is designed separately, later, and storyboards leave no slide for it (brief 33).
- "Evaluation once per chapter, not a refrain" and "evaluation mentioned, not a driving force" (story.md 15) are superseded by "test the method on your own tickets", the second message of every technology chapter, closing its Part 3 (brief 31). For the Introduction: the brief's Introduction section (brief 54 to 62) does not list it, so the Introduction does not need a test slide; whether it names the message is open (see Still open).
- "No links; links back developed later" (preflight of 20 November) is superseded by brief 51 and 60: links back sit in the notes of each technology chapter.
- "The storyboard stays a working copy until the user gives feedback on the Introduction and RAG together" (story.md 26) is superseded: the Introduction is reworked first (brief 94).
- "Way: generated (three proposals and a judge)" (story.md 13) is superseded: the storyboard is made by interview (coordinator).

## Changed since the last session

### 1. Mario's chapters (commits 9da1d29 and 13b1bd6)

What MCP (`slides/parts/05-mcp.md`) expects the Introduction to have established:

- 23: the agent "has the tool that reads the customer's orders, the case notes from the Introduction, and the search over the policies and past cases from RAG".
- 77: the orders tool "we wrote by hand in the Introduction". The Introduction shows the orders tool as a function in the agent's own code.
- 85: "Remember the limits of the model from the Introduction: it is frozen in time and can't act."
- 129: "The support agent already has one tool, the orders tool from the Introduction" (this line forgets the policy search of line 23).
- 266: "the agent loop from the Introduction. The model sees a list of tools, asks for a call, the harness runs it and puts the result in the window."
- 272: "Everything from the Introduction about tools still holds" (judge a server by its tool list, its descriptions and the size of its results).
- 439: "Same rule as in the Introduction: the agent can only choose what it can tell apart." The Introduction has a rule on tool descriptions.
- 480 to 560: the window drawn as `dg-window` with the cap "CONTEXT WINDOW", the slabs `instructions`, `tool list`, `ticket`, then `tool call`, `tool result`; a second window "CONTEXT WINDOW · 200K TOKENS".
- 623: "The fix for tool bloat is the same move as in the Introduction: load it just in time", with a restaurant comparison (the menu, 508 to 511, 569, 623).
- 988: Shopify's server "replaces our hand-written orders tool".
- 746, 1065: "only what the next step needs" for tool results, the same idea as the Introduction's one-order tool.

What Subagents (`slides/parts/03-subagents.md`) expects:

- 25: "By now it has the orders tool and the case notes (Introduction)".
- 33 and 1063: "The context window is the Introduction's vertical frame that fills from the floor up."
- 40 to 76: the window with `instructions`, `tool list`, `ticket`, raw records, and "reply written at the end of a nearly full window".
- 79: "In the introduction the agent learned to keep only what the step needs."
- 83: "Link back to the introduction: quality drops as the context fills, so the most important output of the task is produced exactly where the model performs worst."
- 141: "Link back to the introduction if it covered the context-engineering strategies (write, select, compress, isolate): this is 'isolate'."
- 248: "the same agent loop as in the introduction: call the model, run the tools it asks for, add the results to its own context, repeat."
- 479: findings written to a file, read only if needed: "The case notes work the same way."
- 776 and 1065 to 1067: the main agent writes which order each issue is about to the case notes; the findings "land on top of the ticket and the case notes". The repair window (1040 to 1062) draws `case notes` as a slab inside the main agent's window, above the ticket.

Terms Mario uses for the window and its contents:

- Slabs: `instructions`, `tool list`, `ticket` (MCP 487 to 499, 534 to 552; Subagents 53 to 55, 104 to 105, 1043 to 1044), plus `tool call`, `tool result` (MCP 499), `case notes`, `finding`, `reply written` (Subagents 1040 to 1062).
- "Definitions" for the tool list's content (MCP 487 to 499, 580 "Load tool definitions when the task needs them").
- "System prompt" next to "instructions" (Subagents 229, 246, 292, 300, 304; MCP 793).
- "Context" and "main context" for the window (Subagents 38 "Three investigations fill the context", 90, 150, 486); "main conversation" (Subagents 392, 580).
- Other: "agent loop" (MCP 266, 292; Subagents 16, 248), "raw records", "brief", "finding", "resolution", "tool bloat" (MCP 571).

Move names Mario uses:

- "load it just in time" (MCP 623), the brief's name.
- "context isolation" and "isolate" (Subagents 90, 141).
- "write, select, compress, isolate" (Subagents 141), which the brief forbids (brief 32).

### 2. The exercises branch `origin/exercises/setup` (commit 2935f12, 23 November, not merged)

Files: `exercises/store/fixtures/` holds `customers.json`, `orders.json`, `shipments.json`, `charges.json`, `tickets.json`, `policies/` (broken-on-arrival, late-delivery, missing-items, payments, returns, shipping) and `past_cases/` (2025-10-02 broken speaker, 2025-12-11 double charge, 2026-01-20 late parcel).

The tickets (`tickets.json` 2 to 29; same in generate.py 236 to 249):

| ticket_id | customer | sent | chapter | text |
| --- | --- | --- | --- | --- |
| broken-headphones | c-1042 Lena Vos | 18 March 2026, 10:12 | MCP | "My headphones from order 4417 arrived broken. I'd like my money back." |
| three-issues | c-2087 Sam De Clercq | 18 March, 08:47 | Subagents | "Order 5120 came without the charger, 5133 is late, and I was charged twice." |
| where-is-my-kettle | c-3310 Noor Haddad | 18 March, 12:30 | Warm-up | "Hi, I ordered a kettle two days ago. When will it arrive?" |
| sweater-return | c-4471 Jonas Peeters | 18 March, 15:05 | Warm-up | "The merino sweater I bought last month is too small. Can I send it back?" |

The two warm-up tickets in detail (generate.py 218 to 231; counts computed from `orders.json`):

- **where-is-my-kettle.** Order 5140, placed 16 March 2026: electric kettle (34.90) and USB-C cable (9.90), 49.79 euro with the 4.99 shipping fee, status "shipped". Shipment: picked up 17 March, in transit 18 March, promised by 20 March. The order record has no delivery date: only the shipment holds `promised_by` (generate.py 83 to 107, 133). The bare agent can see "shipped" but not when it arrives; that is MCP's problem (RUNNING-EXAMPLE 74). Noor has 13 orders; one older order, 2538 (12 September 2024), also holds an electric kettle: a near miss.
- **sweater-return.** Order 5011, placed 24 February 2026: merino sweater, 69 euro, delivered 27 February (in the shipment only). Return rule: 30 days of delivery, tags attached, a return label, send within 14 days, shipping fee not refunded (policies/returns.md 8 to 20). The bare agent has no policies, so it answers from what models know about stores in general: the Introduction's "still wrong at the end" (RUNNING-EXAMPLE 72). Jonas has 7 orders; one older order, 2812 (5 May 2025, 281 euro), also holds a merino sweater, with a rain jacket and jeans: a near miss.

Other values:

- Today is always Wednesday 18 March 2026 (instructions.md 22; README 13; generate.py 17).
- Order history sizes: c-1042 91 orders, c-2087 47, c-3310 13, c-4471 7, c-5502 3; 161 orders in the store (`orders.json`). History ids stay below 4417 (generate.py 153 to 179).
- What `read_orders` returns for Lena (c-1042): 91 orders, about 61,700 characters of JSON, roughly 15,000 tokens by a characters-divided-by-4 estimate. For Jonas: 7 orders, about 4,300 characters, roughly 1,100 tokens. `[verify]` both with the lab viewer, which counts with the o200k tokenizer (README 85 to 86).
- Each order record holds order id, placed_at, status, items (sku, name, quantity, unit price), subtotal, shipping fee, total, currency, shipping address, payment method, notes (generate.py 83 to 107).
- Store rules: free shipping from 50 euro, else 4.99 (generate.py 18 to 19); refund limit 100 euro per ticket without approval (policies/payments.md 10); broken on arrival, full refund within 30 days of delivery, counted from the delivery date (policies/broken-on-arrival.md 8); late, refund the shipping fee when more than 3 days late; lost, no tracking event for 7 days (policies/late-delivery.md 10 to 11).
- The agent's instructions (instructions.md 1 to 22): the job in four steps (read, find the facts, decide, write the reply), "You can read the customer's orders. You cannot change anything in the store yet" (14), reply short and plain (18).
- The agent's starting tool matches the brief and RUNNING-EXAMPLE 29: one tool, `read_orders(customer_id)`, returns the whole order history (tools.py 18 to 27). The docstring note: "the docstring is context: write it for the model" (tools.py 3 to 7).
- The lab viewer draws "one small window per model call, filling from the floor up, as on the slides", violet for what is new, and "Tokens read over the run" because "the model rereads the whole window at every step" (README 75 to 83). Its blocks are named `instructions`, `ticket`, tool definitions and tool results (lab/blocks.py 30 to 79).
- Each message is a new run; the agent does not see earlier messages unless `add_history_to_context` is on (README 58 to 59).
- The MCP exercise starts from the bare `read_orders` function, not from a one-order tool or case notes (mcp_exercises.md 44 to 66).

### 3. Git

- `git status`: `slides/COURSE-BRIEF.md`, `slides/introduction/story.md` and this file are untracked; `slides/RUNNING-EXAMPLE.md` and `.claude/course-rework.md` are modified and not committed.
- `slides/COURSE-BRIEF.md`: never committed; last written 23 November 19:27 (the rewrite).
- `slides/RUNNING-EXAMPLE.md`: last commits d1995b3 (18 November) and af2a134 (18 November); the working copy dates from 19 November 14:24. No change since the last Introduction session.
- `slides/parts/01-introduction.md`: last commit af2a134 (18 November). Its notes (12 to 23) still say "24 content slides", "Four strategies", "measure on your own tasks", and carry the TODO on Claude Code. They do not follow the notes form of brief 74.
- `slides/introduction/`: last commit 114a95c (18 November). The 24 pages still use the trip planner; the window's third slab is named `question` (pages 15 to 19) or `trip request` (pages 09, 20, 22).
- Skills is being reworked in the working tree (many Skills pages, notes and components deleted). `skills/outline.md` 55 to 73 still reuses the Introduction's four-moves geometry (`IntroFourMoves`, `SkillMoves`), which brief 33 now defers.

## Still open

Questions for the presenter, for the Introduction storyboard. Each is not answered by the brief or the other sources.

1. **Which ticket opens the Introduction?** The fixtures give two warm-up tickets and two chapter tickets:
   - sweater-return (Jonas, order 5011): needs one order out of the history, has a near miss (2812), and its rule question leads to RAG;
   - where-is-my-kettle (Noor, order 5140): has a near miss (2538), but its answer needs the shipment, which is MCP's problem;
   - broken-headphones (Lena, order 4417): the largest history (91 orders), but it is MCP's ticket;
   - a new ticket, added to the fixtures with Mario.
2. **How large is the order history on the slide?** The warm-up customers have 7 and 13 orders (about 1,100 and 2,200 tokens, estimates). "The whole order history" is weak at that size. Options: use Lena's 91 orders, add orders for the chosen customer with Mario, or keep the count in the notes only.
3. **How does the Introduction name the four moves while the diagram waits?** Brief 58 wants the four moves by name; brief 33 leaves no slide for the diagram. Options: one slide with the four names and a placeholder drawing, the names in the notes of the slides that show them, or a plain list on the repair slide.
4. **Does the Introduction keep a rule on tool descriptions?** MCP 439 ("the agent can only choose what it can tell apart") and MCP 272 rely on one; the working storyboard (15 cards) has none. The old slide 21 "Say what it does and when to use it" did.
5. **Does the Introduction say "test on your own tickets"?** Options: a takeaway of "What to remember", one line in the last notes, or nothing (the technology chapters carry it, brief 31).
6. **Separator slides inside the Introduction?** Brief 62 leaves it open. Options: dividers in Mario's style ("Introduction · Part N of M"), no dividers, or a returning picture at each turn.
7. **The four takeaways of "What to remember".** Draft candidates from the brief: the model knows only its window; more in the window makes answers worse; the right context at the right time; do in code what needs no model (or: the four moves).
8. **Is there an Introduction exercise with the warm-up tickets?** The fixtures label two tickets "Warm-up" (tickets.json 20, 27); RUNNING-EXAMPLE 80 lists exercises from RAG on. The answer sets the last note's Bridge (brief 51).
9. **Which everyday comparison carries "load it just in time"?** MCP uses a restaurant menu (MCP 508 to 623); the Introduction's notes use a desk world (preflight of 20 November). Brief 83: one comparison per idea, carried on.

## Conflicts

- **The name of the one-order fix.** RUNNING-EXAMPLE 72: "Keep only what the step needs (shrink)". story.md 27 and brief 32: a tool that brings in only what the step needs is "load it just in time". RUNNING-EXAMPLE needs the fix.
- **Mario's move names.** Subagents 141: "(write, select, compress, isolate)". Brief 32: those names are not used, also not in the notes.
- **"System prompt" against "instructions".** Subagents 229, 246, 292, 300, 304 and MCP 793 say "system prompt". RUNNING-EXAMPLE 45 defines "instructions"; brief 67 asks for its terms word for word. The slabs agree (`instructions` in both chapters).
- **"Context" for the window.** Subagents 38, 90, 150, 486 ("fill the context", "main context") and "main conversation" (392, 580). RUNNING-EXAMPLE 42 to 43: the context window is the fixed-size input, the context is its content at one step.
- **The third slab.** Mario: `ticket` (MCP 480 to 560; Subagents 40 to 76) and RUNNING-EXAMPLE 53. The current Introduction pages and `IntroWindowBase` (COMPONENTS.md 52): `question` or `trip request`.
- **The tool list's content.** MCP 487 to 499 and 580: "definitions". RUNNING-EXAMPLE has no term for it; the slab is `tool list` everywhere.
- **The agent at the start of MCP.** MCP 23: orders tool, case notes and policy search. MCP 129: "already has one tool, the orders tool from the Introduction". The MCP exercise: only the bare `read_orders`, which returns the whole history, with no case notes (mcp_exercises.md 44 to 66; tools.py 18 to 27). RUNNING-EXAMPLE 72 to 73: after the Introduction the tool returns one order and the case notes exist.
- **The size of the history.** RUNNING-EXAMPLE 56: "order history: Large". Fixtures: 3 to 91 orders per customer; the warm-up customers have 13 and 7.
- **General or concrete ticket.** story.md 29, card 4 (`[added]` "The kettle I ordered leaks"), rag/story.md 23 and 52: general, a broken item. Brief 68: concrete values from the fixtures. The fixtures have no leaking-kettle ticket.
- **The four moves diagram.** story.md 16 and cards 12, 15; `skills/outline.md` 55 to 73 (Skills reuses the geometry); rag/story.md 143 (RAG lights "load it just in time"). Brief 33: designed later, no slide in storyboards.
- **The close.** story.md card 15: three takeaway lines and the four moves picture. Brief 45 and 61: four takeaways in four columns, each with a small drawing, no example.
- **Evaluation.** story.md 15 and card 14 Open: mentioned once, one sentence in the notes. Brief 31: test on your own tickets closes Part 3 of every technology chapter; the Introduction section is silent. Transcript 215, 279: in every section.
- **Title form.** rules.md, "The slide" 1: the title is the topic in a few plain words, the claim goes in the notes. Brief 50: headlines are the slide titles, one claim each (as in Mario's "It knows only what you send it"). The working cards have topic titles ("Context engineering", "Four moves") and separate claim headlines.
- **How it opens.** Brief 58: it opens with the support agent and its first ticket. Brief 56 and story.md 14: principle, then example. story.md card 1 opens with the model's limits, with no ticket. Both brief lines hold if the ticket opens the chapter and each part then goes principle first.
- **The case notes: outside or inside the window.** RUNNING-EXAMPLE 57 and story.md card 13: a file the agent writes outside the window. Subagents 1040 to 1067: `case notes` is a slab in the main agent's window, under the findings. The Introduction must show both: written out, read back in when a step needs them.
- **The divider's notes.** `slides/parts/01-introduction.md` 12 to 23: "24 content slides", "Four strategies", "measure on your own tasks". Brief 32 (move names) and 74 (notes form). The repo profile allows a change to the divider's notes only when the user asks.

## What the current Introduction storyboard keeps or loses

The 15 cards of the working storyboard (story.md 51 to 158) against the 23 November brief.

1. What a model can't do: needs change. The brief opens with the support agent and its first ticket (58); the limits stay (MCP 85 relies on "frozen in time and can't act").
2. Tools act for the model: fits. Show the orders tool as a function in the agent's code and the tool list (MCP 77, 266; Subagents 248).
3. One window, resent every turn: fits. Draw it as the vertical frame that fills from the floor up, with instructions, tool list, ticket (brief 59).
4. The whole order history: needs change. A fixture ticket and real counts instead of the `[added]` leaking kettle (brief 68).
5. Same tasks, worse results with more to read: fits. It is "quality dropping as the window fills" (brief 59; Subagents 83); it needs a drawing that comes back.
6. More to read, less attention for each: fits. Merge candidate with 5 (brief 24, keep it simple).
7. Many turns later: needs change. Add the reply written at the end of a full window (brief 59; Subagents 83); the near miss becomes a fixture order (2812 or 2538).
8. Context engineering: fits. The title must become a claim (brief 50).
9. Keep only what is necessary: fits (brief 30, remove fluff).
10. Do in code what needs no model: fits (brief 34, 58).
11. One order, not the history: fits. Name it "load it just in time" (brief 32); it is the hand-written orders tool MCP replaces (MCP 77, 988).
12. Four moves: conflicts. Brief 33 leaves no slide for the diagram; brief 58 still wants the names (Still open 3). Its Open on `IntroFourMoves` geometry is void.
13. The case notes: fits. Show them read back into the window too (Subagents 1040 to 1067).
14. Many turns later, again: needs change. The lit moves depend on the deferred diagram; the evaluation sentence depends on Still open 5.
15. Summary: conflicts. Brief 45 and 61: "What to remember", four takeaways in four columns with small drawings, no example.

Missing from the 15 cards, and expected by Mario's chapters or the brief:

- a rule on tool descriptions (MCP 439, 272);
- the reply written at the end of a full window as its own object (brief 59; Subagents 83);
- the "What to remember" slide (brief 61).

## Transcript feedback on the Introduction (dry run, 18 November 2026)

Kept from the 20 November version: every point of the dry-run transcript about the Introduction, with line numbers and quotes. Source: `~/Downloads/Untitled (2)`, speech-to-text, 294 lines. "Me" is Jesus (the remote reviewer); "Ege Özyedek" is the room microphone (Ege, Mario, Jan, Stefan), so those lines are attributed by content ("room"). RAG is written "drug", "truck" or "rug"; "superagents" are subagents. The dry run reviewed the trip-planner Introduction (commit af2a134).

The "Agreed" lines below that cite the course brief refer to its 20 November version; the Decided section above gives the current state.

### A. Too many slides on how to implement the four moves

- 41, Jesus: "these 4 slides, like the actual, like how do you implement these strategies? I would actually just remove them and talk about them when you talk about [RAG] or when you talk about skills ... I would just enumerate the principles and then go on ... If not, you are repeating this." Asks: cut slides 16 to 19; name the four moves once; the technology chapters use the names.
- 43 to 45, Jesus: "it's just repetition of the same ... they are a bit of a mess ... There's too much going on in each of these slides." Asks: the same, plus fewer elements per slide.
- 54, Jesus: "I would make it strong with the example and then I would remove each of the other slides and just go into the technologies. And then say, okay, load just in time. Yeah, this is like skills or RAGs ... [Shrink] is compaction, write it out."
- 36, Ege (self-critique while presenting 15 to 19): the isolate move "I don't really like. The agent comment here ... I want to make it a bit more abstract here and then motivate the subagents, or Mario will"; "there's a lot of AI stuff. Also, the titles are not great." Room voice in the same line: "a lot of repetition of, you see 4 moves, 4 moves, and sometimes it's even on the slide again." Asks: an abstract isolate move (not a second agent), better titles, no repeated "four moves" wording.
- 40, Ege: for isolate, "I wouldn't say a second agent here, but maybe a process."
- Agreed in the room: Ege accepted ("No, that's okay. Yeah, awesome", 46). Disagreement: Stefan wanted the moves made concrete with the example (see B).

### B. The running example: concrete or abstract first, and its strength

- 46 and 48, room (Stefan, named at 55): "here you start off very strong with the example, but then it gets a bit diluted for me. I would really stick to the example also here and make it very concrete with the example." Asks: the example through the method part too.
- 55, Stefan (relayed by Ege): "the first few slides were super, super clear ... And then it gets a bit diluted, but even before the, like the 4 principles, then I didn't really get it." Asks: a better flow already in part 2 (the evidence, 9 to 14), not only in the moves.
- 49, Jesus ("I was going to give the opposite feedback"): "for me, these are more principles and then you go and you drill on them when you talk about the actual technologies ... that travel agent ... it seems like a really weak [example]. It doesn't seem like super long, complicated tasks." Asks: principles in the Introduction, details in the chapters; a stronger example.
- 51, room: example of the moves with the trip planner ("load just in time: your past travels; write it outside: your daily plan").
- 56, Jesus: the Introduction was made without an example, and the example was merged in later: "they've emerged in a weird way".
- 66, Jan: "I like swinging between very concrete example, principle that underlies it ... and then going back and forth."
- 67 and 69, Jesus: "Stefan, he likes examples. For me, I like abstract ... it's good to show the abstract principle and then show the example."
- 179 to 184, Jesus: "they are data engineers, the pipeline thing that you had is better ... way cleaner"; room: "are they all data engineers? Isn't it better to have something that is like easier to wrap around your head?"; Mario: the running example "doesn't fit too much with my [concept]"; Jesus 183: "for context engineering it's ... a really simple example." Result: the support agent of `RUNNING-EXAMPLE.md` (19 November).
- 239 to 241, Jesus (closing feedback): "probably choose a better example actually. And then I think you should be careful indeed with going too much into the example from the beginning. Rather than ... something a bit more abstract and then, okay, how can we apply it in the example?"
- 243, Jesus: build on one use case cumulatively: "you add something on skill. Then you keep it and then you add something on [subagents] ... then MCP ... then RAG."
- Disagreement: Stefan (example first, stay concrete) against Jesus (abstract first, example after; example too weak). Agreed in the room (66 to 69): principle, then the example; Jan and Jesus both said so, nobody objected.

### C. What an LLM cannot do on its own, and tools as the way to act on the environment

- 255, Jesus: "one thing that we are missing a lot ... is the concept of a tool ... the beginning of all of this is the LLMs. They have a few issues. One, they cannot actually interact with the world. They just spit out text ... And 2 ... they are frozen in time. They don't have your context. And this should be really clear." Asks: open the story with the model's limits, stated clearly.
- 260, Jesus: "Every [...] thing is a tool. Like the skill is a tool, the [subagent] is a tool, the [RAG] is a tool ... you need to give a good task for a tool, a good description, an efficient output for the tool."
- 262 to 264, Jesus: "how to think about defining like a good tool in terms of context ... Is this a good abstraction level? ... Should it be in the context? Should it be in the skills? ... these design principles are really important. And then to drill down on them once that you go to MCP, ... RAG".
- 273, Jesus: "think about a tool as an abstract concept ... everything is just something for the agent to interact with the environment."
- 257, 261, 263, 265, 270, 272, room (Mario, owner of MCP): "isn't that on the course before?"; "for me, it's not in the context engineering course"; "context engineering ... should be more about the theory on how you manage the context"; "In the MCP, I talked about tools".
- 274, room (Jan or Stefan): "skills are not really tools in a lot of harnesses ... I agree, like abstract level, a tool is exactly what Jesús says, a way to interact with the environment. But then we also have a very specific ... meaning of a tool in the context of MCP, and we should just make it clear what we're talking about ... the main point should be made in the introduction".
- 36, room: tokens and the context window are taught in the precursor course ("In GenAI, I will really strongly emphasize on the idea of context window and also explain tokens"); Ege: "I think it's okay to reintroduce it".
- Disagreement: Jesus (abstract tool as a design principle in this course) against Mario (tools belong to the precursor course and to MCP). Partly agreed (274): the abstract idea goes in the Introduction, and the slides say clearly when "tool" means the harness's tool.

### D. Design principles: the right context at the right time, remove fluff, test on your own setup

- 266, Jesus: "context engineering is a lot about putting the right context at the right time. And when you are the one building the tools".
- 275 to 277, Jesus: "Context [engineering] is putting the right context in the right time ... And remove fluff all the time, right? I am missing that a lot throughout the practical things."
- 279, Jesus: "that idea and the idea that whatever you do, you need to test on your own setup. You need to drill down those 2 ideas. So someone after a day, they are tired. Of you saying this idea ... those 2 main ideas are going to guide me in the process. And when they do the practical exercise, the same."
- 113 to 117, Jesus (during Skills, on prompt writing): "now ... the models are so smart lately that you should try to not write much ... unless it's something really outside of what the model can learn. Don't bother." Room: "Get out of the way of the [model]." A candidate example of "remove fluff".
- 152 and 155, Jesus: "in introduction we talk about abstract concepts, right? We need to benchmark, right? Everyone agrees on that. So then ... in these more technology parts is how do you actually benchmark a skill ... it needs to be linked to something that you've said already in the introduction."
- 209 to 226, Jesus (during Subagents): "go back to, you need to benchmark"; 215: "in every section indeed say something about benchmarking. Like it really depends on your problem"; 222: "for every of these tools, they are not silver bullets ... you need to think about your problem ... And try to benchmark."
- 230, Mario: "always try your new setup on your use case and see if it brings actual values".
- 271, Jesus: the choices "are all intertwined on performance, on cost, on latency."
- Agreed: nobody objected to the two ideas. The course brief (20 November) keeps "the right context at the right time" as the course rule and limits evaluation to once per chapter (see Conflicts).

### E. Deterministic steps and zero-token thinking belong in the Introduction

- 135, Ege (Skills): "try to Delegate as less as possible to the agents and try to do as more as possible in deterministic steps."
- 163, room (likely Jan, who also asked for terminology at 120): "participants learn about terminology ... a zero-token architecture in your discussion about trying to minimize the path of the LLM. I like it, but I think we're going already too deep into that in a skill chapter ... we already have like 3 slides about deterministic in a skill".
- 166, Jesus: "that has to be in the introduction, not in the skill. These are principles."
- 167, room: "that's even in agent introduction to try and do zero token access."
- 170, Jesus: "it's a context engineering point. It's not a production [point]".
- 172, room: "it should be around the bootcamp because I think it is an important principle".
- 173, Jesus: "it's okay to repeat things, but indeed, I think it should be in context engineering in the introduction".
- Agreed in the room: the principle sits in the Introduction; Skills keeps it short (done: Skills has scripts twice, briefly, story.md). Open: whether the term "zero-token architecture" goes on a slide (`[verify]` that the term is published).

### F. The four moves and where each technology fits

- 73 to 85, Jesus asks for the old "context engineering" drawing with "a bar ... that said ... careful between adding too much or too little", then "there was a mapping of where skills fit there, for example, or MCP". Ege shows the close (24): "the subagents is a bit weird." Jesus 83 to 85: "is it MCP loaded just in time? Is it RAG? ... it's not all loaded just in time ... it's a vibe ... this needs work."
- 87, Jesus: "it's not that it's binary. It's that each of these things can have more than one goal. And that's why ... it's good to show it while you talk about skills or RAGs later."
- 92 and 96, Jesus: "each of these technologies help on more than one of the things. So it's good to map them once that you talk about them"; "skills can be to load just in time. Also, they can be to isolate context. Also, MCP ... show these principles and then drill them when you talk about the specifics."
- 100 to 101, Ege: "maybe the graph"; Jesus: "It doesn't have to be that graph".
- Agreed: the close's one-move-per-chapter mapping is wrong; each chapter maps itself. The course brief made this the running diagram (each technology chapter lights its own moves; Skills lights two).

### G. One central picture that comes back

- 280, room (likely Jan): "you have this one central concept that you've pictured in a simple image. And then you come back to it between different [sections]".
- 281, Jesus: "That's what I did with that slide that is like put in the right [context]. And I think ... that slide has to be better engineered or better designed. And once that you have that ... every time ... in every section, that idea, boom ... going back".
- 75 to 77: the scale "too little / too much" of slide 8 is Jesus's picture; Ege 76: "to me, like, that doesn't make a lot of sense. Like, it's just like, yeah, like, of course."
- 46, room: "you also repeat like a diagram that I also show ... make the whole course or the whole week more uniform."
- Disagreement: Jesus wants his "right context" picture (the map with the scale) redesigned and repeated; Ege finds the scale obvious. The course brief chose the four moves as the running diagram (see Conflicts).

### H. Linking the Introduction to the chapters

- 160, Jesus: "you need to link the introduction to the practical parts as much as you can".
- 237, Jesus: "I'm missing a bit. Linking the introduction to the other parts ... they are not mesh. It's like water and oil."
- 281, Jesus: "we need to talk about context engineering first and then why skills are important."
- 186, Mario (Subagents): "you are working at the end of your context, which at the introduction we said is not ... a good thing". The Subagents chapter relies on the Introduction's "more to read, worse answers".
- Agreed in principle (157: "link it"). The course brief defers the links (see Conflicts).

### I. The order of the technologies and the problem-solution line

- 110 to 111, Jesus: "RAG first, MCP, skills ... what is the problem? The problem is that you don't have your knowledge. Okay, you create a tool to get your knowledge. Okay, then MCP gives you more tools ... but you have problems and then you go to skills ... you really need to put like problem and solution".
- 243, Jesus: "it also still makes more sense to go the other direction, to go RAG ...".
- 245, Jesus: "introduce better the problem ... do more problem solution, problem solution, problem solution."
- 248 to 254, Jan: "I find it usually more pedagogical if you explain the natural evolution of things, which problem they solved. Why didn't we stop at MCP? ... I'm not married to the current flow. For me, skill, it's actually the simplest abstraction of context ... if skill came before, the flow would be still as good ... it's a consequence of MCP [bloating] the context window." Jesus 251 and 253: "it's about thinking like we have a need ... you don't see the issues like progressing".
- Decided after the dry run: RAG, MCP, Skills, Subagents (commit 010a5df; course brief). The Introduction close still uses the old order.

### J. Evidence, numbers and references

- 29 to 33, Jesus: "Be careful, please, with these random references like these Anthropic [...] documentation glossary also before ... the one from Google ... is like a random reference"; Ege: "I only use references if there's really like a picture from a website ... or I guess numbers". Agreed; now the house rule (repo profile, 17 and 19 November).
- 64, room (likely Stefan): "here the 14% and 34% [slide 14: fourteen and forty-three out of a hundred], that really comes out of left [field], no clue what." Asks: set up the experiment before its numbers, or cut them.
- 247, Jesus: "these whole random references, remove them."

### K. Consistency, titles and labels

- 59, Jesus: "be careful with now it says why not everything and that comes from something that has been removed in the slides ... top right". The section label "Why not everything" is still on six pages.
- 61 to 63, Jesus: "weird subtitles"; the examples (search_flights) were added after his version.
- 195 to 197, Jesus (during Subagents): "we have to be consistent with ... how we call things in the main agent's context ... Ege['s] is more like instructions ... here now is like the [traveller's] messages, the conversation so far". The Introduction sets the names of the window's contents for the course.
- 283, Jesus: "these titles is reference. There are a few things that is not the same".
- 175 to 177, Jesus: "the final slide of each technology should be a more clear, like, what do I take out of it as a student ... remove the whole example". Said for the technologies; it may apply to the Introduction close too.

# Intro pre-flight sources

Method note: pages were opened with a fetch tool that returns an extract, not raw HTML. Quotes below are copied from those extracts or (Liu et al., prompting best practices) from the full text. Where the extract cut a sentence, the entry says "partial". "Confirmed" = page opened and quote seen. Re-check each quote in the browser before it goes on a slide.

## Sources

### 1. What context engineering is, and why it replaced "prompt engineering"

- Claim: Karpathy endorsed the term and defined it as filling the window with the right information for the next step. Confirmed.
  - Quote: "+1 for "context engineering" over "prompt engineering"." ... "the delicate art and science of filling the context window with just the right information for the next step."
  - URL: https://x.com/karpathy/status/1937902205765607626 (HTTP 402, NOT opened). Quote taken from Simon Willison's page, a secondary source: https://simonwillison.net/2025/Jun/27/context-engineering/ (27 Jun 2025). Status: tweet unconfirmed at source.
  - Publisher/year: Andrej Karpathy, X, 2025.
- Claim: Tobi Lutke (Shopify CEO) gave the earlier "art of providing context" framing.
  - Quote: "the art of providing all the context for the task to be plausibly solvable by the LLM."
  - URL: same Willison page (secondary; original tweet not opened). 2025.
- Claim: Anthropic defines context engineering as a superset of prompt engineering, about the whole token set at inference.
  - Quote (partial, extract cut the sentence): context engineering "refers to the set of strategies for curating and maintaining the optimal set of tokens"; prompt engineering "refers to methods for writing and organizing LLM instructions for optimal outcomes."
  - URL: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
  - Publisher/year: Anthropic Engineering, 29 Sep 2025.
- Claim: LangChain restates Karpathy and calls the window the "RAM" of an LLM-as-OS (extract only confirmed the OS comparison).
  - Quote: Karpathy credited with "...delicate art and science of filling the context window with just the right information for the next step." The post also compares LLMs to "a new kind of operating system."
  - URL: https://www.langchain.com/blog/context-engineering-for-agents (redirect from blog.langchain.com)
  - Publisher/year: LangChain ("The LangChain Team"), 2 Jul 2025.

### 2. "Smallest set of high-signal tokens" / right information at the right time

- Claim: Anthropic's guiding principle.
  - Quote: "the smallest possible set of high-signal tokens that maximize the likelihood of some desired outcome."
  - URL: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
  - Publisher/year: Anthropic, 2025.
- Claim: System prompts must sit at the "right altitude".
  - Quote: "The right altitude is the Goldilocks zone between two common failure modes." (the two: brittle hardcoded logic, vague high-level guidance)
  - Same URL, Anthropic, 2025.
- Claim: The window is a shared, finite resource.
  - Quote: "The context window is a public good."
  - URL: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices (Anthropic docs, 2025/26). Confirmed (full page read).
- Claim: Fallback advice: keep it simple.
  - Quote: "“do the simplest thing that works” will likely remain our best advice for teams building agents on top of Claude."
  - Same context-engineering URL, Anthropic, 2025.

### 3. Families of strategies, and who named them

- Claim: LangChain named four families: write, select, compress, isolate.
  - Quotes: "Writing context means saving it outside the context window to help an agent perform a task." / "Selecting context means pulling it into the context window to help an agent perform a task." / "Compressing context involves retaining only the tokens required to perform a task." / "Isolating context involves splitting it up to help an agent perform a task."
  - URL: https://www.langchain.com/blog/context-engineering-for-agents
  - Publisher/year: LangChain, 2 Jul 2025.
- Claim: Anthropic names different techniques for long-horizon work: just-in-time retrieval, compaction, structured note-taking, sub-agent architectures.
  - Quotes: agents "use these references to dynamically load data into context at runtime using tools." / "Compaction is the practice of taking a conversation nearing the context window limit, summarizing its contents." (partial) / note-taking: "the agent regularly writes notes persisted to memory outside of the context window." / "Specialized sub-agents can handle focused tasks with clean context windows."
  - URL: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents, Anthropic, 2025.
  - Mapping (our reading, not quoted): just-in-time = select; compaction = compress; note-taking = write; sub-agents = isolate. This maps to the four technology chapters.
- Claim: Drew Breunig named four failure modes (poisoning, distraction, confusion, clash); LangChain credits him.
  - Quotes: "When a hallucination makes it into the context" / "When the context overwhelms the training" / "When superfluous context influences the response" / "When parts of the context disagree"
  - URL: https://www.langchain.com/blog/context-engineering-for-agents (credit to Breunig; his own post NOT opened, so unconfirmed at source).
- Claim: Isolation (sub-agents) works, at a token cost.
  - Quotes: "Subagents facilitate compression by operating in parallel with their own context windows." / "outperformed single-agent Claude Opus 4 by 90.2% on our internal research eval." / "multi-agent systems use about 15× more tokens than chats." / "token usage by itself explains 80% of the variance."
  - URL: https://www.anthropic.com/engineering/multi-agent-research-system, Anthropic, 13 Jun 2025.

### 4. Why more context can hurt (primary sources only)

- Claim: Anthropic: recall falls as context grows; the model has an "attention budget". No numbers given, except n-squared pairwise relationships.
  - Quotes: "the model’s ability to accurately recall information from that context decreases" (partial); LLMs have an "“attention budget” that they draw on when parsing large volumes of context."; "n² pairwise relationships for n tokens."
  - URL: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents, 2025.
- Claim: Lost in the middle (Liu et al.). Full PDF text read.
  - Quote: "we observe a distinctive U-shaped performance curve (Figure 1); language model performance is highest when relevant information occurs at the very beginning (primacy bias) or end of its input context (recency bias), and performance significantly degrades when models must access and use information in the middle of their input context"
  - Numbers: "GPT-3.5-Turbo’s multi-document QA performance can drop by more than 20%—in the worst case, performance in 20- and 30-document settings is lower than performance without any input documents (i.e., closed-book performance; 56.1%)."
  - URL: https://arxiv.org/abs/2307.03172 (PDF https://arxiv.org/pdf/2307.03172). Authors: Liu, Lin, Hewitt, Paranjape, Bevilacqua, Petroni, Liang (Stanford, UC Berkeley, Samaya AI). TACL, 2023/2024. Caveat: 2023 models.
- Claim: Chroma "Context Rot": performance gets less reliable as input grows, across 18 LLMs.
  - Quote: "models do not use their context uniformly; instead, their performance grows increasingly unreliable as input length grows."
  - Numbers confirmed in extract: 18 LLMs; focused LongMemEval prompts average "~300 tokens" vs about 113k tokens for full prompts. No headline accuracy numbers were extracted: open the page before quoting any.
  - URL: https://www.trychroma.com/research/context-rot (Hong, Troynikov, Huber; Chroma technical report, 14 Jul 2025). Vendor research (vector database company), not a model provider or a peer-reviewed paper.
- Not found as primary: a provider-stated number for "context rot" threshold. Anthropic gives none.

### 5. Deterministic code vs model judgement; every capability is a tool with a description

- Claim: Tools are a contract between deterministic systems and non-deterministic agents.
  - Quote: "Tools are a new kind of software which reflects a contract between deterministic systems and non-deterministic agents."
  - URL: https://www.anthropic.com/engineering/writing-tools-for-agents, Anthropic, 11 Sep 2025.
- Claim: The description is the lever.
  - Quote: "We now come to one of the most effective methods for improving tools: prompt-engineering your tool descriptions and specs."
  - Same URL.
- Claim: Consolidate tools; return less.
  - Quotes: "Tools can consolidate functionality, handling potentially _multiple_ discrete operations (or API calls) under the hood." / "But so is optimizing the _quantity_ of context returned back to agents in tool responses."
  - Same URL.
- Claim: Code beats token generation for deterministic work.
  - Quotes: "sorting a list via token generation is far more expensive than simply running a sorting algorithm." / "many applications require the deterministic reliability that only code can provide." (both from extract)
  - URL: https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills, Anthropic, 16 Oct 2025.
- Claim: Workflows (code paths) vs agents (model-directed); start simple.
  - Quotes: "Workflows are systems where LLMs and tools are orchestrated through predefined code paths." / "we recommend finding the simplest solution possible, and only increasing complexity when needed."
  - URL: https://www.anthropic.com/engineering/building-effective-agents, Anthropic, 19 Dec 2024.
- Claim: Match freedom to fragility; prefer scripts for deterministic steps.
  - Quotes: "Prefer scripts for deterministic operations: Write `validate_form.py` rather than asking Claude to generate validation code." / "Match the level of specificity to the task’s fragility and variability."
  - URL: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices, Anthropic docs.
- Not found: the exact slogan "do as much as possible in deterministic code". The sources above support it by implication only.

### 6. Models now need less instruction

- Claim: Newer Claude models over-react to emphatic prompts; soften them.
  - Quote: "Claude Opus 4.5 and Claude Opus 4.6 are also more responsive to the system prompt than previous models. If your prompts were designed to reduce undertriggering on tools or skills, these models might now overtrigger. The fix is to soften any aggressive language."
  - Also: "Remove over-prompting. Tools that undertriggered in previous models are likely to trigger appropriately now."
  - URL: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices, Anthropic docs, current (full text read).
- Claim: Write only what the model does not already know.
  - Quote: "Default assumption: Claude is already very smart. Only add context Claude doesn’t already have. Challenge each piece of information"
  - URL: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices, Anthropic docs.
- Claim: Add instructions from observed gaps, not from guesses.
  - Quote: "Write minimal instructions: Create just enough content to address the gaps and pass evaluations."
  - Same URL.
- Not found: the phrase "get out of the model's way" from any provider.

### 7. Measure on your own tasks

- Claim: Build evals from your real failures; a small set is enough.
  - Quote: "20-50 simple tasks drawn from real failures is a great start."
  - URL: https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents, Anthropic, 9 Jan 2026.
- Claim: Success criteria and tests come before prompting.
  - Quote: "A clear definition of the success criteria for your use case" and "Some ways to empirically test against those criteria". Also: "Not every success criterion or failing eval is best solved by prompt engineering."
  - URL: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview, Anthropic docs.
- Claim: Measure, then iterate.
  - Quote: "The key to success, as with any LLM features, is measuring performance and iterating on implementations."
  - URL: https://www.anthropic.com/engineering/building-effective-agents, 2024.
- Claim: Tool evals use realistic tasks.
  - Quote: "Prompts should be inspired by real-world uses and be based on realistic data sources and services"
  - URL: https://www.anthropic.com/engineering/writing-tools-for-agents, 2025.
- Not found: a provider sentence that says "do not trust public benchmarks". The evals post did not state it (the fetch tool said so explicitly). Do not attribute that claim to Anthropic.

### Could change the story

1. Newer Claude models are more responsive to the system prompt, so old emphatic and anti-laziness instructions now cause overtriggering. The docs say to remove over-prompting. A story that says "add more instructions" is now partly wrong. Source: Anthropic prompting best practices.
2. "Context engineering" has two layers: the principle (smallest set of high-signal tokens) and two competing taxonomies (LangChain write/select/compress/isolate vs Anthropic just-in-time/compaction/notes/sub-agents). The course chapters map cleanly to the four families, but the mapping is ours, not a provider's. State it as a mapping.
3. Isolation is not free. Anthropic reports multi-agent beat single-agent by 90.2% but used about 15x more tokens, and token use alone explained 80% of variance. This weakens "sub-agents save context" as a clean story. Also, hard "context rot" numbers come from a vendor report (Chroma) and 2023 models (Liu et al.), not from a model provider.
