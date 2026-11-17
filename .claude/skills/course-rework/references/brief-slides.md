# Brief: write slides

You build the slides of one section. Other agents build the other sections at the same time, so consistency comes only from following `rules.md` (next to this file) and the repo's own files exactly.

## Read first

- `outline.md`: the header and the `## N.` blocks of your slides. Title, Narrative and Visual are the spec: the narrative is what the speaker says, the slide supports it.
- `patterns.md` and the components it documents. Copy their markup.
- `.claude/skills/academy-slides/SKILL.md` and its `references/` (component tour, voice).
- The research file for your section, if your prompt names one: confirmed facts and screenshots to use.

A page may already exist at your slide's path from an earlier round. Treat it as a parts bin: reuse geometry and markup that still fit, but build from the outline. A page that only says `TODO: new slide` is a placeholder.

## Build

- One file per slide at the path `slides.md` gives for its `outline:` number. Frontmatter: `layout`, `outline: N`, `tag:` set to the outline's Section (single-quoted), `clicks:` when clicks are driven by `$clicks`. The `# ` heading is the outline's Title, word for word.
- The notes (`<!-- -->`) are the Narrative, word for word, with `[click]` at the start of the sentence that goes with each click. The number of `[click]` markers equals the number of clicks.
- The Visual tells you what appears and in which order. If it is only text, or more than the word budget, draw it or simplify it and report the change. Never add a box, number or claim that isn't in the outline.
- Source-deck slides referenced in the Visual are rebuilt in the house style: geometry and numbers from the image, every label from the outline, no logos.
- Real screenshots only from `public/` and only where the Visual names one, through the evidence-card component, as large as the slide allows.

## Check

Render your range into a new empty folder under the scratch path your prompt gives, and look at every PNG. Check click state 01 of every slide against "things appear when they are said" first. Fix overflow, overlaps, crowding, small text and clicks in the wrong order, and render again until it's right. Run the sync check; only your slides matter.

## Report (under 400 words)

The render folder of your last render on the first line, as `RENDER: <path>`. Then the files you wrote, every place you departed from the outline's Visual and why, and anything you couldn't do (a missing image, a component that doesn't do what you needed).
