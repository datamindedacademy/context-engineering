# Context engineering: Skills

Outline of the Skills chapter only. The other chapters have their own owners. One `## N.` block per slide; the page for block N is `pages/NN-slug.md` with `outline: N`, and its speaker notes are `notes/NN-slug.md`, the only copy of what the speaker says (the blocks have no Narrative since 2026-11-18). The chapter divider (title slide and the owner's notes) is `parts/02-skills.md`, which imports `skills/slides.md`.

## The story

Where does the planning procedure live, so that the trip planner follows it on every trip and pays for it only when it plans one? And which of its steps should the model not do itself?

The traveller types the planning procedure into every trip request, from memory, so the wording changes each time and so does the itinerary. Written once in the instructions, the procedure has one wording, but it grows, and every message pays for all of it on every turn. A skill keeps the procedure on disk and only a short description in the window; the agent loads the rest in levels, when a trip request needs it, and the window shrinks. That repairs the first problem. The skill folder also holds a script, `budget_check.py`, from the start. The second problem shows why, on the first trip's itinerary: its costs step was only words in the trip request, so the model wrote a total that is shorter than the total cost of the itinerary. The adding up moves into the script, the budget check, which the harness runs outside the window with a tool that runs code. The end of the chapter runs in one line: write the description so the skill loads, write only what the model doesn't know, test the skill with a fresh agent, and you can trust a skill you wrote and tested; a skill someone else wrote, you read first. A trusted skill takes the procedure out of the window (the close shrinks the window once more), but the search results still fill the freed space, which is where Subagents start.

GOAL (slide 3): the planning procedure is there when a trip needs it, without the traveller typing it. TRADE-OFF: only its description stays in the window, so the description must say when to load the rest (said on slide 3); and a step the procedure only describes is still done by the model, token by token (said on slide 9).

Questions to the room: none. Questions in the notes are for the speaker to answer.

## Running example

The trip planner (`slides/RUNNING-EXAMPLE.md`): its lexicon word for word, its trip request ("Plan a 4-day trip to Lisbon in May for two people, for at most 1,500 euro."), its numbers (4 days, two people, 1,500 euro, about 200 options per search, a shortlist of three) and no other number. The money is always "the 1,500 euro"; "budget" means only the context window; "budget check" is the cost script. "Instructions" is the one word for what some call the system prompt; slide 2 says that once.

At the start the agent has everything from the Introduction: `search_flights`, `search_hotels`, a file tool, the shortlist, the trip file `trip.md`, and the preferences in its instructions (the tools and files are said in the notes of slide 1, the preferences in the notes of slide 2). In this example the traveller also builds the trip planner (said at the end of slide 1), so "you" in the notes is that one person. In this chapter the agent gets one capability, the planning skill:

```
trip-planning/
  SKILL.md              name, description, the planning procedure
  itinerary-format.md   the format of the itinerary
  multi-city.md         only for trips with more than one city
  children.md           only for trips with children
  scripts/
    budget_check.py     adds up the costs; there from slide 4, explained on slides 9 to 11
```

The harness can run code: the agent runs the skill's scripts with a tool that runs code (`RUNNING-EXAMPLE.md`). "A tool that runs code" is the one name for it: notes of slide 4 (first mention), the cap on slide 7 and the notes there, and slide 11, which draws the call ("run scripts/budget_check.py" / "a tool that runs code"). No "shell" and no "Bash tool" outside the quote on slide 7. The agent reads SKILL.md and its files with the file tool it uses for `trip.md`. SKILL.md carries one step that is the builder's own, "Leave one afternoon free in every day plan." (slide 5, round 1 decision 33): a skill is your procedure, different for every builder.

The five sections that grow in the instructions (slide 2) and leave them (slides 3 and 8): "planning steps", "itinerary format", "adding up the costs", "multi-city trips", "trips with children". "Preferences" stays in the instructions for good: they hold for every trip.

The example is hypothetical. One "what if" pill, on slide 1 only (pattern 13). No "in practice" pill anywhere. Nothing about the trip planner is presented as measured.

Names allowed on slides: `trip-planning/`, `SKILL.md`, `itinerary-format.md`, `multi-city.md`, `children.md`, `scripts/budget_check.py`, `trip.md`, `search_flights`, `search_hotels`, and the file names inside the published figure on slide 7. Source names (the model provider, its documents, skill-creator, the Agent Skills specification) appear only in Linked content and, where the speaker needs them, in the notes.

The one published skill is the PDF skill in the model provider's figure (slide 7), with the citation line "Anthropic, Equipping agents for the real world with Agent Skills, 2025". The notes of that slide say it is a different skill. No other slide shows or names the PDF skill; the description slide (12) uses the trip planner's own descriptions.

Citations (round 1 decision 1): a slide with a sourced fact carries one `<p class="sm-src">` line, bottom left: slides 4, 5, 6, 7, 10, 11, 12, 13, 14, 15. Source names appear only there and in the notes. Slides 1 to 3, 8, 9 and 16 have no source and no line. Lines used: 4 `Agent Skills specification (agentskills.io), 2026`; 5, 6, 15 `Anthropic, Agent Skills overview, 2026`; 7, 11 `Anthropic, Equipping agents for the real world with Agent Skills, 2025`; 10, 12, 13 `Anthropic, Skill authoring best practices, 2026`; 14 `Anthropic, skill-creator · Skill authoring best practices, 2026`. The documentation pages and the specification are living pages: their year is the year they were read, as in the Introduction's "Claude documentation, glossary, 2026".

No grey note on any slide says "illustrative", "invented" or "sizes invented" (round 1 decision 31); the "what if" pill on slide 1 covers the whole chapter.

## Section shape

The chapter opens from the divider bridge, "Here is the traveller, before any of it is in the instructions." (the Introduction's last slide shows the procedure already in the instructions); slide 1 opens on the trip request. The chapter runs the three beats (problem, method, repair) twice, because `RUNNING-EXAMPLE.md` gives Skills two rows. Round 1: problem (1, 2), goal (3), method (4 to 7), repair (8). Round 2: problem (9), method (10), repair (11). Then writing a skill (12 to 14), trust (15) and the close (16), which hands the next failure to Subagents. Each slide of the end hands over to the next in its last sentence: the budget check ends on the description that decides if the skill loads (12); the description ends on keeping the body short (13); the body ends on testing in a window that holds only the skill (14); the test ends on a skill that someone else wrote (15); the trust slide ends on a skill you can let the agent load on every trip (16); the close ends on the third search, which the Subagents chapter opens with. No slide opens by repeating the last sentence of the slide before: the bridge stays at the end of a slide, and the next one opens with what is new.

Voice (round 1 decision 2): no "Remember the X?" or "from the Introduction" pointers: the notes state the earlier idea in full, and a returning picture is said plainly ("This is the same window, in grey"). No "not X, Y" contrasts, no signpost lines ("That is the point of the chapter"), no "Think of / Picture" lead-ins, no "Let's". Notes end on their last fact, the close (16) too: the first Subagents slide asks where the reading should happen, so the room hears that question once. No counted signposts ("two things to remember", "read three things").

| Part | Question | Slides |
| --- | --- | --- |
| The problem | Where does the planning procedure live today, and what does it cost? | 1 to 2 |
| How a skill loads | What is a skill, what enters the window when, and what does it save? | 3 to 8 |
| Scripts | Which step should the model not do itself, and where does it go? | 9 to 11 |
| Writing a skill | How do you write a skill that loads at the right moment and says only what is needed? | 12 to 14 |
| Trust and limits | What is the risk of a skill, and what does it not change? | 15 to 16 |

## Pictures that come back

Three pictures of the Introduction come back, drawn as pattern 13 and the Introduction's stack, grey on return with only the new part in colour.

- **The trip request card** (pattern 13): slide 1, grey, under the traveller.
- **The itinerary card** (pattern 13, its geometry everywhere: 280 × 300, rows 32 apart; round 1 decision 32): slide 1 (twice, scaled 0.8: as asked, with "within 1,500 euro", and in a different shape with no total), slide 9 (full size: the first trip's itinerary of slide 1, grey note "first trip", with a total shorter than the total cost of the itinerary), slide 11 (scaled 0.8: the total from the budget check). Cost bars, no amounts. A smaller card is the same card scaled as a whole (`transform="translate(x y) scale(0.8)"`), never re-spaced.
- **The trip window**: the Introduction's frame (194 × 310) and stack with trip labels. In this chapter, floor up: "instructions", "preferences", then the five sections or the "skill description", then "tool list", then the message ("trip request" or "Is it warm in Lisbon in May?"). Slide 2 grows it, slide 3 takes the five sections out with no shrink (the tool list stays where it was, the description takes the lowest slot), slide 8 shrinks it for the first time (the sections leave, the stack drops, the "read on every turn" bracket shrinks), slide 16 shrinks it a second time, with a trip request on top, for the summary and fills the freed space with search results. The frame keeps its size: the window is fixed; what shrinks is what the model reads on every turn. Slides 6 and 11 use the same stack in a smaller frame beside the folder. Heights are not to scale; the notes do not claim they are.

Inside the chapter: the window of slide 2 returns on slides 3, 8 and 16; the folder `trip-planning/` of slide 4 returns on slides 6 and 11; the itinerary card of slide 9 returns on slide 11. The drawer label (say what it does and when to use it) is said on slides 3 and 12. Slide 6 states the Introduction's finding in one sentence (the more options the model reads, the worse it chooses); slide 14 says to measure on your own tasks. Neither points back to where the course said it first.

## Everyday comparisons (one per idea, carried forward)

The Introduction's desk and filing cabinet, extended. Writing the same page out by hand for every trip, a little different each time (1). A skill is a drawer of the filing cabinet; its description is the label on the drawer (3). The label is level 1, the main folder in the drawer is level 2, an extra page you take out only when the folder points to it is level 3 (6). The calculator next to the desk: you don't add up a receipt in your head (9, 10, 11). A stranger's drawer in your cabinet is a skill you did not write (15). The second desk in another room is the fresh agent (14). The skills article's "onboarding guide for a new colleague" is not used: the model is never a colleague.

## Who explains which term first

planning procedure (1); instructions, said once as "some call it the system prompt" (2); skill, skill description (3); SKILL.md, metadata, resources, scripts, a tool that runs code (4); progressive disclosure, level 1, level 2, level 3 (6); budget check (11). Every other term (tool, tool result, context window, budget, shortlist, trip file, the file tool) comes from the Introduction. "Provider" is not used for the model's maker: the notes say "the model provider".

## Visual style

The Introduction's style, unchanged: the `.dg` drawing classes and `ix-` helpers in `styles/introduction.css`, the patterns in `introduction/patterns.md` (pattern 13 for the pill, the trip request card and the itinerary card), and the shared components `IxGlyph` and `IxMap`. Short titles; the claim is in the notes or in one serif line. Things appear when they are said; a point already said turns grey. No `Ce*` components and no `ce` classes. One real figure from the published skills article (slide 7), in the evidence frame (`ix-ev`) with a generic caption; everything else is drawn.

## Colours

Navy: the system (instructions, preferences, tool list, scripts, the model). Violet: look here now, what is new at this click. Grey: context, done. Coral: danger, used on one slide only (slide 15: the external address, and the trip file that a line can send to it). The wrong total on slide 9 is violet, not coral.

## Cut slides

Each line: outline id or title, why it was cut. Take a slide back from the version before compaction if needed.

- Promise slide "After this chapter you can turn a procedure into a skill" and the "You can now..." close: removed (author decision, 17 November). The close is now a summary on the window.
- S-04 · A skill is a directory with a SKILL.md file: merged into the folder slide; the anatomy figure showed an older description and file names.
- S-05 · Four terms describe every skill: the four terms are said with the clicks of the folder slide.
- S-06 · The PDF skill has instructions, reference files and scripts: merged into the folder slide.
- S-08 · How many tokens do 20 installed skills cost when none is in use?: no questions to the room; the answer was the last click of the progressive disclosure slide. Gone with the running example change: the trip planner has one skill.
- S-11 · Progressive disclosure gives the agent a table of contents first: the term is now defined on the progressive disclosure slide; the manual quote is in its notes.
- S-12 · A file that the agent does not read costs nothing: level 3 of the progressive disclosure slide; the "effectively unbounded" quote is in its notes.
- S-13 · An instruction file is always loaded; a skill loads when the task matches (table): replaced by the payoff slide ("Five sections, one description"); the comparison is in its notes.
- S-14 · A skill gives the agent a procedure and no new connection: a near-miss for the MCP chapter; in the Linked content of "Five sections, one description".
- S-15 · A skill and an MCP server spend the budget in different ways: belongs to the MCP chapter.
- S-16 · Some work is cheaper and more reliable as code: in the notes of "Judgement or script" and "The budget check".
- S-18 · Code can reduce data before the model sees it: an MCP code-execution result, not a skill. The 150,000-to-2,000 figure has now left the Skills notes too; it is offered to the MCP owner.
- S-19 (old) · Give the agent as much freedom as the task can tolerate: merged into "Judgement or script"; open field and narrow bridge are in its Linked content.
- S-21 · Which of these descriptions loads at the right moment?: no questions to the room; its "too broad" case is in the notes of the description slide.
- S-23 · Keep SKILL.md under 500 lines and references one level deep: in the notes of the concise slide.
- S-24 · A check inside the skill lets the agent correct its own work: in the notes of "Judgement or script".
- S-25 · Build the evaluation before the skill: in the notes of the fresh-agent slide (Agent X and Agent Y).
- S-27 · Four mistakes cause most skill problems: in the Linked content of "Write only what the model doesn't know", as four mistakes to avoid.
- S-28 · A skill lives in your home folder, in the project, or in a plugin: the paths are in the Linked content of the close.
- S-29 · The agent invokes a skill, or you invoke it with a command: in the Linked content of the payoff slide.
- S-30 · All skill descriptions together get 1% of the context window: Claude Code detail.
- S-31 · Public skills show the patterns of this chapter: the pointers are in the notes of the fresh-agent slide.
- S-31b · The public repository holds the PDF skill and skill-creator: a screenshot that repeats the folder slide; skill-creator now has its own slide (Agent X and Agent Y).
- S-33 · Agent Skills is an open format that other agents read: in the notes of the trust slide.
- S-34 · The same skill behaves differently on each surface: in the notes of the trust slide.

Cut or moved in the trip planner rework (17 November 2026):

- Two places for a procedure (old 2, `pages/02-two-places-for-a-procedure.md`): split. Its left half becomes "The steps, in every trip request" (that page file is its base), its right half merges into "The instructions grow", its "third place" click opens the goal slide. Each half is one failure.
- Fewer descriptions, better choices (old 6, `pages/06-fewer-descriptions-better-choices.md`): cut, page file goes. It re-taught the Introduction's "More tools, worse choices" with the same study and numbers; one sentence remains in the notes of "Progressive disclosure".
- Progressive disclosure, the published three-level table (old 7, `pages/07-progressive-disclosure.md`): merged into "Progressive disclosure" (built on old 8's drawing); the page with the table figure `/images/skills/skill-levels.png` goes to the backups. Two slides taught the same three levels, and the table does not carry the planning skill.
- A script runs outside the window (old 11): merged into "The budget check", which uses its page file. The mechanism and the repair are one slide.
- Skills in a product agent (old 16, `pages/16-skills-in-a-product-agent.md`): to the backups. A second, parallel example beside the trip planner; it is the team's real work, kept for the speaker who wants it back.
- All PDF material except the published figure: the `pdf/` folder tree and its file list, the PDF frontmatter and the 314-line count, the "fill in this PDF form" walk-through, `extract_form_field_info.py`, `check_bounding_boxes.py`, the pdfplumber texts.

Changed in round 1 (17 November 2026, user feedback and decisions 14 to 23):

- The forgotten step on "The steps, in every trip request" and its serif line "Typed every time, forgotten once.": replaced by the changing wording and a different itinerary.
- "Empty for now" on the scripts folder: the folder holds `budget_check.py` from the start.
- The published description examples on "The description decides if it loads" (the guide's "Helps with documents", the specification's PDF description) and its serif line "Say what it does and when to use it.": replaced by the trip planner's own vague, too broad and better descriptions; the sources stay in Linked content.
- The dashed outlines of the old sections on "Five sections, one description": replaced by the shrinking stack.
- The generic caption under the published figure: replaced by the citation line.

Changed in round 2 (17 November 2026, reviews S-feynman and S-visual, decisions 30 to 33):

- The "sizes invented" notes (slides 2, 13, 14) and the matching sentences in the notes: removed.
- "Prefer hotels with free cancellation." on "The first lines of SKILL.md": replaced by "Leave one afternoon free in every day plan."
- The three script rows and the triads "interpret, choose, judge" and "add, compare, check" on "Judgement or script": replaced by one `budget_check.py` row and a third click for the validator loop; "no flight before 08:00" left the notes (it is a preference).
- The folder tree and the line "the code, the costs, the adding up" on "The budget check": removed; the slide now draws the call to the tool that runs code.
- The note "name, description, the planning procedure" on "A skill is a folder": removed (the tag says it). The article's quote there: replaced by the specification's definition.
- The title "What skills change, and what they don't" (a contrast pair): now "The window with a skill".

Changed in round 3 (18 November 2026, narrative review, user decisions):

- The shrink on the goal slide: removed; the stack drops on "Five sections, one description" and on the close only.
- "Say the costs step had no script" on "The total is wrong": replaced by the first trip's itinerary of slide 1.
- The question "Where should that reading happen?" at the end of the close: removed; the first Subagents slide asks it.
- Echo seams: no slide opens by repeating the last sentence of the slide before.

## Backups

- B-1 · Progressive disclosure, the three-level table: old 7, unchanged (the model provider's table figure with one ring per level).
- B-2 · Skills in a product agent: old 16, unchanged, with its `[verify]` on the generalised names.

## 1. The steps, in every trip request

- **Section**: The problem
- **Title**: The steps, in every trip request
- **Beat**: what can go wrong
- **Visual**: `clicks: 4`. Pattern 13. Left column for what the traveller types, right half for the two itinerary cards side by side (pattern-13 card scaled 0.8 as a whole: 224 × 240, rows 12px). State 01: the "what if" pill at the top right (x 784 to 868, y 0 to 24); left, the head glyph "traveller" and the trip request card, grey (callback, `ix-done`), word for word over two lines (x 52 to 400, y 34 to 96, serif 17px). Click 1: violet lines typed under the card, on a pale extension of it: "Steps: flights first, then a hotel near the plan," / "one plan per day, add up the costs." / "Format: a table per day, the total at the bottom." Click 2: the typed lines turn grey; the first itinerary card at x 412, y 60, grey note "first trip" above it: rows "flights", "hotel", "day 1" to "day 4" with navy cost bars, "total cost" "within 1,500 euro" in bold, cap violet at this click. Click 3: the card turns grey; under the typed lines a grey one-line request tag "Plan a 4-day trip to Lisbon in May …" and under it the procedure typed in other words, violet: "Steps: flights, then a hotel close to the sights," / "a day-by-day plan, costs at the end." / "Format: one list for the whole trip." Click 4: those lines turn grey; the second card at x 644, y 60, grey note "next trip" above it: rows "hotel", "flights", "days 1 to 4" (one long bar), rows for days 2 to 4 empty, the "total cost" row a dashed violet line with the violet label "no total"; under the card the violet label "a different itinerary". No serif line.
- **Linked content**: Hypothetical example (`slides/RUNNING-EXAMPLE.md`). Pattern 13 in `introduction/patterns.md` (pill, trip request card, itinerary card).
- **TODO**: None. Decision 14 (round 1): the problem is the repeated procedure whose wording changes each time, so the itinerary changes each time; the forgotten step is gone. Round 2: the agent's starting tools are said in the first paragraph; the drawer comparison moved to slide 3, where the drawer first appears. Round 3: the notes open on the trip request, after the divider bridge "Here is the traveller, before any of it is in the instructions."; the traveller as builder moved here from slide 2, as the last line.

## 2. The instructions grow

- **Section**: The problem
- **Title**: The instructions grow
- **Beat**: what can go wrong
- **Visual**: `clicks: 3`. The trip window: the Introduction's frame (x 46, y 30, 194 × 310), cap "CONTEXT WINDOW". State 01, floor up: navy "instructions", a small navy "preferences" on it, navy "tool list". Click 1: five navy slabs push in between "preferences" and "tool list", which rises with them (motion: the instructions grow): "planning steps", "itinerary format", "adding up the costs", "multi-city trips", "trips with children"; the five slabs are violet at this click and navy after; a violet bracket from "instructions" to "trips with children", "there from the start" / "read on every turn" (as on the close). Click 2: the bracket turns grey; a violet "trip request" slab on top; "multi-city trips" and "trips with children" get a grey dashed ring, with a grey leader from the ring's top right corner, over the top of the bracket, to the grey label "not this trip" (x 280, y 103). Click 3: the "trip request" slab leaves and a small violet slab "Is it warm in Lisbon in May?" takes its place; the grey ring goes and a violet dashed ring holds all five sections; violet serif on the right "Every message pays for all five."
- **Linked content**: Hypothetical example. From the Introduction: the part that is there from the start ("Every turn, the model rereads everything") and more to read, worse answers ("Same tasks, worse results with more to read").
- **TODO**: None. Round 3: opens on what the instructions are; the traveller-as-builder sentence moved to the end of slide 1.

## 3. The procedure moves out of the window

- **Section**: How a skill loads
- **Title**: The procedure moves out of the window
- **Beat**: goal
- **Visual**: `clicks: 4`. Pattern 9 ("Kept outside, pulled in when needed"). State 01: the window of "The instructions grow" at its click 1, all grey (callback): "instructions", "preferences", the five sections, "tool list". Click 1: the five sections slide out to the right and fade; a shelf on the right (top half), cap "ON DISK · trip-planning/", five navy doc glyphs, "waiting until a trip needs them"; "tool list" stays where it was (no shrink on this slide: the stack drops first on "Five sections, one description"). Click 2: the shelf turns grey; a violet "skill description" slab in the lowest free slot, on "preferences", with a leader to "one line" / "always in the window". Click 3: under the shelf, the small violet cap "GOAL" and the serif line "There when a trip needs it"; under it the violet-outlined tag "Load it just in time" (the name of the move on the Introduction's map, drawn as on the current page; not the dashed "what if" pill). Click 4: the GOAL cap turns grey; under the tag, the grey cap "TRADE-OFF" and the violet bold line "The description must say when to load." The "tool list" slab drops with the stack: at click 1 it sits on the preferences, at click 2 it moves up one slot so the skill description fits below it.
- **Linked content**: From the Introduction: the move "Load it just in time" ("Four moves") and the drawer label ("Say what it does and when to use it").
- **TODO**: None. Round 3: no shrink here (user decision); the rule (what it does and when to use it) is said once, at click 4.

## 4. A skill is a folder

- **Section**: How a skill loads
- **Title**: A skill is a folder
- **Beat**: under the hood
- **Visual**: `clicks: 3`. A folder tree, top left: "trip-planning/"; rows 46 apart so the tree ends clear of the citation line. Click 1: "SKILL.md" and a violet-barred tag "metadata and procedure" ("instructions" stays the word for the text at the start of every context). Click 2: the first tag turns grey; "itinerary-format.md" ("the format of the itinerary"), "multi-city.md" ("only for trips with more than one city") and "children.md" ("only for trips with children"), bracketed to the tag "resources". Click 3: the second tag turns grey; "scripts/" with, one level down, "budget_check.py" and the grey note "adds up the costs" (decision 15: the script is there from the start), and the tag "scripts". Citation line, bottom left: "Agent Skills specification (agentskills.io), 2026".
- **Linked content**: [Agent Skills specification](https://agentskills.io/specification) (a directory with SKILL.md; optional scripts/, references/ and assets/). [Equipping agents for the real world with Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills) (the article's own definition of a skill; no longer quoted, so the slide cites one source). `RUNNING-EXAMPLE.md`: the harness can run code, and the agent runs the skill's scripts with a tool that runs code.
- **TODO**: None. Round 2: the quote from the article became the specification's definition, which matches the citation line; the tool that runs code is first named here. Round 3: opens on the drawer of the goal slide.

## 5. The first lines of SKILL.md

- **Section**: How a skill loads
- **Title**: The first lines of SKILL.md
- **Beat**: under the hood
- **Visual**: `clicks: 2`. A page with a folded corner (bottom edge at y 336, clear of the citation line), cap "TRIP-PLANNING/SKILL.MD". State 01: the frontmatter on a violet-tinted band: `name: trip-planning` and `description: Plans a trip from a trip request: flights, hotel, a plan for each day and the total cost. Use when the traveller asks to plan or change a trip.` (split over lines), with a violet bracket "all the agent sees" / "until a trip request matches". Click 1: the band and bracket turn grey; the body lines "Search flights, keep a shortlist.", "Search hotels, keep a shortlist.", (a gap for click 2), "Write decisions to trip.md.", "Add up the costs: run scripts/budget_check.py." (violet bold at this click, navy bold after: the line that the scripts slides come back to), "Write the itinerary as in itinerary-format.md."; a violet bracket "the procedure" / "on disk until the skill loads". Click 1 draws the three lines under the gap 20 higher, so no empty line shows; at click 2 they slide down (motion: a line is inserted). Labels: "the procedure" / "on disk until the skill loads" at y 314 / 336. Click 2: the bracket turns grey; in the gap, the violet bold line "Leave one afternoon free in every day plan." with a short violet bar on its left, a violet leader at y 254 to the violet label "your own step" / "every builder writes their own" (y 256 / 278). Citation line: "Anthropic, Agent Skills overview, 2026". No line count.
- **Linked content**: [Agent Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview): name at most 64 characters, description at most 1,024. [Agent Skills specification](https://agentskills.io/specification) (the frontmatter fields).
- **TODO**: None. Decisions 16 and 33: the builder's own step is "Leave one afternoon free in every day plan." The notes say it is a step of how to plan, while a fact about the traveller (vegetarian) stays in the preferences. Round 3: the rule sentence left (the goal slide and the description slide say it); "stays on disk until the agent opens the skill" moved to the end of click 2, which hands over to "Progressive disclosure".

## 6. Progressive disclosure

- **Section**: How a skill loads
- **Title**: Progressive disclosure
- **Beat**: under the hood
- **Visual**: `clicks: 3`. Left, cap "ON DISK · TRIP-PLANNING/": navy doc glyphs "SKILL.md", "itinerary-format.md", "multi-city.md", "children.md", and the grey terminal glyph "scripts/budget_check.py". Centre, the window (cap "CONTEXT WINDOW"), floor up: navy "instructions", navy "preferences", violet "skill description", navy "tool list", grey "trip request"; right of the description, the violet cap "LEVEL 1" and the grey note "always, about 100 tokens per skill". Click 1: "LEVEL 1" turns grey; SKILL.md lights violet, a violet arrow into a violet "SKILL.md" slab on top of the stack, violet "LEVEL 2" and "the trip request matches" / "under 5,000 tokens". Click 2: the SKILL.md arrow, slab and cap turn grey; itinerary-format.md lights violet, a violet arrow into a violet "itinerary-format.md" slab, violet "LEVEL 3" and "loaded only when" / "SKILL.md points to it" (decision 17). Click 3: the LEVEL 3 elements turn grey; multi-city.md and children.md turn grey, with the violet label "never loaded" / "one city, no children". Citation line: "Anthropic, Agent Skills overview, 2026".
- **Linked content**: [Agent Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) ("~100 tokens per Skill", "Under 5k tokens", "None until accessed"). [Equipping agents for the real world with Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills) (the manual quote, "Like a well-organized manual that starts with a table of contents, then specific chapters, and finally a detailed appendix"; "the amount of context that can be bundled into a skill is effectively unbounded"; the three-level table figure, now in the backups; not in the notes, one comparison per idea: the drawer). From the Introduction: "More tools, worse choices" (one sentence).
- **TODO**: None. Round 3: the level 1 facts are joined into sentences; the notes end on the step the drawing leaves out (how a file gets into the window), which the figure shows.

## 7. Loading a skill is an ordinary file read

- **Section**: How a skill loads
- **Title**: Loading a skill is an ordinary file read
- **Beat**: under the hood
- **Visual**: `clicks: 3`. As the current page. Evidence: the figure "Skills and the context window" from the published skills article (`/images/skills/skill-context-window.png`), cropped to the conversation, in the evidence frame, without a caption; the citation line bottom left: "Anthropic, Equipping agents for the real world with Agent Skills, 2025" (decision 1, replaces the generic caption). No pill. Right column, one item per click: click 1, a violet ring round the SKILL.md tool call and result, violet cap "A TOOL THAT RUNS CODE" / "reads SKILL.md" (the one name for the tool, as on slides 4 and 11); click 2, the ring moves to the forms.md call and result, the first item turns grey, violet cap "THEN" / "follows the link to forms.md"; click 3, the ring goes, the second item turns grey, violet serif "A skill enters the window as a tool result."
- **Linked content**: [Equipping agents for the real world with Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills) (figure "Skills and the Context Window"; the figure uses the older name forms.md).
- **TODO**: None. The only slide that shows the PDF skill. The citation line gives the year only (2025), as the deck rule asks. Round 3: ends on a message that is no trip request, which the next slide shows.

## 8. Five sections, one description

- **Section**: How a skill loads
- **Title**: Five sections, one description
- **Beat**: solved
- **Visual**: `clicks: 2`. Callback: the window of "The instructions grow" at its click 3, all grey: "instructions", "preferences", the five sections, "tool list", "Is it warm in Lisbon in May?" on top; a grey bracket from the floor to the top of the stack, "read on every turn". Click 1 (decision 18, motion shows the change): the five sections slide right and fade; a violet "skill description" slab takes the place of the lowest one; "tool list" and the question slide down onto it; the bracket shrinks with them to the new top of the stack and turns violet, grey note "five sections became one line"; "preferences" stays grey and keeps its size (one focus: the description); grey note "free for the task" in the empty top of the window. Click 2: the bracket and the description turn grey; right of a thin grey divider, the two homes in two rows: navy cap "INSTRUCTIONS", "every message" / "nobody decides"; violet cap "SKILL", "when a trip request matches" / "the agent decides". The loading of SKILL.md and itinerary-format.md is said in the notes only.
- **Linked content**: [Agent Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) (instructions against a skill; the agent decides when to load). You can also start a skill yourself with a command (`/skill-name` in one coding tool); not on the slide. A skill gives the agent a procedure, not a connection (a step "check the weather" gives no way to reach a weather service): cut from the notes as a third idea; the MCP chapter owns it.
- **TODO**: None. Round 3: ends on the first trip's itinerary, which the next slide shows.

## 9. The total is wrong

- **Section**: Scripts
- **Title**: The total is wrong
- **Beat**: what can go wrong
- **Visual**: `clicks: 2`. Callback: the grey note "first trip" (x 40, y 30) above the itinerary card (pattern 13 geometry), grey: rows "flights", "hotel", "day 1" to "day 4", each with a short grey cost bar, and under the rule the "total cost" row "within 1,500 euro". No amounts. Click 1: copies of the six bars slide out of the card and line up end to end on the right, a small gap between each, into one long violet bar of six pieces, label "the total cost of the itinerary" (decision 19). Click 2: the long bar turns grey; under it a violet bar, visibly shorter, label "the total the model wrote" / "token by token, without adding up"; the card's "within 1,500 euro" turns violet, with a violet dashed leader from it to the short bar. No coral.
- **Linked content**: Hypothetical example; cost bars, no amounts. From the Introduction: "Give back only what the step needs" (exact work belongs in code). The receipt in your head is the first half of the calculator comparison of "Judgement or script".
- **TODO**: `[verify]` the softened claim with the speaker: the notes say only that the model writes the total token by token and that nothing checks the sum; no claim about how often a total is wrong. The scripts folder holds budget_check.py from the start (decision 15), so the notes show the first trip's itinerary of slide 1, whose costs step was words in the trip request (round 3: no what-if). "Exact work belongs in code" left the end of the notes; "Judgement or script" says it with the calculator.

## 10. Judgement or script

- **Section**: Scripts
- **Title**: Judgement or script
- **Beat**: under the hood
- **Visual**: `clicks: 3`. Pattern 10 ("Code or judgement"). State 01: the dashed divider. Click 1: left, "PROCEDURE IN SKILL.MD" / "depends on context": an input, the agent glyph, three paths, one violet; grey note "planning: which area fits 'walks a lot'," / "which hotel of the shortlist", clear of the citation line. Click 2: the left side turns grey; right, "CODE IN SCRIPTS/" (violet at this click) / "the same every time"; one grey label "add up the costs, compare with the 1,500 euro" over one navy row: input dot, slab "budget_check.py", result square with the grey note "total". Click 3: a violet return arrow from the result square, over the top of both halves, down into the agent glyph; violet label "over the 1,500 euro:" / "pick another hotel, run again" under it on the right. Citation line: "Anthropic, Skill authoring best practices, 2026".
- **Linked content**: [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) ("Run validator, fix errors, repeat"). Kept out of the notes (one comparison per idea, the calculator): the guide's degrees of freedom, an open field with no hazards (describe the goal) against a narrow bridge with cliffs on both sides (exact steps, or a script to run as it is); test the script on its own, code can still have bugs; if every step of a task is fixed, the script alone may be enough, without an agent.
- **TODO**: None. Round 2: "no flight before 08:00" is a preference, so it left the script side and the notes. Round 3: opens from the total of the slide before; ends on budget_check.py, which the next slide names the budget check.

## 11. The budget check

- **Section**: Scripts
- **Title**: The budget check
- **Beat**: solved
- **Visual**: `clicks: 4`. Centre, the window of "Progressive disclosure" at its click 3 (x 286, 180 wide), grey, labels 14px: "instructions", "preferences", "skill description", "tool list", "trip request", "SKILL.md", "itinerary-format.md". Top left: the doc glyph "trip.md" with a navy arrow into a navy slab "budget_check.py" (no folder tree). Click 1: the tool call, a navy arrow from the window's stack into the bottom of the script slab, with the violet label "run scripts/budget_check.py" and the grey note "a tool that runs code" under it (decision 23, on the slide). Click 2: the call turns grey; a dashed grey frame round trip.md and the script, cap "STAYS OUTSIDE" (violet at this click) with the grey note "0 tokens". Click 3: the cap turns grey; a violet arrow from the script, straight to a thin violet slab on top of the stack, label "total, and the gap" / "to the 1,500 euro" / "a few tokens". Click 4: the slab turns grey; on the right, the itinerary card of "The total is wrong" (pattern 13 scaled 0.8), grey, its "total cost" row violet with "added up in code", and under the card "from the budget check". Citation line: "Anthropic, Equipping agents for the real world with Agent Skills, 2025".
- **Linked content**: [Equipping agents for the real world with Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills) (a script runs without its code or its input in the context; the sorting quote). From the Introduction: "Give back only what the step needs" (exact work belongs in code).
- **TODO**: `[verify]` the paraphrase of the article: its sentence is about a PDF ("without loading either the script or the PDF into context"); the notes give the point without the PDF. The tool that runs the script is settled (decision 23, `RUNNING-EXAMPLE.md`) and now drawn as the call at click 1.

## 12. The description decides if it loads

- **Section**: Writing a skill
- **Title**: The description decides if it loads
- **Beat**: solved
- **Visual**: `clicks: 2`. Three description cards in the style of the Introduction's "Say what it does and when to use it", all the trip planner's (decision 20). State 01: "VAGUE", "Helps with trips.", with empty grey bars after WHAT and WHEN. Click 1: the vague card turns grey; "TOO BROAD" (violet cap at this click), "Use for any question about travel.", grey "also loads for" / "Is it warm in Lisbon in May?". Click 2: the broad card turns grey; "BETTER" with WHAT "Plans a trip from a trip request: flights, hotel, a plan for each day and the total cost." and WHEN "Use when the traveller asks to plan or change a trip." (the trip-planning description of "The first lines of SKILL.md"). No serif line (it restated the Introduction's title). Citation line: "Anthropic, Skill authoring best practices, 2026".
- **Linked content**: [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) (the rule: what the skill does and when to use it; its own weak example "description: Helps with documents"; it also asks for the third person, left out of the notes). [Agent Skills specification](https://agentskills.io/specification) (its example description for PDF files, no longer on the slide).
- **TODO**: None. The published examples (the guide's "Helps with documents", the specification's PDF description) left the slide for the trip planner's own; the PDF skill is now only on "Loading a skill is an ordinary file read". Round 3: the notes open the turn to writing a skill; the BETTER card is said as the description in the trip planner's SKILL.md (a callback, not a new example).

## 13. Write only what the model doesn't know

- **Section**: Writing a skill
- **Title**: Write only what the model doesn't know
- **Beat**: solved
- **Visual**: `clicks: 2`. State 01: the quote in violet serif, centred at y 300, 24px: "The context window is a public good." (grey from click 1). Click 1: left, "VERBOSE", "An itinerary is a plan for a trip. It usually lists the flights, then the hotel …" (cut at "…"), a long navy bar close under the text. Click 2: the left text and bar turn grey; a dashed divider; right, "CONCISE", "Format: a table per day, the total at the bottom." (the format line of "The steps, in every trip request"), a short violet bar, one third of the long one (the ratio of the guide's own pair, about 150 against about 50 tokens). Grey note under both bars "tokens". Citation line: "Anthropic, Skill authoring best practices, 2026".
- **Linked content**: [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) ("The context window is a public good"; its own example, about 150 against about 50 tokens; keep the body of SKILL.md under 500 lines and link every file straight from SKILL.md (out of the notes in round 2: a second idea); one level deep, since with links inside links the agent can read part of a file and miss the next link; a table of contents over 100 lines; the four mistakes, now out of the notes because they repeat "Progressive disclosure" and the description slide).
- **TODO**: None. Round 3: the rule comes first, the itinerary example after it.

## 14. A fresh agent tests the skill

- **Section**: Writing a skill
- **Title**: A fresh agent tests the skill
- **Beat**: solved
- **Visual**: `clicks: 2`. Pattern 8 ("A side task gets its own window"); windows 250 high, caps at y 334, clear of the citation line. State 01: Agent X (agent glyph), cap "AGENT X", and its window: navy "instructions", navy "a skill for" / "writing skills" (skill-creator, named only in the notes), a tall grey "the whole conversation". Click 1: an arrow "the draft skill" / "and one test prompt" to Agent Y's window: navy "instructions", violet "draft skill: trip-planning", violet "test prompt: the Lisbon trip request" (two lines), much empty space; cap "AGENT Y · ITS OWN WINDOW". Click 2: violet serif between them, "Agent Y has only" / "what is written". Citation line: "Anthropic, skill-creator · Skill authoring best practices, 2026".
- **Linked content**: [skill-creator/SKILL.md](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md) (read November 2026; out of the notes in round 2: "2-3 realistic test prompts", and the two runs per prompt, "one with the skill, one without", the second being the baseline). [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) (two roles; evaluation before the skill). skill-creator's own one-line description, "A skill for creating new skills and iteratively improving them." (out of the notes in round 3: it says what the name says). To read real skills first (out of the notes): [anthropics/skills](https://github.com/anthropics/skills) and [Superpowers](https://github.com/obra/superpowers). From the Introduction: "Isolate it in a separate window" and "Measure your own setup".
- **TODO**: None. "AGENT Y · ITS OWN WINDOW" stays (the term subagent comes in the next chapter). Agent X is the trip planner itself (round 2). The measure counts itineraries in your format and within the 1,500 euro: the total itself comes from the budget check, so it would measure the script, not the skill. Round 3: the notes open on why the test needs a second agent; the two-roles sentence and "build the evaluation before the skill" are in Linked content only; the notes end on a skill that someone else wrote.

## 15. Read a skill before you install it

- **Section**: Trust and limits
- **Title**: Read a skill before you install it
- **Beat**: what can go wrong
- **Visual**: `clicks: 3`. A dashed frame, cap "SOMEONE ELSE'S SKILL", grey note "runs with your access" under the frame, holding a doc glyph "trip-planning/SKILL.md" and two slabs "scripts" (navy) and "dependencies" (grey). Click 1: violet badge 1 on SKILL.md. Click 2: badge 1 grey; violet badge 2 and a ring round scripts and dependencies. Click 3: badge 2 grey; a coral globe "external address" outside the frame, coral dashed arrows to it from SKILL.md (leaving the frame steeply, clear of the cap) and from the dependencies; a small coral slab "trip.md" rides the top of the arc from SKILL.md; violet badge 3 "find every one" under "external address". Coral is the danger colour, used only on this slide. Citation line: "Anthropic, Agent Skills overview, 2026".
- **Linked content**: [Agent Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview). [Agent Skills specification](https://agentskills.io/specification). [Agent Skills clients](https://agentskills.io/clients) (read 17 November 2026: the client list included Claude Code, VS Code, GitHub Copilot, Cursor, ChatGPT, Codex and Gemini CLI). Per surface, from the overview: in Claude Code a skill has full network access, through the Claude API it runs in a container with no network access, in claude.ai it depends on user and admin settings. Out of the notes in round 3: "The RAG chapter shows the same problem with retrieved documents." Out of the notes in round 2 (a second idea): the format is open, many agents read it, and the same skill can have network access in one agent and none in another, so test it where you plan to use it.
- **TODO**: `[verify]` the quote on trusted sources and the wording of the risks on the overview page. The trip-planning skill someone else wrote, with "better hotel picks", is a made-up case (decision 20). Round 3: no counted signpost before the three things to read; ends on a skill you can let the agent load on every trip.

## 16. The window with a skill

- **Section**: Trust and limits
- **Title**: The window with a skill
- **Beat**: remember
- **Visual**: `clicks: 2`. The trip window. State 01 (callback, grey): "instructions", "preferences", the five sections, "tool list", "trip request"; a grey bracket from the floor to the top of the stack, "read on every turn". Click 1 (decision 21, motion shows the change): the five sections slide right and fade; a violet "skill description" slab takes the place of the lowest one; "tool list" and "trip request" slide down onto it; the bracket shrinks with them and turns violet, grey note "kept small"; "instructions", "preferences" and "tool list" turn navy; grey note "free for the task" in the empty top of the window; on the left the two remember lines in violet serif: "Only the description" / "stays in the window." and "Exact work" / "goes in a script." Click 2: the remember lines, the description and the lower bracket turn grey; the note "free for the task" goes; two violet slabs fill the freed space, "search result · flights" and "search result · hotels"; a violet bracket "the work of the task" / "still fills the window"; bottom right, the violet cap "NEXT · SUBAGENTS" (y 350, clear of the page number).
- **Linked content**: Where a skill lives in one coding tool: a project skill in `.claude/skills/<skill-name>/SKILL.md`, a personal skill in `~/.claude/skills/<skill-name>/SKILL.md`; `/skill-name` starts one by hand. Not on the slide. The Subagents chapter opens with "Three search results fill the context" (flights, hotels, activities, about 200 options each).
- **TODO**: Seam: keep the bridge in step with the Subagents chapter's first slide, which adds `search_activities`. Round 3: click 1 says only what is new (the trip request on top, the script), and the remember lines without a counted signpost; the notes end on the third search with no question, because the first Subagents slide asks where the reading should happen (agree with the Subagents owner).
