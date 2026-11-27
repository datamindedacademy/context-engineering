# Course brief: Context Engineering

Set once for the whole course; every chapter's storyboard starts from it (course-rework-v2, step 0b). Written on 20 November 2026 from the decisions of the Skills rework session (18 to 20 November); rewritten on 23 November 2026 to follow the shape of Mario's MCP and Subagents chapters (`slides/parts/05-mcp.md`, `slides/parts/03-subagents.md`, commits 9da1d29 and 13b1bd6). Lines marked `[guess]` were not decided by the presenters yet.

## The course

- Two half days, on two days (other courses fill the rest of each day). First half day: Introduction, RAG, MCP. Second half day: a recap of the first, Skills, Subagents.
- Owners: Ege (Introduction, RAG, Skills), Mario (MCP, Subagents).
- Before the course: a course on agents and harnesses, which covers tools. After it: later courses go deeper, for example on evaluation (which course: `[speaker: name the later course]`).
- No fixed minutes per chapter: quality decides. Every slide earns its place; cut rather than pad. The chapter's first note still gives the minutes per part (see Speaker notes).

## The room

- Data engineers.
- They know what an agent is, what a harness does and what a tool is (precursor course). By day 2 they also know RAG and MCP from this course.
- What they do today differs per method: each chapter's `story.md` states its own from-to pair.
- The exercises make them practise, chapter by chapter, the methods the slides show, on the same running example.
- After the course: they choose and build the right method to put the right context in the agent's window at the right time, and they know when a method is the wrong choice.

## The presenters

- Ege and Mario.
- Slides: consistency across chapters; simple examples; real, credible evidence over decoration; no AI writing tics; no filler.
- Keep a simple concept simple: do not stretch it over many slides (Skills: "quite trivial, do not overcomplicate").
- History is context, not a lecture: years, not exact dates; at most a few lines, inside a slide of the Problem or Part 1, not a slide of its own.
- The presenters want to be asked about the story, with drafted options; they decide.

## The focus

- The course rule and main message, carried by every chapter: the right context at the right time; remove fluff and keep only what is necessary.
- The second message, in every technology chapter: test the method on your own tickets. It closes Part 3 (When to use it or not) as the easiest test of the chapter's method (Subagents: one agent against subagents on the same tickets; MCP: test the tools on real tickets). Depth comes in later courses.
- Move names, the same in every chapter and in the notes: load it just in time, write it outside, shrink what is there, isolate it. "Load it just in time" is a tool or search that brings in only what the step needs; "shrink what is there" cuts what is already in the window. Other names (write, select, compress, isolate) are not used, also not in the notes.
- The four moves come back in every chapter. The four moves diagram is the shared component built for the Introduction, `components/dg/DgFourMoves.vue` (user, 24 November 2026): the Introduction shows it once, on its four moves slide. Since feedback round 2 (user, 24 November 2026) the RAG and Skills chapters do not show the small diagram or a move label on a slide: they name the move in the notes of the slide that shows the method.
- Do in code what needs no model: a principle of the Introduction; technology chapters name it where it applies (Skills: scripts) and do not explain it again.

## The narrative pattern of a technology chapter

All four technology chapters follow it: RAG, MCP, Skills, Subagents. The reference is Mario's MCP and Subagents chapters (decided 23 November 2026).

0. **Chapter divider**: the chapter name and the day (`Day 1` or `Day 2`).
1. **The problem** (about 3 slides, no divider): the support agent gets a ticket and fails, shown in its window. The obvious fix and why it fails. The last slide shows the method's shape on the same ticket (the fix in one picture, with its name in a caption: "CONTEXT ISOLATION", "MCP connects any agent to any system, once"), and a slide "what you get / what you pay" states the trade-off. Where the method has a creator and a short history (RAG, MCP, Skills), it sits in one of these slides as a line or a screenshot, not a slide of its own.
2. **Part 1 of 3: How X works** (divider, then 3 to 4 slides): what the method is under the hood, as theory with generic labels. How you define one. One contrast with a close method (Skills or subagent?; resources and prompts). "Building one is the easy part" where it is true.
3. **Part 2 of 3: Designing a good X** (divider, then about 6 slides): one rule per slide, the headline is the rule in the imperative or as a claim ("It knows only what you send it", "Design tools around tasks, not endpoints"). Each rule is shown on the support agent. Rules come from the creators' own guidance where it exists.
4. **Part 3 of 3: When to use X, or not** (divider, then 3 to 7 slides): where the method fits and the alternatives (a CLI, a workflow, the instructions, the prompt). One slide of a few questions that decide ("Three questions decide if a tool needs a server"). Then back to the ticket: the repaired support agent, the problem slide's ticket solved. Then the test on your own tickets.
5. **What to remember about X** (one slide): four takeaways in four columns, each with one small drawing taken from the chapter, revealed one per click. No example.

- Part names are the same in every chapter: The problem, How X works, Designing a good X, When to use X, or not, What to remember; then Extras.
- Extras: a section after "What to remember" for good slides outside the flow (in the Introduction: context compaction, AGENTS.md). They do not disturb the flow and can be integrated later.
- Divider titles: "X · How X works" style, with the section index "X · Part N of 3".
- No remember slide per part; the last slide holds the takeaways.
- Running example: in every part. The Problem and the repair slide are about the ticket; Part 1 steps back to generic labels; Parts 2 and 3 show each rule and each choice on the support agent.
- Headlines are the slide titles: one claim each, short, no slide repeats another's title.
- Links between chapters: none on the slides. The notes may link back to the Introduction ("in the introduction the agent learned to keep only what the step needs") and end a chapter's last note with a Bridge to the next chapter or the exercise.
- Each technology solves its own problem. A chapter starts from the agent as the previous chapter left it (the chain in `RUNNING-EXAMPLE.md`), but does not justify itself by the one before.

## The Introduction

The Introduction does not follow the technology pattern. It is introductory: principle, then example.

- It teaches, with general labels, what the model reads at each step (the instructions, the tools, the whole window every turn), why more in the window makes answers worse, the course rule and the four moves by name, then two practices for every move (do in code what needs no model, measure the change). The support agent and its first ticket come last, as one example block (feedback round 2, 24 November 2026).
- It sets up the objects that the technology chapters reuse, and draws them the way they come back: the context window as a vertical frame that fills from the floor up; the slabs for instructions, tool list and ticket; the reply written at the end of a full window; quality dropping as the window fills; the orders tool; the case notes.
- Every technology chapter links back to it where its problem or its method meets one of these objects. The Introduction may say that later chapters drill each move down; it does not give each chapter one move on a slide.
- The support agent gets its own short slide before the first example (user, 24 November 2026).
- It ends with a "What to remember" slide in the same form as the technology chapters.
- `[open]` Separator slides inside the Introduction.

## The running example

- `slides/RUNNING-EXAMPLE.md`: the store's support agent, in every chapter (since 19 November 2026). The file holds only the description; how a chapter uses it lives in that chapter's outline.
- Terms come from that file, word for word, in every chapter (dry run: Mario's and Ege's slides named the window's content differently).
- Concrete values, from the exercise fixtures (`exercises/store/fixtures/` on the `exercises/setup` branch): ticket text, order numbers, dates, record counts and store rules (for example the 100 euro refund limit). Slides and exercises use the same tickets (`tickets.json`). A value that a chapter needs and the fixtures lack is added to the fixtures with Mario, not invented on a slide (decided 23 November 2026).
- Few numbers on a slide (user, 24 November 2026): numbers add cognitive load. No order ids, customer ids or case numbers on slides; name things by what they are ("last month's order", "an older order"). Round what stays and say "about" (90 euro, not 89; about 90 orders). Prefer the relative form ("5 days past the limit") over a raw count ("34 days"). Keep a number only when the point of the slide needs it; a published number stays exact where the slide cites its source. The exact values stay in the notes and the cards.

## Speaker notes

The form of Mario's chapters, in every chapter:

- The chapter divider's notes: the owner and the duration; the flow, the five parts with minutes each; the slides that can go fast; the takeaway in one line; the running example of the chapter (what the agent has, the ticket, the problem, the method, the repair, what is still wrong at the end).
- Each slide's notes: the minutes first ("~2 min."), `[click]` where the speaker clicks, the point of the slide, and a last line "Bridge:" to the next slide.

## Evidence and names

- Citation line only for a published source (a paper, an article, a vendor page) behind a number, a chart, a quote or a screenshot on that slide. One form in every chapter, the form of the MCP and Subagents chapters: `<p class="sm-src">Source: Author, <a href="URL">Title</a>, Month Year</p>` (the year alone when the month is unknown). No citation for the presenters' own data or the course exercise. Other sourced claims keep their source in the card and the notes (user, 24 November 2026).
- Vendor and product names: where the example's systems are real products (MCP: Shopify, Stripe) and on the history line; generic labels elsewhere.
- Sourced numbers that are not the point of a slide: in the notes only.
- Screenshots are cropped to the sentence the room must read, large enough to read at a glance.
- One everyday comparison per idea, spoken in the notes; a slide draws it only when the presenters ask.

## Visual style

- The context window and the text in it look the same in every chapter, Ege's and Mario's (user, 23 November 2026): the same vertical frame, the same slabs in the same order with the same labels (instructions, tool list, ticket, then what the chapter adds), the same word for the same thing. The visual plan of each chapter checks this against Mario's chapters, and differences found in Mario's chapters are listed for him.
- The Introduction's (`styles/introduction.css`, `introduction/patterns.md`), with the HTML helpers in `styles/subagents-mcp.css`; the shared glyphs and primitives (`IxGlyph`, `Dg*`).
- Ege's chapters keep the course-rework-v2 layout (pages, notes files, components). Mario's chapters are single files; they are not converted without Mario.

## Feedback log

- 2026-11-18, dry run: the chapters leaned on the running example and did not say what problem a technology solves or where it fits; chapters need some pure theory and a little history (created by one provider, now used by many); the last slide of a technology is a plain takeaway with no example; terminology matters (say "front matter", and tell the standard's fields from one tool's extras); "right context at the right time" and "test it on your own setup" should come back in every chapter; link the Introduction to the technology chapters; three slides on deterministic steps in one chapter were too many.
- 2026-11-19: the presenters liked the involved storyboard process but found it slow. Decision: this course brief, a pre-flight per chapter, and stricter question rules (skill updated 20 November).
- 2026-11-23: Mario reworked MCP and Subagents. Decision: the Introduction, RAG and Skills copy his shape (the pattern above); the Introduction stays introductory and the chapters link back to it; concrete values from the exercise fixtures; the Introduction is reworked first.
