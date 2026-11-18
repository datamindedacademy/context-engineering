# Course rework: repo profile

Read by every agent of the course-rework-v2 skill, after its `rules.md`. The story and voice of each chapter live in its outline header.

## Paths

- Slidev root: `slides/` (holds `slides.md`, `package.json`, `components/`, `setup/preparser.ts`, `vite.config.ts`).
- Chapters this rework may edit: `slides/introduction/`, `slides/skills/`, `slides/rag/` (owner Ege).
  - `slides/rag/` uses the v2 layout (pages with words only, `notes/`, chapter drawings in `slides/components/rag/`).
  - `slides/introduction/` and `slides/skills/` still use the old layout (inline notes, a Narrative in the outline, SVG in the pages). The coordinator moves a chapter with `split_notes.py` before agents work on it. `slides/introduction/parked/` holds slides that belong to the MCP and Subagents chapters: leave them.
- Chapters owned by someone else (never edit): Subagents and MCP (`slides/parts/03-subagents.md`, `slides/parts/05-mcp.md`), the Recap, and the chapter dividers in `slides/parts/` except their notes when the user asks.
- Deck settings and chapter order: `slides/slides.md`. Only the coordinator edits it, and only when the user asks.
- Component list: `slides/COMPONENTS.md` (regenerate with `component_catalog.py slides`).
- Primitives: `slides/components/dg/` (with `slides/composables/useDg.ts`). Shared drawings: `IxGlyph`, `IxMap`, `RagPipe` in `slides/components/`. Chapter drawings: `slides/components/<chapter>/`. Don't use the `Ce*` components or the `ce` classes of the earlier deck.
- Old-layout chapters: `slides/introduction/patterns.md` documents the house drawing patterns as slides with inline SVG. Use it only as a picture of the style; new drawings are components.
- Styles: `slides/styles/introduction.css` holds the `.dg` drawing classes; `slides/style.css` is deck-wide. Nobody owns them: list the change you need in your report. Never change `slides/theme/` (the shared Dataminded theme).
- Images: `slides/public/images/<chapter>/`, referenced as `/images/<chapter>/...`.
- Scratch folder: `$CLAUDE_JOB_DIR/tmp/rework` when set, else `<repo>/.rework/` (in `.gitignore`).

## Page frontmatter

- `layout: default`, `outline: N`, `label:` set to the block's Section, single-quoted (this theme reads `label`, not `tag`), `clicks: N`, `notes:`, `diagram:`.
- No `<style>` blocks in a page.

## House rules

- Citation line (user decision 2026-11-17): `<p class="sm-src">Authors or organisation, short title, year</p>`, bottom left, on a slide with a sourced fact. Add `v-click="N"` when the fact appears at click N.
- The running example is the trip planner of `slides/RUNNING-EXAMPLE.md`; each chapter outline says what the agent already has.
