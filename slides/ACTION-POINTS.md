# Slide action points

Scope: Introduction, RAG and Skills. Mark a point `[x]` when it is done.
Do not change Mario's chapters (MCP, Subagents) for now.
Changes to the exercises are in `exercises/ACTION-POINTS.md`, for another session. This list changes slides only.

## Change log

One line per slide, written when the slide changes. Newest at the bottom.

Form: `- <chapter> · "<slide title>" · Added | Updated | Deleted · <what changed or why> · <action point>`

Example: `- RAG · "One search brings in what the ticket needs" · Updated · removed the source line · RAG: source lines`

### 2026-11-27 · Phase 1: extras, flowcharts, test slides, source lines

Introduction (flow: 16 slides)
- Introduction · "Extras" divider · Deleted · the extras left the flow · General: extras
- Introduction · "Back to the ticket" · Updated · moved to `introduction/extras/` · General: extras
- Introduction · "One order, not the history" · Updated · moved to `introduction/extras/` · General: extras
- Introduction · "The case notes" · Updated · moved to `introduction/extras/` · General: extras
- Introduction · "Context compaction" · Updated · moved to `introduction/extras/` · General: extras
- Introduction · "How much an agent reads" · Updated · moved to `introduction/extras/` · General: extras
- Introduction · "Attention is shared" · Updated · moved to `introduction/extras/` · General: extras
- Introduction · "The middle is read worst" · Updated · moved to `introduction/extras/` · General: extras
- Introduction · "More tools, worse choices" · Updated · moved to `introduction/extras/` · General: extras

RAG (flow: 21 slides)
- RAG · "Extras" divider · Deleted · the extras left the flow · General: extras
- RAG · "Answer only from the passages" · Updated · moved to `rag/extras/` · General: extras
- RAG · "Check the draft against its passages" · Updated · moved to `rag/extras/` · General: extras
- RAG · "Rewrite the query" · Updated · moved to `rag/extras/` · General: extras
- RAG · "Compress a passage" · Updated · moved to `rag/extras/` · General: extras
- RAG · "Search a page as an image" · Updated · moved to `rag/extras/` · General: extras
- RAG · "A long window against RAG" · Updated · moved to `rag/extras/` · General: extras
- RAG · "Guard who writes" · Updated · moved to `rag/extras/` · General: extras
- RAG · "Three questions decide if you need an index" · Updated · moved to `rag/extras/`; notes stand alone · General: flowcharts
- RAG · "Test the search on your own closed tickets" · Deleted · testing is said in the Introduction and at the end only · General: testing
- RAG · "One search brings in what the ticket needs" · Updated · source line removed (the drawing is ours); the notes keep the paper · RAG: source lines
- RAG · "One test: two thirds fewer failed retrievals" · Updated · source line kept (the source's own numbers); notes no longer announce the test slide · RAG: source lines
- RAG · "When to use RAG, or not" divider · Updated · notes without the flowchart and the test · General: flowcharts, testing
- RAG · "Exact names need a plain search" · Updated · notes: new bridge to "Back to the ticket" · General: flowcharts
- RAG · "Back to the ticket: the rule and the case" · Updated · notes: new bridge to "What to remember" · General: testing

Skills (flow: 19 slides)
- Skills · "Extras" divider · Deleted · the extras left the flow · General: extras
- Skills · "Agents needed a portable way to carry expertise" · Updated · moved to `skills/extras/`; returns to the flow as a history slide · General: extras
- Skills · "One provider's skills became an open standard" · Updated · moved to `skills/extras/`; returns to the flow as a history slide · General: extras
- Skills · "A script gives the same count every run" · Updated · moved to `skills/extras/` · General: extras
- Skills · "The provider's numbers for each level" · Updated · moved to `skills/extras/` · General: extras
- Skills · "Four questions decide if it belongs in a skill" · Updated · moved to `skills/extras/`; notes stand alone · General: flowcharts
- Skills · "Build a skill with one agent, test it with another" · Deleted · testing is said in the Introduction and at the end only · Skills: remove the test slide
- Skills · "When to use a skill, or not" divider · Updated · notes without the four questions and the test · General: flowcharts, testing
- Skills · "A skill with a CLI can replace an MCP server" · Updated · notes: new bridge to "Back to the ticket" · General: flowcharts
- Skills · "Back to the ticket: both follow the procedure" · Updated · notes: new bridge to "What to remember" · Skills: remove the test slide
- Skills · "What to remember about skills" · Updated · column 4 no longer says "test on your tickets" · General: testing

Open after phase 1
- "What to remember about RAG" still names the test in takeaway 4 and draws the three questions flowchart.
- "What to remember about skills" still draws the four questions flowchart in column 4.
- The extras file at the end of the deck does not exist yet; the moved pages are not in the deck until it does.
- `vite.config.ts` does not watch `<chapter>/extras/notes/` in dev mode.

### 2026-11-27 · Phase 4: content edits

Deck frame (new folder `frame/`, new parts `07-workshop-setup`, `08-conclusions`, `09-extras`)
- Frame · "Your trainers" · Added · after the cover; picture and three facts each, all placeholders · General: trainer slide
- Opening · "Course overview" · Deleted · merged into the Introduction divider · General: opening slides
- Introduction · "Introduction" divider · Updated · now the course overview, Introduction marked "we start here" · General: opening slides
- Frame · "Workshop setup" · Added · between the Introduction and RAG; five steps from the READMEs · General: workshop setup
- Frame · "The exercises build the support agent with Agno" · Added · the real `Agent(...)` call and the table from course terms to Agno names · General: Agno
- Frame · "Each technology controls one part of the window" · Added · the window, one click per technology, embeddings under RAG · General: final recap
- Frame · "When to use what" · Added · one table: use it when, not when, what it costs; last line is the second testing mention · General: when to use what, testing
- Recap · "Recap of day 1" · Updated · imports the "What to remember" slides of Introduction, RAG and MCP · General: day 1 recap
- Extras · "Extras" divider + 19 slides · Added · end of the deck; the two flowcharts first, then the chapter extras · General: extras, flowcharts

Introduction (flow: 16 slides)
- Introduction · "What the agent sees" (Part 1 divider) · Deleted · the part name stays as the label of its slides · General: opening slides
- Introduction · "Each later chapter repairs one part of this window" · Added · slide 15: the agent's window, one tag per later chapter with its move · Introduction: link to the example
- Introduction · "Before we move on: an example" divider · Updated · new title "Context engineering on the support agent" (not requested, to confirm) · Introduction: link to the example
- Introduction · "For every move: measure the change" · Updated · notes: the only slide of the chapter that states the testing approach · General: testing
- Introduction · "What to remember about context engineering" · Updated · notes: testing paragraph removed; bridge names the workshop setup · General: testing
- Introduction · "Four moves shape the window", Part 3 divider, "Every order goes in, the reply comes last" · Updated · notes and bridges only · Introduction: link to the example

RAG (flow: 23 slides)
- RAG · "The model knows only its training, not this store" · Updated · new title (was "The agent answers from stores in general"); the training slab of the Introduction at click 1 · RAG: open from the limits of a model
- RAG · "Pasting it all in buries the answer" · Updated · trimmed to 2 clicks; "about 31,000 tokens" (measured) · RAG: trim
- RAG · "One search brings in what the ticket needs" · Updated · caption frames RAG as your own documents · RAG: open from the limits of a model
- RAG · "Search by meaning finds other words" · Updated · query box: same height and line as the passage box, arrows from its right edge · RAG: query box
- RAG · "An embedding turns a text into a vector" · Added · slide 9: word, model, vector; the notebook's words as points; similarity of three pairs · RAG: embeddings slide
- RAG · "Index once, search every time" · Updated · cap SEARCH TIME (was QUERY TIME) · Exercise review
- RAG · "Embedding: the model decides what is close" · Updated · measured ranks; notes name the old 14-day page · Exercise review: outdated document
- RAG · "Refining: search wide, keep the best few" · Updated · the old page is first in the wide list; a new click filters it on its status field · Exercise review: filter
- RAG · "Exact names need a plain search" · Updated · measured rank "about 60th"; corrected note · Exercise review: notes
- RAG · "Back to the ticket: the rule and the case" · Updated · shows the repair of the exercise, no reranker · Exercise review: repair
- RAG · "What to remember about RAG" · Updated · no test, no flowchart; takeaway 3 "An old page looks like the answer: filter it in code" (new, to confirm) · Open after phase 1
- RAG · "Exercise: give the support agent a search" · Added · last slide: the ticket, five steps, what to watch in the viewer · General: lead-up
- RAG · other slides · Updated · numbers and notes only (paths, token counts)

Skills (flow: 21 slides)
- Skills · all slides · Updated · the skill is named `refund`, with the real lines of the exercise · Exercise review: one name
- Skills · "A skill loads only the procedure a ticket needs" · Updated · call is `get_skill_instructions`; the history line left for its own slide · Exercise review: tools
- Skills · "Skills began at Anthropic, now an open standard" · Added · slide 4: timeline, Anthropic logo, skills illustration · Skills: history
- Skills · "The team's steps load if the description matches" · Updated · drawing on top: ticket, description, body · Skills: drawings
- Skills · "A skill is a folder with a SKILL.md" · Updated · the real `refund/` folder with a peek at each file · Skills: drawings
- Skills · "SKILL.md opens with a name and a description" · Updated · the real front matter; lines from each field to its tag · Skills: drawings
- Skills · "A skill enters the window in three levels" · Updated · the skill tools in the window, "about 800 tokens" ([verify] on the course model) · Exercise review: fixed cost
- Skills · "Only the script's output enters the window" · Updated · `get_skill_script`; note "step 2 says run" · Exercise review: run the script
- Skills · "Say what the skill does and when to use it" · Updated · rebuilt: earbuds and sweater tickets, the bad and the good description · Exercise review: loads when it must not
- Skills · "Write only what the model can't know" · Updated · the real steps 4 and 5 · Exercise review: one name
- Skills · "Move rare cases to references" · Updated · the 150 euro case and the vacuum ticket; two ticket tags, not four · Skills: ticket boxes; Exercise review
- Skills · "Back to the ticket: both follow the procedure" · Updated · three text rows, no reply cards · Skills: trim
- Skills · "What to remember about skills" · Updated · column 4 draws instructions, skill, code · Open after phase 1
- Skills · "Exercise: give the agent the refund procedure as a skill" · Added · last slide: tickets, five steps, the viewer · General: lead-up
- Skills · extras "Agents needed a portable way to carry expertise", "One provider's skills became an open standard" · Deleted · replaced by the history slide · Skills: history

To supply or confirm
- Trainer slide: `public/images/frame/ege-ozan-ozyedek.jpg`, `mario-massimetti.jpg`, and six facts in `frame/pages/01-your-trainers.md`.
- Workshop setup notes: where the API key comes from; that the viewer opens from a Codespace.
- Skills history: the Anthropic logo comes from the site header, not a press kit; the source of the illustration.
- `COURSE-BRIEF.md` needs lines for the exceptions: Agno and Anthropic named, a history slide, links between chapters on Introduction slide 15 and RAG slide 1.
- MCP and Subagents have no lead-up slide (Mario's chapters).

### 2026-11-27 · Phase 5: review fixes

Three review agents read the rendered slides; their findings are fixed below. Checks: sync passes (Introduction 16, RAG 23, Skills 21), the build passes, the full export has 138 slides (118 in the flow, 20 extras).

Introduction
- Introduction · "Each later chapter repairs one part of this window" · Updated · MCP points at the tool list and the order history; Subagents at a findings slot; same window and move names as the final recap; move names in violet, no small drawings · Review
- Introduction · "Four moves shape the window" · Updated · the loaded slab stays, so the arrows end on it · Review
- Introduction · slides 1 to 4 · Updated · label "Part 1 of 3 · What the agent sees" · Review

Frame
- Frame · "Workshop setup" · Updated · the Codespaces path that asks for the key (badge or "New with options"); "OpenRouter API key" · Review
- Frame · "The exercises build the support agent with Agno" · Updated · search row: "`knowledge=`, or your own search function as a tool" · Review
- Frame · "Each technology controls one part of the window" · Updated · move names in violet, no small drawings · Review
- Frame · "When to use what" · Updated · plain claims, two lines per cell at most · Review

RAG
- RAG · "Back to the ticket: the rule and the case" · Updated · two tool calls (policies, then past cases) with the passages the exercise really returns; 4 clicks · Review (must)
- RAG · "An embedding turns a text into a vector" · Updated · the notebook's 16 words; pairs high to low; clearer cap · Review
- RAG · "Pasting it all in buries the answer" · Updated · the documents are inside the instructions slab, as in EX 2 · Review
- RAG · "Small, stable documents go in the instructions" · Updated · title was "... go in the prompt"; one term · Review
- RAG · "Embedding: the model decides what is close" · Updated · shows the 1st result (the old page); rule box ends at "choose for your language" · Review
- RAG · "One test: two thirds fewer failed retrievals" · Updated · unexplained bar markers removed · Review
- RAG · "Chunking: one idea per chunk" · Updated · the methods line is readable and with the rows · Review
- RAG · "Refining", "One search brings in what the ticket needs", "What to remember about RAG" · Updated · "size guide" as one name; shorter caption; "instructions" · Review
- RAG · notes of slides 4, 5, 8, 11 to 14, 17 · Updated · testing sentences removed; the near miss points to Part 2 · Review

Skills
- Skills · "Skills began at Anthropic, now an open standard" · Updated · moved to slide 5 (after the trade-off); three points, each year one time · Review
- Skills · "Only the script's output enters the window", "Move rare cases to references" · Updated · one version of SKILL.md on both; the reference shows its real first lines; skill tools slab on both window slides · Review (must)
- Skills · "A must-hold step can't depend on a skill" · Updated · cap "SUPPOSE IT DOES NOT LOAD"; steps 4 and 5 on the card · Review
- Skills · "Say what the skill does and when to use it" · Updated · WHAT, WHEN, NOT labels horizontal · Review
- Skills · "A skill enters the window in three levels" · Updated · the parts column no longer reads as file order · Review
- Skills · "Back to the ticket: both follow the procedure" · Updated · one shared reply line; rows fill the slide · Review
- Skills · "Exercise: the refund procedure as a skill" · Updated · one-line title (was "Exercise: give the agent the refund procedure as a skill"); the viewer command · Review

Decided
- Main rule: two forms stay. "The right information, at the right time, in the right amount" (cover, final recap) and "The right context at the right time" (Introduction).
- Introduction · example divider · Updated · title "Context engineering on an example agent" (it must say that the agent is an example) · Presenter decision

### 2026-11-27 · After the first look

- Frame · "Workshop setup" divider · Added · a divider slide opens the block between the Introduction and RAG · Presenter request
- Frame · "The exercises build the support agent with Agno" · Updated · the Agno logo at the right of the "In Agno" column head (official file, from the Agno repository README) · Presenter request

### 2026-11-29 · Simplification

Presenter request: less text on the slides, no small grey sub text unless it carries the point, grids with small drawings in place of text tags. 38 slides changed (Introduction 7, RAG 17, Skills 14); the cut text is in the speaker notes. Before and after of each slide were reviewed on a review page.

- Introduction · slides 1 to 4, 10, 11, 15 · Updated · grey sub lines and captions removed; lane names above the windows on "do in code what needs no model"; shorter tags on "Each later chapter repairs one part of this window" · Simplification
- RAG · "What RAG gives you and what it depends on" · Updated · six sentences became a 3 x 2 grid of small drawings · Simplification
- RAG · "The model knows only its training, not this store" · Updated · source lines and note removed; an arrow from training to the reply · Simplification
- RAG · "Search method: combine meaning and words" · Updated · the "finds / misses" notes removed; larger ranked lists · Simplification
- RAG · "One test: two thirds fewer failed retrievals" · Updated · the start line and the failure rates moved to the notes · Simplification
- RAG · slides 2, 3, 6, 8, 9, 10, 12, 14, 16, 19, 20, 21, 23 · Updated · grey sub lines removed or shortened · Simplification
- Skills · "The team's steps load if the description matches" · Updated · six text tags became a 3 x 2 grid of small drawings · Simplification
- Skills · "Typed from memory, one ticket ends two ways" · Updated · grey lines removed, a "≠" between the two resolutions; the reply row stays (presenter) · Simplification
- Skills · "A skill is a folder with a SKILL.md" · Updated · the peeks at the files removed; one line per card · Simplification
- Skills · "A must-hold step can't depend on a skill" · Updated · grey lines removed; a code box points into the refusal · Simplification
- Skills · slides 2, 3, 5, 8, 9, 10, 13, 14, 16, 21 · Updated · grey sub lines removed or shortened · Simplification
- RAG · "Chunking: one idea per chunk" · Updated · redrawn (presenter): the whole page as one blurred point far from the question on a vector plane, the chunks as separate points with one close to it; a page that splits into chunks; two small neutral choices (where to cut, what the search returns); no method is marked as better · Simplification
- RAG · "Refining", "Search method", "Exact names need a plain search", "What to remember about RAG" · Updated · ranks written as "1st", "8th", "was 8th" · Presenter
- Introduction · "A model only writes text" · Updated · back to its version before the simplification: the grey line under each limit stays · Presenter
- Drafts waiting for the presenter (`slides/drafts/`): RAG "Small, stable documents go in the instructions" (new message: general instructions against domain knowledge) and Introduction "For every move: measure the change" (one simple drawing)
- Titles · Not changed · two title passes were made and dropped (presenter); the low priority point stays open

### 2026-11-29 · Polish

- 14 slides · Updated · larger, centred drawings and even spacing; no words, titles or clicks changed (Frame 1, 5; Introduction 13; RAG 6, 8, 9, 14, 17, 20, 22; Skills 5, 7, 14, 21) · Polish
- RAG · "Embedding: the model decides what is close" · Updated · the tag reads "Same texts, another model: another similarity." (was "Models differ: choose for your language."); the notes say why: its training data and its languages · Presenter
- Frame · "Workshop setup" · Updated · five short numbered steps with the buttons and commands drawn; a QR code of the repository (verified) · Presenter: more concise and visual
- Frame · "The exercises build the support agent with Agno" · Updated · sub lines removed; the two code lines the table names are marked · Presenter: more concise and visual
- RAG · "Exercise: give the support agent a search" · Updated · one layout with the Skills exercise slide: the ticket, five steps with a small drawing each, the viewer · Presenter: more concise and visual
- Skills · "Exercise: the refund procedure as a skill" · Updated · same layout as the RAG exercise slide · Presenter: more concise and visual
- Frame · "Workshop setup" · Updated · the "Allow" step removed (it stays in the notes); the check runs the agent of the first exercise, `1-rag/agent.py sweater-return`, until the repository has its own setup check · Presenter

### 2026-11-30 · Redesign of six slides (approved drafts)

- Introduction · "Instructions tell the model its job" · Updated · three AGENTS.md cards became one folder tree (home, repo, subfolder), joined into the window · Redesign
- Introduction · "For every move: measure the change" · Updated · the table became one picture: a stack of tasks runs twice through the agent, before and after the change · Redesign
- RAG · "Instructions hold the job, a search the domain" · Updated · title was "Small, stable documents go in the instructions"; new message: general instructions in the instructions, domain knowledge behind a search; the stable-against-changing idea is dropped · Redesign (presenter)
- RAG · Part 3 divider, "What to remember about RAG", chapter notes, extras "Three questions decide" · Updated · the old idea removed; the first question of the extras flowchart is "General, for every ticket?" · Redesign
- Frame · "When to use what" · Updated · RAG row: "domain knowledge, found by what it means"; "general rules: the instructions" · Redesign
- Skills · "Typed from memory, one ticket ends two ways" · Updated · the table became a fork: the ticket splits into two lanes, one per colleague · Redesign
- Skills · "A skill enters the window in three levels" · Updated · three moments of the same window: always, on a match, when a step needs it · Redesign
- Skills · "Back to the ticket: both follow the procedure" · Updated · both tickets run into one skill card and come out as their own resolution · Redesign

### 2026-11-30 · Trainer slide

- Frame · "Your trainers" · Updated · the pictures of Ege and Mario (cropped to head and shoulders), in the form of the speaker slide of the Agentic AI in production deck: a rounded portrait, name, role, and three fact rows of one line each (role, background, in this course); no fun fact · General: trainer slide

### 2026-11-30 · Introduction order

- Introduction · "Each later chapter repairs one part of this window" · Updated · moved to slide 12, right after "For every move: measure the change"; it is now the last slide of Part 3; notes say the room meets this agent in a few minutes · Presenter
- Introduction · "What to remember about context engineering" · Updated · moved to slide 13; its bridge leads into the example · Presenter
- Introduction · example divider, "The support agent answers the store's tickets", "Every order goes in, the reply comes last" · Updated · now slides 14 to 16, the end of the chapter; the bridge of the last one leads to the workshop setup · Presenter
- Recap · "Recap of day 1" · Updated · the import follows the new file name of "What to remember" · Presenter

## General

- [x] Add a trainer slide for Ege and Mario: one picture and some facts for each. Use placeholders for the pictures.
- [x] Reduce the three opening slides to one: "Course overview", the "Introduction" divider, the "Part 1" divider.
- [x] Remove the extras slides from all chapters. Move them to the end in an new extras markdown
- [x] Move the flowchart slides out of the chapters into a new extras file at the end of the deck: RAG "Three questions decide if you need an index", Skills "Four questions decide if it belongs in a skill". The other "when to use" slides stay in the chapter.
- [x] Add one "when to use what" slide at the end of the deck, with more nuance than the flowcharts.
- [x] Add a final recap slide after "What to remember about subagents": context engineering, RAG, embeddings, MCP, skills, subagents. You can add a new conclusions markdown in which you have this slides
- [x] Add a day 1 recap at the start of day 2. Reuse the "what to remember" slides of Introduction, RAG and MCP.
- [x] Mention the testing approach two times only: in the Introduction and at the end of the deck. Remove it from each chapter.
- [x] Review the slides against the exercises. For each exercise: do the slides teach what the exercise needs, and how critical is each mismatch?
- [ ] Add a short lead-up slide before each exercise. (RAG and Skills done; MCP and Subagents are Mario's chapters.)
- [x] Add a slide that introduces Agno: the framework and its primitives. Decide where it fits.
- [x] Add a slide that introduces the repository: where it is, how to open it in Codespaces. Decide where it fits. This can just be a slide that simply says workshop setup or something.


## Introduction

- [x] Make the link between the context engineering part and the example agent clear.

## RAG

- [x] Open the chapter from the limits of a model in the Introduction ("A model only writes text"). Frame: RAG lets the model use your own data.
- [x] Trim "Pasting it all in buries the answer".
- [x] Remove the source line on "One search brings in what the ticket needs". Remove each other source line where the drawing does not come from the source.
- [x] Correct the layout of the query box on "Search by meaning finds other words".
- [x] Add one embeddings slide before "Index once, search every time".


## Skills

- [x] Add the history of skills at Anthropic to the flow. Visuals: the skills illustration (`demegroup-ai-workshop/slides/public/images/block1/skills-illustration.svg`, copy it into this deck) and the Anthropic logo. Screenshot candidates are in `public/images/skills/candidates/`. Start from the extras "Agents needed a portable way to carry expertise" and "One provider's skills became an open standard", and correct their timeline.
- [x] Add drawings to "The team's steps load if the description matches", "A skill is a folder with a SKILL.md" and "SKILL.md opens with a name and a description". Make the story easy to follow.
- [x] Reduce the ticket boxes on "Move rare cases to references".
- [x] Trim "Back to the ticket: both follow the procedure".
- [x] Remove "Build a skill with one agent, test it with another".

## From the exercise review (proposed, to confirm)

Critical
- [x] Skills: use one name for the skill. The exercise says `refund`, the slides say `broken-item`.
- [x] Skills: on "Move rare cases to references", use the exercise's case: the vacuum ticket reads `references/item-of-150-euro-or-more.md`. Replace the made-up `partner-items.md` and `warranty.md`.

Medium
- [x] RAG: show the viewer one time (lead-up or setup slide).
- [x] RAG: name the outdated document in the index as a failure (the old 14-day page), on "Embedding" or "Refining".
- [x] RAG: on "Refining", add the filter on a field (status, date) next to reranking.
- [x] RAG: make "Back to the ticket: the rule and the case" show the repair of the exercise (no reranker there).
- [x] RAG: use "similarity" and "vector" on the new embeddings slide, with the word pairs of the notebook.
- [x] Skills: show the tools of the exercise (`get_skill_instructions`, `get_skill_reference`, `get_skill_script`) in place of `load_skill`.
- [x] Skills: on "Only the script's output enters the window", say that the step must tell the agent to run the script.
- [x] Skills: show the fixed cost of the skill tools in the window (about 800 tokens).
- [x] Skills: on "Say what the skill does and when to use it", add the description that loads when it must not (the sweater ticket).
- [x] Skills, RAG: correct the speaker notes that contradict the exercises, and the old file paths.

## Do not change

- Introduction: "The support agent answers the store's tickets" and "Every order goes in, the reply comes last".
- RAG: "To the model, RAG is just a tool".

## Low prio / Fine tuning (only after above are done)

- [ ] Trim "Index once, search every time" (to confirm with Jesus: his "slide 38" is possibly a Skills slide).
- [ ] Rewrite the slide titles to remove AI writing patterns (option: https://github.com/blader/humanizer).
- [ ] Add more visuals (more symbols when related, a bit more color).
- [ ] Change the accent color of the slides (current red?) to one that complements purple more, and use it more.
- [ ] Better visuals
- [ ] Replace or remove the repeated box illustrations. Use real screenshots and original visuals where possible.
