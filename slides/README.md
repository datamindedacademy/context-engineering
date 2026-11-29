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
| `slides.md` | Deck settings, cover, overview, and chapter order | | Shared |
| `parts/01-introduction.md` (chapter divider) and `introduction/` (one page per slide in `pages/`, described in `outline.md`) | Introduction | 1 | Ege |
| `parts/06-rag.md` | RAG | 1 | Ege |
| `parts/05-mcp.md` | MCP | 1 | Mario |
| `parts/04-recap.md` | Recap of day 1 | 2 | TBD |
| `parts/02-skills.md` | Skills | 2 | Ege |
| `parts/03-subagents.md` | Subagents | 2 | Mario |
| `parts/07-wrap-up.md` | Wrap-up: how the agent reaches each system | 2 | Mario |

The Introduction keeps its outline and its slides in sync: after a change, run `python3 -I .claude/skills/course-rework/scripts/check_sync.py slides/introduction` from the repository root. `introduction/parked/` holds slides that left the Introduction and belong to the MCP and Subagents chapters. The `course-rework` skill in `.claude/skills/` is the method used for the rework.

Rules for parallel work:

- Edit `slides.md` only to change the opening, the global settings, or the chapter order.
- Put images in `public/images/<chapter>/` and refer to them as `/images/<chapter>/...`.
- Put styles for one chapter in a `<style>` block in that chapter file.
- `style.css` holds deck-wide styles. Agree on changes to it before you make them.
- Do not change `theme/`. It is the shared Dataminded theme from [playground-agentic-slides](https://github.com/datamindedbe/playground-agentic-slides).

## Runtime

The deck uses Slidev 52.19.1. Use Node.js 20.12 or later and the locked dependencies.
Floating Vue is pinned to 5.2.2 because 5.4.0 breaks the Twoslash integration.
