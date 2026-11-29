# Context Engineering slides

The slides of the course, as a [Slidev](https://sli.dev) deck: Markdown files that
Slidev turns into a presentation in your browser.

## Open the slides

You need [Node.js](https://nodejs.org) 20.12 or later.

```sh
cd slides
npm ci
npm run dev
```

Then open http://localhost:3030. In a codespace, VS Code offers to open the forwarded
port for you.

| Key | What it does |
| --- | --- |
| Arrow keys, or space | The next or the previous step |
| `o` | An overview of all slides |
| `g` | Go to a slide by its number |
| `f` | Full screen |

For the presenter view, with the speaker notes, open http://localhost:3030/presenter.

## Save the slides as a PDF

```sh
npm run export -- --output context-engineering.pdf
```

The first time, the export needs a browser. If it asks for one, run
`npx playwright install chromium` and export again.

## Where the slides are

`slides.md` holds the cover and the order of the chapters. Each chapter is one file in
`parts/`:

| Chapter | File |
| --- | --- |
| Introduction | `parts/01-introduction.md` |
| Workshop setup | `parts/07-workshop-setup.md` |
| RAG | `parts/06-rag.md` |
| MCP | `parts/05-mcp.md` |
| Recap of day 1 | `parts/04-recap.md` |
| Skills | `parts/02-skills.md` |
| Subagents | `parts/03-subagents.md` |
| Conclusions | `parts/08-conclusions.md` |
| Extras, at the end of the deck | `parts/09-extras.md` |

The Introduction, RAG and Skills chapters keep one file per slide, in `introduction/pages/`,
`rag/pages/` and `skills/pages/`. The speaker notes of those slides are in the `notes/`
folder next to them.
