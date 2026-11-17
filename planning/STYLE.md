# Slide style for the Context Engineering course

These are the conventions we settled on while building the Subagents chapter (`slides/parts/03-subagents.md`). They add to the Dataminded skills and don't repeat them:

- **`dataminded-deck`:** talk structure, voice, review checklist, theme layouts and components.
- **`dataminded-writing`:** prose rules.
- **`dataminded-brand`:** colours and fonts.

Read those first. This file only covers what is specific to this course.

## Story

- **One running example per chapter.** Pick one concrete scenario the audience recognises and carry it through every slide that can use it. In Subagents that is "What broke last night?" with three failed pipelines and one shared root cause. Reuse it for counter-examples too. "Triage as a workflow" teaches the alternative using the same story.
- **Problem before concept, concept before mechanism.** The arc is:
  1. the problem, shown visually
  2. the concept that fixes it, named
  3. how it works
  4. how to design it
  5. the wider category it belongs to
  6. when not to use it
  7. one takeaway

  Aim for about 30 minutes of talking and leave 30 for the exercise.
- **Name every key concept on a slide the first time it appears.** Showing the idea isn't enough: put the term on the slide ("**Context isolation**: …"), then refer back to it by name in later notes.
- **Place the topic in its family.** Introduce the broader category it belongs to (subagents are one kind of multi-agent system) and the main alternative (workflow vs agent). The audience will meet those terms elsewhere, so give them the map.
- **No "map" slides that promise N points.** A slide listing four consequences sets up a contract the later slides keep unevenly. Introduce each point when you reach it.
- **Don't let a slide claim more than its evidence.** When a study is shown, say in the notes what it measured and what it didn't. The Google study tested agents splitting a chain of dependent steps. It did not show that subagents are useless for sequential work.
- **Keep independent questions apart.** A 2×2 that mixes two unrelated axes ("parallel or sequential" with "workflow or agent") confuses more than it helps. Give each question its own slide.
- **Each chapter is self-contained.** Don't assume the learner took another Dataminded course (Agentic AI Foundations, Agents in Production) or will take one later. Teach the basics of the chapter's topic in the chapter, and cover its risks there too. You may borrow drawings, numbers and ideas from those decks with credit in the notes, but no slide may depend on having seen them. References to other chapters of *this* course are fine.
- **Split long chapters into parts.** When a chapter has more than about 30 minutes of talking, split it into parts, one per learning goal. Give each part a `section` divider with `class: course-divider` and the index "<Chapter> · Part n of N". Each part ends on a concrete tip, not a slogan.
- **Order slides by topic.** Keep examples next to the concept they illustrate. A general use case (heavy inputs) belongs with the general mechanism, not after the judgement section.

## Writing on slides

- **No meta-commentary captions.** Lines like "A template, not a library" or "Illustrative proportions" explain the slide instead of adding to it. Cut them.
- **A bottom line must be a concrete tip.** For example, "Send the path to the original. A summary can hide the cause." If it only restates the slide, cut it.
- **Show the question the slide answers.** A caption like "Where the answers live" only works when the question is on the slide too. Start from the question, then show its parts.
- **Arrows mean order.** Use arrows, or a left-to-right build, only for steps that happen in sequence. Parts of one answer or parallel options go in a table or a list.
- **Every click moves the whole slide.** When clicks highlight code lines or diagram parts, any panel or caption that explains them reveals in step with the highlighted part.
- **Short labels in diagrams and cards.** Card rows are one word (Task, Input, Limits, Return). Diagram boxes are two or three words ("diagnose the log").
- **Titles fit on one line.** If a title wraps, shorten it rather than shrinking the font.
- **Pseudo-code is plain-English, not a real language.**
  - At most about 8 lines.
  - No inline comments or arrows.
  - No configuration mixed into the logic.
  - Highlight lines with clicks (`{all|1-2|3-6|7-8}`) and explain them in the notes.

  Real Python reads as "this is the implementation"; pseudo-code reads as a template.
- **Real artefacts over invented ones.** When showing a file or configuration, use a real one from Dataminded material, trimmed with `...` (for example the DEME `dbt-reviewer` agent file).

## Sources, credit and confidentiality

- **Reuse Dataminded material first.** Check the Knowledge Hub, earlier workshops (DEME, Agent Skills workshop), TechEx sessions and colleagues' decks before making new content.
- **Credit colleagues in the speaker notes, not on the slide.** For example: "From the DEME workshop, exercise 2 (Ege, Jan)". No "Adapted from…" lines on slides.
- **No client names, anywhere.** That includes the speaker notes. Rewrite client examples generically (an internal document assistant with a vision subagent), and remove internal session references that point to the client.
- **External figures and numbers get a source line on the slide,** with a link. Crop figures with CSS rather than editing the image.

## Speaker notes

Every content slide has notes in this shape:

1. **A time estimate first:** `~2 min.` The estimates should add up to the chapter's talking time.
2. **What to say, with `[click]` markers** that match the slide's `v-click` steps one-to-one.
3. **Links for every source, and credit for reused material.**
4. **A `Bridge:` line** when the move to the next slide isn't obvious. For example: "Bridge: four agents now work on one task. That has a name."

The section divider's notes hold the owner, the duration, the story in four steps and the running example. A demo is a `statement` slide whose notes list the steps to show, plus one question for the room.

## Visual vocabulary

### Diagram types

Pick one diagram type per concept and reuse it, so the audience learns it once:

| Diagram | Used for | Built from |
|---|---|---|
| **Context-window bar** | What sits in an agent's context | A flex row of segments: system, task, inputs, result, free space. Same colours every time. |
| **Timeline with branches** | A main thread and the work that leaves it | A solid line for the main agent's steps, dashed branches down to the boxes of the work handed off. |
| **Flow diagram** | Fan-out and synthesis | Main agent → workers → main agent, with labelled edges ("brief", "verdict"). |
| **Topology row** | Families of systems | Small node-and-edge sketches side by side, with labels underneath. |

### Visual meaning

- **Solid is the main thread; dashed is outside or temporary.** Dashed borders mark context that stays behind, isolated zones and branches.
- **Highlighting the subject.** The option the chapter is about gets a violet border, a `#f5f3fc` fill and a violet heading. Alternatives stay grey-bordered.
- **Coral, once per chapter.** It marks the problem (the pointer at "answer written at the end of a nearly full window"). It's a deliberate exception to the "secondary colours for charts only" rule, so use it sparingly.
- **Builds follow the speaker.** Diagrams reveal with `v-click` in the order the notes talk through them, and the last click often reveals the insight ("2 of 3 failures share one cause").

### Colours

The chapter-level greys and tints on top of the brand palette:

| Colour | Role |
|---|---|
| `#080635` | Main agent, system segment, dark nodes |
| `#543edc` | Task segment, accents, highlighted option, connecting lines |
| `#b3a7f2` | Results / verdicts, dashed zones |
| `#cacdf9` | Instructions loaded into the context: SKILL.md, tool definitions |
| `#d9d6e8` | Raw inputs (logs), neutral borders |
| `#eeedf3` | Chips for content that is out of scope or left behind |
| `#f5f3fc` | Highlight fill |
| `#686276` | Labels, captions, source lines |
| `#4a4560` | Secondary body text |
| `#9a95ab` | Neutral edges in diagrams |

## Slidev implementation

- **Per-chapter class prefix** in each slide's `<style>` block (`sa-` for subagents) to avoid collisions. Don't touch `theme/` or `style.css`.
- **Self-drawn inline SVG** for diagrams:
  - `viewBox` width 868, scaled with `width: 100%`
  - DM Sans text with `text-anchor: middle`
  - a unique `<marker>` id per slide
  - `v-for` and `v-click` work inside the SVG
- **Source line** sits absolutely positioned at the bottom left (`bottom: 52px; left: 56px`), 12px, with an underlined violet link.
- **Readable sizes.**
  - Body 17–22px.
  - Diagram labels at least 13px.
  - Code 14–20px. Reduce the code size or shorten the line before letting it clip.
- **Grid children holding code need `min-width: 0`,** or the code block overflows.
- **Check every changed slide, in every click state:**

  ```bash
  npx slidev export slides.md --format png --with-clicks --range 8,9,19 --output <scratch dir>
  ```

  Chapter slides start after the cover, the overview and the earlier chapters, so check the range before exporting.
