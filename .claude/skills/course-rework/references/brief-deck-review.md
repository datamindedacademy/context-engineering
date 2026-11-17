# Brief: whole-deck review

Read `rules.md` (next to this file) and the outline header. Every section has already been through its own review and fixes. Your job is what no section review could see: whether the slides read as one deck. The full-deck render is in the folder your prompt gives (`NNN-MM.png`, NNN = outline number when the whole deck was rendered in one go). The notes are the `<!-- -->` block at the end of each `pages/NN-*.md`. Don't edit any repo file.

## Focus: consistency

Look at the last click state of every slide, plus earlier states where needed.

- Colour meaning across the deck, coral and violet especially. Dimming only with `dg-dim`.
- Recurring pictures (the anchor, the running example's stages, the remember slides, any strip or diagram that comes back): same geometry, labels and order in every copy. List each picture that appears twice and check the copies match.
- The running example's pills: only on slides that show what the team really did or a hypothetical stage.
- Names: any product, vendor or organisation name visible outside an evidence card.
- Header and footer, title size and wrapping, label style, text size, arrow styles.

## Focus: flow

Look at every click state of the slides in your range, in order, reading the notes as you go.

- The seams between sections: does each section's last slide lead into the next? Is a term used in one section before another explains it, or used with two meanings?
- Repetition across sections, unless it's a deliberate callback.
- The story: each section's goal and trade-off, the beats, the anchor at every transition, the callbacks your prompt lists. Any stretch that reads like a dry list.
- At each click, what appears matches the `[click]` sentence; nothing shows before it's said.
- Notes that say slide numbers.

## Report

At most 10 issues, ranked by how much they hurt the deck: slides and click states, what is wrong, a concrete fix, marked **mechanical** (one value or class to change across slides) or **redesign** (the section needs another implement round). Then up to 10 minor items, one line each. Titles and order are the outline's: flag a change as a proposal. Write the report to the path your prompt gives, then reply with it.
