# Context engineering: Skills, extras

Slides that left the Skills flow (27 November 2026). One `## N.` card per slide. N is the slide's number in the chapter before the move: the page is `pages/NN-slug.md` with `outline: N`, and its speaker notes are `notes/NN-slug.md`. A separate extras file at the end of the deck imports these pages. The flow of the chapter is in `../outline.md`.

- "Four questions decide if it belongs in a skill" left Part 3 with the flowcharts of the other chapters. The other slides of Part 3 stay in the flow.
- "Agents needed a portable way to carry expertise" and "One provider's skills became an open standard" were removed on 27 November 2026: the history slide of the flow, "Skills began at Anthropic, now an open standard", replaces them.

## 18. Four questions
- **Title**: Four questions decide if it belongs in a skill
- **Section**: Extras (from When to use a skill, or not)
- **Beat**: solved
- **Headline**: Four questions decide if know-how belongs in a skill.
- **Visual**: words: four questions as a small decision flow, in Mario's form.

## 25. Deterministic where you can
- **Title**: A script gives the same count every run
- **Section**: Extras
- **Beat**: under the hood
- **Headline**: A step in words can come out different; as a script, it can't.
- **Visual**: contrast: the step "count the days since delivery" run three times in words (one run counts from the order date) and three times as `refund_facts.py` (the same answer). Weeks on the slide, rounded (about 2 weeks; about 5 weeks, past the limit); the exact days in the notes.
- **Sources**: Equipping agents for the real world with Agent Skills (Anthropic Engineering, 2025): https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills; verified in `research/B.md` (G4: "because code is deterministic"). Skill authoring best practices (Anthropic): https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices, "Prefer scripts for deterministic operations" and the low-freedom bullets, checked 23 November 2026. Values: order 4417 (placed 12 February 2026), delivered 3 March, today 18 March, from the exercise data (`exercises/data/`); the policy `broken-on-arrival` counts 30 days from delivery.
- **Open**: `[verify]` with the course model that a run in words can count from the order date. Until then the notes call the wrong run an illustration, not a measured result.

## 26. Progressive disclosure table
- **Title**: The provider's numbers for each level
- **Section**: Extras
- **Beat**: under the hood
- **Headline**: The provider's own table gives the size and timing of each level.
- **Visual**: evidence: the provider's table of the three levels, cropped to the table (`/images/skills/skill-levels.png`).
- **Sources**: The table image: Equipping agents for the real world with Agent Skills (Anthropic Engineering, 2025): https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills (image source recorded in commit af2a134; the article's text says the bundled context is "effectively unbounded", checked 23 November 2026; the table's asterisk has no footnote). Agent Skills overview (Anthropic): https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview; verified in `research/B.md` (G3).
