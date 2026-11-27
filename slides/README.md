# Context Engineering slides

A [Slidev](https://sli.dev) deck for the Context Engineering course.

## Preview and export

```sh
cd slides
npm ci
npm run dev
```

Open http://localhost:3030. Use the arrow keys to navigate, `o` for the overview, and `p` for presenter mode.

```sh
npm run build
npm run export -- --output context-engineering.pdf
```

## Editable files

The deck uses [Slidev imports](https://sli.dev/features/importing-slides). Each chapter has its own file. Edit only the file for the chapter you own:

| File | Chapter | Day | Owner |
| --- | --- | --- | --- |
| `slides.md` | Deck settings, cover, and chapter order | | Shared |
| `frame/` (one page per slide in `pages/`, described in `outline.md`) | The slides around the chapters: your trainers, workshop setup, Agno, conclusions | 1, 2 | Shared |
| `parts/01-introduction.md` (course overview and chapter divider) and `introduction/` (one page per slide in `pages/`, described in `outline.md`) | Introduction | 1 | Ege |
| `parts/07-workshop-setup.md` (its divider, then the workshop setup and Agno slides imported from `frame/`) | Workshop setup | 1 | Shared |
| `parts/06-rag.md` (chapter divider) and `rag/` (one page per slide in `pages/`, described in `outline.md`) | RAG | 1 | Ege |
| `parts/05-mcp.md` | MCP | 1 | Mario |
| `parts/04-recap.md` (imports the "What to remember" slides of day 1: Introduction, RAG, MCP) | Recap of day 1 | 2 | Ege and Mario |
| `parts/02-skills.md` (chapter divider) and `skills/` (one page per slide in `pages/`, described in `outline.md`) | Skills | 2 | Ege |
| `parts/03-subagents.md` | Subagents | 2 | Mario |
| `parts/08-conclusions.md` (imports the two conclusion slides from `frame/`) | Conclusions | 2 | Shared |
| `parts/09-extras.md` (imports the extras of the chapters) | Extras, at the end of the deck | | Shared |

Slides that left a chapter's flow are in `<chapter>/extras/` and are imported by `parts/09-extras.md`.

The Introduction, RAG and Skills keep their outline and their slides in sync: after a change, run `python3 -I .claude/skills/course-rework/scripts/check_sync.py slides/<chapter>` from the repository root, with `<chapter>` one of `introduction`, `rag` or `skills`. The check does not cover `frame/` and the `extras/` folders, which have no `slides.md`. The `course-rework` skill in `.claude/skills/` is the method used for the rework. `COMPONENTS.md` lists the drawing components in `components/`.

Rules for parallel work:

- Edit `slides.md` only to change the opening, the global settings, or the chapter order.
- Put images in `public/images/<chapter>/` and refer to them as `/images/<chapter>/...`.
- Put styles for one chapter in a `<style>` block in that chapter file.
- `style.css` holds deck-wide styles. Agree on changes to it before you make them.
- Do not change `theme/`. It is the shared Dataminded theme from [playground-agentic-slides](https://github.com/datamindedbe/playground-agentic-slides).

## Runtime

The deck uses Slidev 52.19.1. Use Node.js 20.12 or later and the locked dependencies.
Floating Vue is pinned to 5.2.2 because 5.4.0 breaks the Twoslash integration.
