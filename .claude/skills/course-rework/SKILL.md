---
name: course-rework
description: Rework the story, research and visuals of an AI Academy Slidev course deck with parallel agents. Restructures the deck around one goal and trade-off per section, researches facts and real incident screenshots, writes slides per section, runs a Feynman (story) review and a visual review per section, applies fixes and checks the whole deck. Use when asked to restructure, rework, review or redesign a course deck, to find sources or screenshots for slides, or to run a Feynman or visual review. Requires the academy-slides project setup (outline.md, pages/, theme/, check_sync.py, render_pages.sh).
---

# Course rework

The method used to rework "Agents in production" (datamindedacademy/agentic-ai-in-production, branch `three-questions-rework`), packaged for the next course. You coordinate; parallel agents do the section work through the workflow scripts in `workflows/`. The user decides at every stop.

## The pipeline

| # | Step | How | Stop for the user |
|---|---|---|---|
| 0 | Setup | Check the repo (below), make the scratch folder | |
| 1 | Restructure | `workflows/restructure.js`, then you write the outline | **Yes**: approve the story, sections, goals and trade-offs |
| 2 | Research and images | `workflows/research.js`, then `workflows/capture-images.js` | **Yes**: pick which facts, incidents and screenshots go in, between the two scripts |
| 3 | Write slides | `workflows/write-slides.js` (write, review, fix per section) | **Yes**: the user looks at the deck |
| 4 | Review | Render, then `workflows/section-review.js` (Feynman + visual per section) | **Yes**: the user vetoes or adds to the suggestions |
| 5 | Implement | `workflows/implement.js`, then you renumber and resync | |
| 6 | Whole deck | Render all, `workflows/deck-review.js`, fix seams yourself or with step 5 | **Yes**: final look |

Steps 4 and 5 repeat until the user is happy. Steps can be run alone: "find sources for section C" is step 2 only, "Feynman review per section" is step 4.

Never skip a stop. Summarise the reports for the user (what each reviewer proposes, where reviewers disagree, what you recommend) and wait for their decisions. Their feedback at these stops is what shapes the deck; a run without stops keeps the reviewers' wrong calls.

## The rules every agent follows

`references/rules.md`: story, slide, facts and names, and how to work alongside other agents. Read it before you write the outline, and before you judge any report. Each workflow agent also reads it plus its own brief in `references/`.

## Step 0: setup

The repo must have the academy-slides setup: `outline.md` (header plus `## N.` blocks), `pages/NN-slug.md`, `slides.md` listing them with `src:`, `patterns.md`, `theme/`, and `.claude/skills/academy-slides/` with `scripts/check_sync.py` and `scripts/render_pages.sh`. If any is missing, copy it from the agentic-ai-in-production repo (theme, academy-slides skill, `patterns.md` as a starting point) and tell the user what you copied. Read the repo's `.claude/skills/academy-slides/SKILL.md`.

Scratch folder: `$CLAUDE_JOB_DIR/tmp/rework` when that variable is set, else `<repo>/.rework/` (add it to `.gitignore`). Anything the user should keep (research notes, final reports) goes into the repo, e.g. `source-material/research/`.

Ask the user only what you can't find: what triggered the rework (dry-run transcript, feedback, a new audience), the course length and audience, and where the source material is.

## Running a workflow

Workflows run only because the user asked for this process; invoking this skill for a step is that request. Run each with the Workflow tool: read the script file and pass its full text as `script` (a `scriptPath` outside the working directory is refused), with `args` as JSON (not a string). To re-run after an edit, use the `scriptPath` the tool returned. Every script takes:

- `repo`: absolute repo path. `scratch`: absolute scratch folder. `skill`: this skill's folder (default `<repo>/.claude/skills/course-rework`).
- `sections`: `[{ "key": "A", "name": "Intro", "first": 1, "last": 10 }, ...]`, outline numbers, from the outline header. Some steps add per-section fields, listed in the script's header comment.

**Models (the user's rule).** Opus (`opus`, Opus 5.5) for everything that generates, designs or critiques: restructure, write, review, fix, implement, deck review. Sonnet (`sonnet`) only for research: gaps, research, verify and image capture. Every `agent()` call in the scripts sets its model; keep it that way when you edit them, and use the same split for any agent you spawn yourself.

## Step details

**1. Restructure.** Args add `inputs` (paths to old outline, transcript, feedback, source deck) and `intent` (the user's words on what the course should achieve). Three proposers write competing stories from different angles; a judge merges them into `<scratch>/restructure/story.md`. Show the user the story and the judge's open questions. Once approved, you write the outline: the header (the story, section shape, voice, build rule, names, numbers, shared pieces) and one `## N.` block per slide with Section, Title, Beat, Narrative, Visual, Linked content, TODO. Then create the pages as `TODO: new slide` placeholders and regenerate `slides.md` (or move existing pages with plain `mv` into their new numbers).

**2. Research.** `research.js` finds the gaps per section (claims without a source, places a real example or incident would land), researches them in parallel and has a separate agent try to refute every finding against its source. Result per section: `<scratch>/research/<key>.md` with confirmed facts (sentence plus URL), refuted ones, speaker-only facts and screenshot candidates. Show the user the candidates; they pick. Then `capture-images.js` with args `items: [{ "id": "13-supabase", "url": "...", "file": "public/incidents/13-supabase.png", "point": "what the audience must read" }]`. Put confirmed facts into the outline blocks (Narrative, Linked content) and drop their `[verify]`; copy the research file into the repo (`source-material/research/`).

**3. Write slides.** Each section gets a writer (from the outline and `patterns.md`), then a Feynman reviewer and a visual reviewer on the render, then a fixer. Afterwards run the sync check and render the full deck yourself; build contact sheets and look.

**4. Review.** Render every section first, one at a time (parallel renders clash):

```bash
for s in "A 1 10" "B 11 27"; do set -- $s; .claude/skills/academy-slides/scripts/render_pages.sh $2 $3 <scratch>/render/$1; done
```

Then `section-review.js` with `render` set per section, `round` (1, 2, … so later rounds don't overwrite earlier ones) and `focus` (the user's feedback, verbatim gist). Reports land in `<scratch>/review/r<round>/<key>-feynman.md` and `<key>-visual.md`. Read all of them, summarise for the user, and collect decisions per section: which swaps, merges and cuts are accepted, which suggestions are rejected, which shared component each section may edit.

**5. Implement.** `implement.js` with per-section `reports` (paths), `decisions` (text) and `owns` (component names). Each section's implementer edits only its own pages and outline blocks. Afterwards you do the cross-section work: page moves for accepted swaps and merges (plain `mv`, never `git mv`), `slides.md` regeneration, and slide-number references with `scripts/renumber_refs.py` (`--dry` first, read every change, then `--apply`; it is a heuristic, check numbers it skipped). Run the sync check and render every section.

**6. Whole deck.** Render the full deck into one folder, then `deck-review.js` with `render`, `flowRanges` (two halves) and `callbacks` (the pictures that come back, from the outline header). Mechanical fixes you apply yourself; redesigns go back through step 5.

## Before you report

- `python3 -I .claude/skills/academy-slides/scripts/check_sync.py .` prints `In sync`.
- Every section renders with 0 Vue warnings, and you looked at the final click state of every slide (contact sheets with ffmpeg: `ffmpeg -pattern_type glob -i '<dir>/*-0[1-6].png' -vf "scale=640:-1,tile=3x3" sheet-%02d.png`).
- `grep -rn "\[verify\]\|\[speaker:" outline.md` gives the list of facts the speaker must confirm. Put it in your report.
- Commit only when the user asks.

Report per section what changed, the structural changes (moves, merges, new slide count), the reviewer suggestions you rejected and why, the open `[verify]` items, and where renders and reports are.
