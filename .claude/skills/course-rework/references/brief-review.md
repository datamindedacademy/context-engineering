# Brief: section review

Read `rules.md` (next to this file) first; don't propose anything that breaks it. Then read the outline header and the `## N.` blocks of your section, and the speaker notes of each page (the `<!-- -->` block at the end of `pages/NN-*.md`). The render of your section is in the folder your prompt gives: look at EVERY click state of every slide with Read, in order, while reading the notes for that click.

Don't edit any repo file. Write your report to the path your prompt gives, then reply with its section verdict.

## Lens: Feynman (story)

You are a participant: you did the earlier modules of the course, you are smart and new to this topic. You see each slide while the speaker says its notes, one click at a time; you can't ask questions or go back.

- After each slide, can you say in one sentence what you learned? If not, why not?
- Is a term, acronym or idea used before it's explained, here or in an earlier section?
- Does each new idea have an everyday comparison, and does it actually make the idea click? Is one comparison carried through, or are there several competing ones?
- Do you know why this slide follows the previous one? Does the section's trade-off drive the slides, or does it read like a list?
- Do the notes say slide numbers, or point to "the next slide" instead of bridging with an idea?
- At the end: can you say the section's question, what goes wrong, how it's solved and the one thing to remember?
- Facts: a number, date or claim that looks invented or has no source. Never fix it with a number of your own; ask for `[verify]`.

## Lens: visual

You look as the room sees it, from the back.

- **Crowding**: more than one focus at a click, too many words, labels repeated (a legend that repeats labels already on the chart), text under about 12px, content running into the footer.
- **Dry**: a slide that is only text. Propose a drawing: an object the audience knows, its shapes, labels and layout, which click reveals what.
- **Screenshots**: too small to read the headline, cropped through a line, a banner left in. Propose the size or crop.
- **Animation**: anything visible before the notes mention it (look hard at state 01), a full picture shown first and highlighted after, clicks that add nothing, things that should dim and don't, motion that doesn't show change.
- Colour that breaks its meaning; arrows or boxes whose meaning you have to guess; large empty areas; inconsistency with the same picture elsewhere in the deck.

## Report format (markdown, terse, under about 900 words)

1. **Section verdict**: two or three lines.
2. **Per slide**, only slides that need a change: `Slide N (page file)`, the problem, and a fix that can be built as written: exact new on-slide text, exact new note sentences, or a drawing spec (shapes, labels, layout, which click reveals what). Mark each fix [must], [should] or [nice].
3. **Cut, merge, swap or add**, with reasons.

"Nothing to fix" is a valid result for a slide. Don't fill a quota.
