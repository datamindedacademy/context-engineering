# Context engineering: Skills

The story of the chapter: the decision log, then the story in short. The cards are in `outline.md`.

## Decision log

### Trigger (dry run, 18 November 2026)

The reviewer: the chapter leaned on the running example and did not say what problem a skill solves or where it fits; it needed pure theory slides; it needed some history (one provider created skills, now every provider uses them); the course order is now RAG, MCP, Skills; the last slide of a technology should be a plain takeaway with no example; terminology matters ("front matter"; the specification's fields against one provider's extra fields); three slides on deterministic steps were too many.

### Interview, 18 and 19 November 2026 (user decisions)

- Way: interview, not generated proposals.
- Five sections: Problem, The solution, How to design a good one, When to use it or not, Summary.
- Philosophy: the course rule "the right context at the right time" carries the chapter. Evaluation is mentioned once, not repeated.
- The room: data engineers who took a course on agents and harnesses (tools too), and this course's RAG and MCP chapters.
- No minute limit: every slide earns its place; cut later if needed.
- The running example appears only in the Problem section and on the right half of the front matter slide.
- The running diagram: the Introduction's four moves come back on the goal slide (4) and the Summary (18), with "write it outside" and "load it just in time" lit. Isolate stays with Subagents.
- Problem: typed into each request, then grown in the instructions. The provider's "one custom agent per use case" stays out of the Problem.
- No link to MCP on the slides: skills and MCP solve different problems. MCP was dropped from the big idea.
- Provider and tool names: allowed on slides 5 and 6 only.
- No remember slide per section; the Summary holds the takeaways. Design has no goal slide.
- Scripts appear twice, briefly: in the Solution (a script runs outside the window) and in When to use (deterministic where you can).
- Everyday comparison: a runbook on the shelf, spoken only, never drawn. The provider's "onboarding guide for a new hire" is not used.
- The front matter slide shows a generic SKILL.md beside the example's, with only the necessary fields.
- Design merged to three slides: description, body, test. The test's message: evaluating matters; the easiest way with skills is a fresh agent that tries it; more complex evaluation comes in later courses.
- "Read it before you install it" became one sentence in the notes of "A skill may not load".
- The wording problem of slide 2 is closed in the notes of the goal slide (4).
- No hand-off to Subagents.
- Links to the Introduction are developed later, across chapters (no callback on the description slide; the Introduction close still gives Skills one move).

### Running example (19 November 2026)

First the pipeline agent of the earlier Subagents version was chosen. The same day, `RUNNING-EXAMPLE.md` became the store's support agent for every chapter, and the user chose it for Skills too. Slides 1 to 4 and 8 kept their ideas with new words.

### Visual plan (19 November 2026)

Each card got its Visual line (see `outline.md`). The anchor is the four moves on 4 and 18. Evidence: 5 (the article, a screenshot), 6 (history, years only), 8 (the specification's fields), 12 and 13 (tips from the creators).

### Research picks (19 November 2026)

- New slide 5 "Why skills": the provider's article that motivates skills, as a screenshot (`/images/skills/05-why-skills.png`), before the history.
- History in years only, not too historical.
- Citation line only on a slide with a picture or a specific value or measure (now a deck rule).
- The creators' numbers (about 100 tokens per skill, a body under 500 lines) in the notes only.
- The hook (one coding agent's way to run a must-hold step every time): one sentence in the notes of "A skill may not load".
- Verified sources: `research/B.md`, `research/CD.md`.

### After the first write (20 November 2026)

- Slide 4: the procedure that comes back is generic ("the procedure it needs", "a ticket"); the five named procedures stay only as the grey callback of slide 3 before the first click.
- Slide 16: the till and the receipt are gone; scripts keep the runbook comparison ("run this check and note the result").
- Old trip-planner components no slide used were deleted (SkillFileRead, SkillReadBeforeInstall, SkillTotalWrong, SkillWindow, SkillWindowWithSkill).
- Slide 12 is titled "A description says what and when" (slides 4 and 11 already say "decides if it loads"); it keeps a citation line because it shows the guide's example word for word.

### Rework to Mario's shape (23 November 2026, user decisions)

- The earlier storyboard is superseded in shape; its content decisions hold (copy in `.rework/skills-rework-2/story-2026-11-20.md`).
- Shape: Mario's chapters (course brief, the narrative pattern): the problem, Part 1 How it works, Part 2 Designing a good one, Part 3 When to use it or not, "What to remember", then Extras.
- No goal slide, no separate why or history slide; the four moves diagram is designed later.
- Ticket values wait for the exercises: placeholders, no invented numbers.
- Way: generated (three proposals and a judge, `.rework/skills-rework-2/restructure/`). Working copy below, not yet approved. Until it is approved and written down, `outline.md` and the slides still hold the 19-20 November version.
- After the first read (user, 23 November 2026): say on a slide that skills come from Anthropic and are now a general standard that all model providers use (slide 3). Part names are the same in RAG and Skills.

### Written down (23 November 2026)

- Written down on 23 November 2026; flow approved by the presenter.
- Clean start: the old pages, notes and chapter components were removed (backup branch backup/pre-clean-2026-11-23); new slides follow the look of Mario's chapters.
- The part dividers have cards of their own in `outline.md` (`Type: Section divider`), so the sync check covers every slide of `skills/slides.md`. The numbers of the working copy changed: 1 to 4 stay; 5 to 8 became 6 to 9; 9 to 11 became 11 to 13; 12 to 16 became 15 to 19; 17 became 20; the Extras 18 to 21 became 22 to 25. The dividers are 5, 10, 14 and 21.
- The from-to pair below is `[added]`: the storyboard had none. The presenter must accept it.

### Feedback round 1 (24 November 2026, user decisions)

- Numbers, the whole deck: no order ids, customer ids or case numbers on the slides; the ticket text loses its order number ("My headphones arrived broken. I'd like my money back."); round what stays and say "about" (90 euro, not 89); prefer the relative form ("2 weeks after delivery", "past the limit") over a count; keep a number only when the slide's point needs it. Real file text keeps what the file holds, cut to the lines the room must read. Exact values stay in the notes and the cards.
- Titles: every flow title is a short claim on one line; the full sentence stays as the card's Headline.
- Slide 1 was abstract (three runs of one ticket). New example: two colleagues type the procedure from memory, in different words, for the same kind of ticket; side by side, each typed request, the resolution and the reply it led to (one refunds at once and the customer keeps the headphones; the other asks for a photo and the headphones back). The working name is now "Typed from memory".
- Slide 4: too much text. The columns are "What it provides" and "What to keep in mind", the wording of the RAG chapter; three short items each, at most one short sub line.
- Slide 6: also where a skill lives: in the repo (a project skill, shared with everyone who works there) or in your home folder (a personal skill, in all your projects), with generic labels. The folder shows two reference files made up for the slide, `partner-items.md` (the rare case of slide 13) and `warranty.md`.
- Slide 19: the message is "build a skill with one agent, test it with another". One agent helps you write the skill from how you handled real tickets; a second, fresh agent with only the skill gets a ticket; where it guesses, the skill is unclear; fix and run again. "On your own tickets" stays. The working name is now "Test with another agent".
- Slide 3 shows the small four moves diagram with load it just in time lit (course brief).

### Feedback round 2 (24 November 2026, user decisions)

- The room is data engineers, short on time: no bloat, few words per slide. The chapter comes on day 2, after MCP.
- Slide 2: a first-time viewer could not read the window. Redrawn: the instructions as one block that visibly holds the five procedures; the one this ticket needs marked; the other four marked as read on every turn anyway; only the blocks the point needs.
- Slide 3: the small four moves diagram and its label are bloat; removed from every slide of the chapter. Notes may name the move in a few words. (This replaces the line above.)
- Slide 4: every item a plain statement that continues its heading ("What to keep in mind: you are limited by how well the description matches the ticket"); the title in the same direct style; the headings stay (shared with RAG).
- New slide in Part 3, before "Four questions": an MCP server against a skill that tells the agent to call a CLI or an API. A skill with a CLI or an API reaches the same service; without a shell or with per-user sign-in, a server still wins. MCP, CLI and API may be named on that slide.
- No customer names on the slides.
- Context windows: only the blocks the slide's point needs, each with a label a first-time viewer understands. The chapter's windows drop the tool list and draw the instructions as a block that holds its rows.

## The story

**Question.** How does the agent handle every ticket the support team's way, without reading every procedure on every turn?

**Big idea.** A skill brings in the team's procedure only when a ticket needs it.

**Promise.** You can turn a procedure your team repeats into a skill that loads on the tickets that need it, and say when the instructions, a tool or a script is the better place.

**From-to.** `[added]` Today they type the team's procedure into the request, or put every procedure in the instructions. Afterwards they turn a repeated procedure into a skill that loads only on the tickets that need it, and keep in the instructions or in a script what must hold every time.

| Part | Question | GOAL | TRADE-OFF | Slides | Minutes |
| --- | --- | --- | --- | --- | --- |
| The problem | Why does the agent handle the same kind of ticket a different way each time? | Every ticket of one kind gets the team's steps and reply form, and nobody types them. | Typed into each request, the procedure changes; in the instructions, every turn reads all of them. | 1 to 4 | 8 |
| How skills work | What is a skill on disk, and what enters the window when? | The procedure waits on disk, and enters the window only when a task needs it. | Only the description is in the window up front, so that one line decides if the rest is read. | 5 to 9 | 7 |
| Designing a good skill | How do you write a skill that loads on the right tickets and holds only what the model needs? | It loads when it should, and its body is short. | Each line you add is read on every load; each line you leave out, the model must guess. | 10 to 13 | 6 |
| When to use a skill, or not | When is a skill the right place for know-how, and when are the instructions, a tool or a script? | Each piece of know-how sits where it is read when it is needed and still holds. | A skill is cheap because it loads only on a match, and for the same reason it may not load. | 14 to 20 | 13 |
| What to remember | What do you take away? | | | 21 | 2 |
| Extras | Good slides outside the flow. | | | 22 to 26 | |

## The cards

The cards are in `outline.md`, one copy each. Make later story changes on the cards, and log them here.
