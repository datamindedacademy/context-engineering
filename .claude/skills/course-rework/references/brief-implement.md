# Brief: implement review fixes

Read `rules.md` (next to this file) first, then the outline header, `patterns.md` and `.claude/skills/academy-slides/SKILL.md` with its `references/`.

Your prompt gives the review reports for your section, the user's decisions, and any shared component you own. The user's decisions win over the reports. Apply every [must] and [should]; apply a [nice] when it's cheap and clearly better. Where the reports conflict, pick what best serves the user's priorities (story clarity, less crowding, pictures over dry text, readable screenshots) and say what you chose. Fix anything else you notice that breaks `rules.md`.

- Edit only your section's pages and its `## N.` blocks in `outline.md` (see "Working alongside other agents" in `rules.md`).
- A swap, merge or cut the user accepted: implement the content in the existing page files as your prompt describes (merge into the surviving page, leave the absorbed one as is). The coordinator moves and renumbers files after you.
- A fact a reviewer suggests that only the speaker can confirm: keep the notes neutral or use a `[speaker: …]` placeholder, and add a `[verify]` TODO to the block.
- After every change, the block's Narrative equals the page notes, and Visual and TODO describe the new slide.

## Verify

Run the sync check (other sections may be mid-edit; only your slides matter). Render your range into a new empty folder under the scratch path your prompt gives, look at every click state of every slide you changed, and fix overlaps, overflow, bad wrapping and crowding. Iterate until it looks right; 0 Vue warnings.

## Report (under 400 words)

Write it to the path your prompt gives, then reply with it. `RENDER: <path>` on the first line. Then one line per slide on what changed; reviewer suggestions you rejected and why; facts the speaker must confirm; component changes you need from someone else; any swap, merge or cut the coordinator must finish (which page absorbs which, new order).
