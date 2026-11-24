# Deck rules

Every agent in the course rework reads this. The repo's `outline.md` header adds course-specific rules (the running example, allowed names, colour meanings, shared pieces); where they are stricter, they win.

## Repo conventions

This repo's layout differs from what the briefs name. Where a brief says `outline.md`, `pages/`, `slides.md`, `patterns.md`, `theme/components/` or `.claude/skills/academy-slides/`, use the paths below. There is no academy-slides skill in this repo; `patterns.md` is the component tour and the outline header is the voice guide.

- Three chapters use this layout: `slides/introduction/`, `slides/skills/` and `slides/rag/`. Below, `introduction` stands for the chapter folder you work in. Render a Skills or RAG range with `CHAPTER=skills` or `CHAPTER=rag` in front of the render command. Other chapters (Subagents, MCP, Recap) belong to another owner: never edit them.
- `slides/introduction/outline.md` is the source of truth: a header (the story, section shape, voice, build rule, names, shared pictures), then one `## N. Working name` block per slide with Section, Title, Beat, Narrative, Visual, Linked content and TODO.
- One page per slide: `slides/introduction/pages/NN-slug.md` with `outline: N` in its frontmatter. `slides/introduction/slides.md` lists the pages with `src:`. Frontmatter as the examples in `patterns.md` show: `layout: default`, `outline: N`, `label:` set to the outline's Section (this theme reads `label`, not `tag`), `clicks: N`.
- A block's Narrative equals its page's speaker notes, with the `[click]` paragraphs joined by single spaces. Check from the repo root with `python3 -I .claude/skills/course-rework/scripts/check_sync.py slides/introduction`. It also prints `In sync` for a page that has no notes yet, so check your own pages have them.
- `slides/introduction/patterns.md` holds the house visual patterns and documents the shared components `slides/components/IxGlyph.vue` and `IxMap.vue` and the classes in `slides/styles/introduction.css`. Copy their markup; never copy a component's SVG into a page. Nobody owns these shared files, `slides/style.css`, `slides/theme/` or anything outside `slides/introduction/`: don't edit them, list what you need in your report. Don't use the `Ce*` components or the `ce` classes of the earlier deck.
- Render a range: `.claude/skills/course-rework/scripts/render_pages.sh FIRST LAST OUTDIR` (outline numbers, OUTDIR absolute; it waits its turn when another agent is rendering, which can take minutes). Output `NNN-MM.png`: NNN is the slide's position in the render, MM the click state, `01` before any click. The script prints which page each NNN is; the log is at `OUTDIR.log`.
- Images live under `slides/public/` and are referenced from the root: `/images/intro/loca-bench-fig1.png`.
- No `<style>` blocks in a page and no blank lines inside inline SVG.
- Markers: `[added]` (proposed, the user must accept), `[verify]` (not confirmed from a trusted source), `[speaker: …]` (a fact only the speaker knows, as a placeholder in the notes).

## The story

1. **One question per section, opened by a goal slide.** GOAL: what we want. TRADE-OFF: what getting it costs. The section then works through that trade-off.
2. **Beats.** Each section runs: what can go wrong, under the hood, solved, remember. One remember slide closes each section with at most three lines.
3. **An anchor shows where we are.** One map comes back at every section transition, same geometry, only the highlight moves.
4. **One running example through the deck**, real where possible. A pill marks what the team really built or measured ("in practice"); another marks a hypothetical stage ("what if"). A general lesson gets no pill. Don't introduce parallel examples.
5. **Feynman test.** After each slide a smart newcomer can say in one sentence what they learned. Every new idea gets an everyday comparison in the notes (a hotel key card for a token, a taxi rank for a connection pool, a motorway jam for the knee in a latency curve). Pick one comparison per idea and carry it to the slides that build on it, rather than a new one each time.
6. **Order.** Never use an idea before the slide that explains it. Each slide's notes end where the next slide starts; a question that the next slide answers is a good bridge.
7. **Notes never say slide numbers.** Refer to the idea: "the trade-off from the start of this part", "the incident from earlier".
8. **Callbacks.** When a later slide reuses an earlier picture, the notes say so, and the picture returns grey with only the new part in colour.
9. **Cut before you add.** A slide that repeats a point, or that only carries a list, is a candidate to merge or move to the backups.

## The slide

1. **One idea per slide.** The title is the topic in a few plain words; the claim goes in the notes or a takeaway line.
2. **Word budget.** At most 20 words on the slide besides the title and the labels inside a drawing; 35 for a table. Bullets are the last resort, at most 4.
3. **Draw it.** A slide that is only text becomes a drawing, preferably an object the audience knows: a sticky note against a gate, an approval card, a stack of dialogs, a sliding scale, a before and after. Inline SVG in the house style (`.dg` classes) or theme components; simple icons and labels, no illustrations.
4. **Things appear when they are said.** Click state 01 shows the title and only what the notes say before the first `[click]`. Every other element appears at the click whose sentence mentions it. Never show the full picture first and highlight parts of it afterwards (the exception is a picture the audience has already seen, see Callbacks). At most 5 clicks; `clicks:` in the frontmatter matches.
5. **Dim what is done** with `dg-dim` when the elements are separate points; keep a picture that builds up. Motion only to show change (something grows, flows, moves or is replaced).
6. **Colour has a meaning.** Violet: look here now. Navy: the system, what is enforced. Grey: context, done. Coral: danger only. The outline header may add colours for one section (for example cache versus fresh input); use them the same way everywhere.
7. **Readable from the back of the room.** No text under about 12px in the render. A screenshot is large enough that its headline reads at a glance; crop it, don't shrink it.
8. **Not crowded.** Leave white space; one focus at each click. If it doesn't fit, cut words or split the idea, don't shrink fonts. Text must not run into the footer or page number.
9. **Technical pitfalls.** Arrow marker ids unique per slide (`arr-NN`). Never `:class` on the same element as `v-click`; wrap one in the other. Clicks driven only by `$clicks` need `clicks: N`. No `v-switch` next to `v-click`. SVG text doesn't wrap: split long labels over two `<text>` lines. `<g v-click>` works in SVG.

## Facts and names

- **Never invent a number, date, quote or fact.** A researched fact carries its source URL in Linked content and in the notes. An unconfirmed one gets a `[verify]` TODO in its outline block. A fact only the speaker knows (contracts, what the team built, their own measurements) gets a `[speaker: …]` placeholder in the notes and a `[verify]` TODO.
- **No product, vendor or organisation names on slides**, except those the outline header allows (an open protocol, for example). Use generic labels: chat client, model provider, vector database, API gateway.
- **Citations** (this deck, user decision 2026-11-17): a slide with a sourced fact carries one citation line, bottom left, small grey print: `<p class="sm-src">Authors or organisation, short title, year</p>`. Real source names are allowed in that line only. No line where there is no source, and no generic labels that look like a citation ("one production agent, 2025").
- **Images are real or drawn.** A real screenshot of a published source (an incident write-up, an advisory, a vendor post) goes through the evidence-card component, shows names as published, has a generic label under it and its URL in the notes. Everything else is drawn in the house style. No stock photos, no AI-generated images, no emoji. Memes and reaction GIFs only when the speaker picks them.

## Working alongside other agents

- Edit only the pages and `## N.` blocks of your own section. Other agents edit `outline.md` at the same time: make small targeted Edits; if one fails because the file changed, re-read and retry. Never rewrite `outline.md` wholesale; never touch `slides.md`, another section, or the header unless your prompt says so.
- Shared components in `theme/components/`: edit one only if your prompt says you own it. Otherwise list the change you need in your report.
- Never add, delete, rename, reorder or renumber page files. The coordinator does that after you.
- Render only your own range, each time into a new empty folder. If a render fails with Vite or client errors, another render probably clashed with yours: wait 30 seconds and retry once.
- Reports and reviewers may cite stale slide numbers or file names. Go by content.
- Never hard-wrap prose in markdown.
