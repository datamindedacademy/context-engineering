# Art direction: Introduction, Skills, RAG

Scope: `parts/01-introduction.md`, `parts/02-skills.md`, `parts/06-rag.md`, `components/Ce*.vue`, `styles/index.css`.
The shared theme (`theme/`) does not change. All rules apply to slides with `class: ce` (add it to statement slides too).
Canvas 980 × 551 px. Content zone: x 56 to 924 (868 px wide), from the title rule to 64 px above the bottom.

## 1. Principles

1. One idea, one visual, one accent per slide.
2. Same archetype = same layout, sizes and positions. A new look signals a new kind of moment, never decoration.
3. One colour = one meaning, deck-wide. A label, glyph or marker always carries the meaning too.
4. Everything the audience must read is ≥ 18.4 px and ≥ 4.5:1 contrast. Never dim text with opacity.
5. Two anchor diagrams, one grammar: labels in place, the active part in accent.

## 2. Colour tokens

Define on `.slidev-layout.ce` in `styles/index.css`. Slides and components use `var(--ce-…)` only: no other hex values.

### 2.1 Base

| Token | Hex | Meaning / use | Contrast |
|---|---|---|---|
| `--ce-ink` | #080635 | Text, box strokes, flow arrows, numbered markers | 19.3 on white, 17.3 on surface |
| `--ce-muted` | #5f5b78 | Secondary text, inactive labels, notes, arrow and lane labels | 6.5 white, 5.8 surface, 5.0 dim |
| `--ce-line-off` | #8a86a3 | Inactive box strokes, non-flow relation lines (graphics only, never text) | 3.5 on white |
| `--ce-rule` | #dcdae6 | Table hairlines only. Never carries meaning | decorative |
| `--ce-bg` | #ffffff | Slide and box fill | |
| `--ce-surface` | #f2f2f4 | Code blocks, contrast panels, ask box, check questions, agent chat bubble | |
| `--ce-accent` | #543edc | "Look here / active". One element or one active group per slide | 6.8 on white; white on it 6.8 |
| `--ce-accent-tint` | #e9edff | Background of the one highlighted table row | ink on it 17+ |

Accent is allowed only as: active diagram box fill · highlighted bar segment (label + underline bar) · highlighted table row · preferred contrast panel (3 px top border) · the key big number · the key fact underline in CeChunker · the query arrow in CeEmbeddingMap.
Accent is banned for: kickers, table headers, list markers, outcome counters, inline code, links, lane labels, chat bubbles, check answers, words inside titles (`.dm-accent`).

### 2.2 Content kinds (what sits in a context window)

Use only where that kind of content is drawn (bar segments, chunk objects). Never for status or emphasis. None equals the accent.

| Token | Hex | Kind | Includes | Label text | Contrast |
|---|---|---|---|---|---|
| `--ce-kind-instructions` | #080635 | Instructions | System prompt, CLAUDE.md | white | 19.3 |
| `--ce-kind-tools` | #cacdf9 | Tools | Tool and MCP definitions | ink | 12.5 |
| `--ce-kind-skills` | #ba3ddb | Skills | Skill descriptions, loaded SKILL.md | white, 700, ≥ 20 px | 4.4 (large bold, ≥ 3) |
| `--ce-kind-user` | #fc6b51 | Your request | User messages | ink | 6.8 |
| `--ce-kind-results` | #ffd55b | Tool results | File reads, command output | ink | 13.7 |
| `--ce-kind-chunks` | #8fdb3d | Retrieved chunks | RAG chunks in the window | ink | 11.4 |
| `--ce-kind-chunks-tint` | #e6f6d3 | Chunk (not yet retrieved) | Chunk backgrounds in CeChunker | ink | 17.0 |
| `--ce-kind-history` | #c9c6d6 | Conversation | Earlier turns | ink | 11.5 |
| `--ce-kind-free` | white + 135° stripes of #f2f2f4, 8 px | Free | Unused tokens | muted | 6.5 |
| `--ce-kind-dim` | #e4e2ee | Any kind, while another segment is highlighted | | muted | 5.0 |

Not colour-only: every segment has a text label in place (§5.2); free space is also a pattern.
Green means "retrieved chunk" only. Yellow means "tool result" only. Coral means "your request" only.

### 2.3 States

No state colours: green is not "good", coral is not "bad". Works / fails = "✓ Strong" / "✗ Weak" (glyph + word, ink) in the panel kicker. Active = accent (§5.1). Inactive = `--ce-line-off` strokes + `--ce-muted` text, never opacity. Where it breaks = numbered marker (§5.1).

## 3. Type scale (px on the 980 canvas; px = pt × 980 / 960)

| Role | px | Weight | Colour | Use |
|---|---|---|---|---|
| Title | 32 | 700 El Messiri | ink | h1 on default layout; ≤ 2 lines, ≤ 85 characters |
| Prediction question | 40 | 700 El Messiri | white | h1 on statement layout; ≤ 2 lines |
| Big number | 56 | 700 El Messiri | ink; key one accent | ≤ 3 per slide |
| Lead | 26 | 500 | ink | One takeaway line per slide |
| Body | 24.5 | 400 | ink | p, li, ask box, check questions, outcomes, brief values |
| Compact | 22 | 400 | ink | Table cells, panel text, chat, callout text, big-number captions |
| Label | 20 | 600 (bar labels 700) | ink or muted | Diagram box text, table header, panel kicker, code label, bar labels, chat speaker |
| Note | 18.4 | 400 (markers 700) | muted | Footnote row, top-right kicker, arrow and lane labels, check reasons, marker numbers |
| Source | 16 | 400 | muted | Only author, title, year, URL in the footnote row (bibliographic) |
| Code | 20 / 1.4 | mono | token colours | Code blocks; inline code 0.9 em of its line |

- Nothing below 18.4 px, except Source and the theme page number.
- No uppercase, no letter-spacing, no underlined body text. Sentence case for every label, header, button.
- SVG sizes are rendered px (§5.1), not viewBox units.

## 4. Slide archetypes (closed list)

Every `.ce` slide is exactly one of A1 to A8. Theme `section` dividers are chrome and out of scope.

| # | Archetype | Use when | Layout | Allowed elements (max) | Kicker |
|---|---|---|---|---|---|
| A1 | Hook case | First content slide of a chapter | default | One case: ≤ 2 stacked window bars, or chat ≤ 4 messages + ≤ 1 evidence panel · ≤ 1 ask (counts toward the chapter's two questions) · "Illustrative" footnote | chapter name |
| A2 | Promise / close | Second and last slide of a chapter | default | Lead line · outcome list ≤ 4 (same items, same order in both) · close adds one "Next:" line | chapter name |
| A3 | Concept + one visual | Explain one idea | default | Exactly one of: picture, diagram, interactive, table ≤ 4 × 4, code ≤ 12 lines, ≤ 3 big numbers, list ≤ 4 · ≤ 1 lead · ≤ 1 ask | part |
| A4 | Anchor step | Show the map; open each part seam; step through the map | default | One anchor (CeContextWindow or CeRagPipeline, or 2 stacked bars at the same capacity), top of content zone · ≤ 4 numbered callouts or ≤ 1 lead · ≤ 4 clicks | part |
| A5 | Two-way contrast | Two cases side by side | default | 2 equal panels, same structure: kicker, ≤ 2 lines or 1 code block ≤ 6 lines, ≤ 1 note · ≤ 1 shared lead below | part |
| A6 | Prediction question | Right before a key reveal | statement (dark) | The question h1 only. The answer is the next slide (A3 or A4) | none |
| A7 | Retrieval check | End of a part, before an exercise | default | ≤ 4 rows: question → answer (one click each) + reason. No accent | "Retrieval check" |
| A8 | Exercise brief | Hands-on block; stays up during the work | default (light) | Brief table, 2 columns × ≤ 4 rows: Goal, Steps (≤ 4), Done when, Where. No image | "Exercise · NN min" |

- A6 is the only dark slide in these chapters. A8 is light, with a time kicker and a table. They never look alike.
- A3 variant "Live demo" differs by kicker only (the screenshot is the fallback picture).
- No appendix. A picture that is worth showing goes on the main slide (§6). A picture that is not worth showing is left out.
- A slide that needs two visuals (for example a bar and a table) becomes two slides. A visual that replaces another one on a click also becomes two slides.
- Banned everywhere: cards outside A5, 3+ column card grids, file trees, chat outside A1, two code blocks outside A5, pills and tags, remote legends, inline `style=` for size, colour or grid.

```
Frame (default layout)                                          kicker 18.4 ┐
 Title: one sentence claim, 32 px, ≤ 2 lines
 ───────────────────────────────────────────────────────────── (theme rule)
 content zone, 868 px wide
 [? ask box, optional, bottom edge 64 px above slide bottom]
 footnote row: Illustrative / Source, 56 px left, 22 px bottom        7 ◆

A1 Hook case          A2 Promise / close     A3 Concept + visual    A4 Anchor step
 [bar 10:00     ]      After this chapter…    [  one visual   ]      [anchor, 1 active]
 [bar 16:00     ]      01 ────────            lead line              ① text  ② text
 [? ask         ]      02 ────────                                   ③ text  ④ text
 Illustrative: …       03 ──── Next: X        Source: …

A5 Two-way contrast   A6 Prediction (dark)   A7 Retrieval check     A8 Exercise brief
 ┌✗ Weak──┐┌✓ Strong┐  ░░░░░░░░░░░░░░░░░░    [question 1] → answer  Goal      │ …
 │        ││▔accent │  ░  The question?  ░    [question 2] → answer  Steps     │ 1 … 2 … 3
 └────────┘└────────┘  ░░░░░░░░░░░░░░░░░░    [question 3] → answer  Done when │ …
 lead line                                    reason under each      Where     │ path
```

## 5. Diagram grammar

### 5.1 Shared by every diagram

| Property | Rule |
|---|---|
| Units | SVG `viewBox` width = rendered width in px (868 full width). 1 unit = 1 px, so sizes below are real |
| Box | `rect`, rx 6, stroke 2 px ink, fill white, height 52, label 20 px / 600 centred, ≥ 10 px side padding, 1 line, ≤ 12 characters |
| Optional box | Same box, `stroke-dasharray: 6 4` |
| Group / lane | No enclosing box. Lane label 18.4 px / 600 muted, above the row, left-aligned with its first box |
| Flow arrow | 2 px ink, straight or one right-angle bend, never curved; filled triangle head 10 × 10; 4 px gap at the target |
| Relation (not flow) | 2 px `--ce-line-off`, dashed 5 5, no head, label required ("same model") |
| Arrow label | 18.4 px muted, ≤ 3 words, beside the line midpoint (above if horizontal, right if vertical), white halo |
| Idle | Nothing active: all boxes default |
| Active | Fill and stroke accent, label white 700. One active group per slide |
| Inactive | Stroke `--ce-line-off`, fill white, label muted; its arrows `--ce-line-off`. Never opacity |
| Numbered marker | Circle Ø 28, fill ink, number white 18.4 px / 700, centred on the box's top-right corner. The callout text starts with the same marker. Numbers follow reading order, ≤ 4 |
| Labels | Next to the element they name. No legend, no colour key |
| Colours | Ink, muted, line-off, white, accent (active only). Kind colours only for objects that are that content kind |
| Motion | Fill and stroke transition ≤ 0.3 s; none under `prefers-reduced-motion` |

### 5.2 Context window bar (CeContextWindow)

| Part | Rule |
|---|---|
| Width | Full content width (868 px). Never side by side. To compare, stack ≤ 2 bars at the same capacity |
| Header row | Left: bar title 20 px / 600 ink ("16:00, same session"). Right: "174k of 200k tokens · 87% full", 20 px muted |
| Bar | Height 48 for one-line labels; 68 for the budget preset (seven segments, two-line labels). 2 px ink border, rx 6; segments split by 2 px white; 2 px ink line at the used / free boundary; free space striped |
| Segments | ≤ 7 labelled segments per bar (the budget preset has 7). Merge items of one kind ("File reads" + "Command output" → "Tool results 58k") unless the slide is about one item |
| Label text | Item name + tokens ("CLAUDE.md 1.5k"), 20 px / 700. The name makes the kind obvious; else use the kind word from §2.2 |
| Label in place | Inside the segment, 8 px from its left edge, if segment width ≥ label width + 16 px |
| Label outside | Below the bar in a callout row, left edge at the segment start, 1.5 px ink leader from the segment's bottom centre. On a collision, use a second row (max 2 rows) |
| Highlight | Highlighted segment keeps its kind colour, label in accent, 4 px accent bar under the segment. All other segments switch to `--ce-kind-dim` with muted labels |
| Build | Each click adds one segment with its label. No other change |
| Notes | No `note` inside the component. Use the footnote row |

### 5.3 RAG pipeline (CeRagPipeline)

- Same box, arrow, active, inactive and marker rules as §5.1. The pipeline and the window bar share ink, line-off, accent and the marker.
- Grid: 7 columns on 868 px. Row 1 (Index): Docs, Parse, Chunk, Embed, Store in columns 1 to 5 ("Docs": "Documents" does not fit the box). Parse and Rerank are shown only on slides that talk about them. Row 2 (Query): Question, Embed, Search, Rerank, Generate in columns 3 to 7, so both Embed boxes and Store / Search align vertically.
- Lane labels above each row, muted: "Index · once, when documents change", "Query · on every question". Not accent.
- Rerank is the optional box (dashed). "same model" is a relation line. "nearest chunks" and "answer + sources" are arrow labels.
- Drop-out points are numbered markers 1 to 4 (ink), not coral. The four callouts below use the same markers.
- Fixed geometry, about 200 px high. Remove the `height` prop.
- At each part seam (Index, Retrieve, Debug), open with an A4 slide that shows the pipeline with that part's boxes active.

### 5.4 Interactive components

- CeChunker: chunks alternate `--ce-kind-chunks-tint` and `--ce-surface`; 3 px ink bar and chunk number (18.4 px / 700) at each chunk start; overlap striped; the key fact bold with a 3 px accent underline (the slide's one accent); status "✓ Key fact intact in chunk 3" / "✗ Key fact split over chunks 2 and 3", ink on surface.
- CeEmbeddingMap: query arrow accent (the one accent); top-k chunks ink, the rest line-off with muted labels; all labels ≥ 18.4 px rendered (cut to ≤ 6 chunks if labels collide); selected button ink fill with white text; side headings 20 px / 600 muted, sentence case.

## 6. Pictures (third-party figures and screenshots)

A picture from a paper, an official post or documentation is preferred over a house diagram that makes the same point. Redraw only when no picture exists, or when the picture cannot be made legible.

| Rule | Detail |
|---|---|
| Choose | The picture must prove the slide title. Prefer the original figure of the cited source |
| Crop | Crop the file to the panel that makes the point (one chart of a multi-panel figure, one row of a table). Note "cropped" in `SOURCES.json`. Never use CSS zoom |
| Size | As large as the content zone allows: full width (868 px) or full height (370 px with a one-line title, 333 px with two lines). A picture slide has at most a one-line lead besides the picture |
| Legibility | The labels the speaker refers to are ≥ 14 px at displayed size. If they are smaller after cropping and full size, redraw in house grammar (footnote "Redrawn after Author (Year)"), using only values printed in the source |
| Count | One picture per slide. No picture next to a table or code |
| Frame | No border, no shadow |
| Caption | None under the image. Footnote row: "Source: Author, Title (Year)" at 16 px muted, link underlined. Alt text required |
| Emphasis | The house accent may mark the point the speaker discusses: one accent outline or arrow over the picture |

## 7. Text conventions

| Item | Rule |
|---|---|
| Title | One full sentence that states a claim. Sentence case, ≤ 2 lines, ≤ 85 characters, no final period. Questions only on A6 and A7 |
| Banned prefixes | "Demo:", "Quiz:", "Exercise:", "Predict:", "Appendix:". The kicker names the activity |
| Kicker | Theme `label` (top-right), restyled to 18.4 px muted. ≤ 24 characters. Text from the table below |
| Illustrative | Footnote row starts with **Illustrative:** (600 ink), then one short clause in muted, 18.4 px. Required on every invented case, number or position. No pill, no caps |
| Question to the room | `.ce-ask` only. One per slide, pinned at the bottom of the content zone, one sentence ending in "?". Not on A6 or A7 (the slide is the question). No questions to the room: the deck has no asks, A6 or A7 slides (author decision, 17 November). Rhetorical questions go to the speaker notes |
| Emphasis | Bold ink. No colour, no italics for emphasis |
| Lists | ≤ 4 items, ≤ 2 lines each |
| Terms | One word per concept, as defined on the terms slides |

Kicker texts: chapter name ("Introduction", "Skills", "RAG") on A1 and A2 · parts, in outline order:
- Introduction: "Intro · The window", "Intro · The evidence", "Intro · Four moves", "Intro · The fixed part", "Intro · The growing part", "Intro · In production", "Intro · In practice", "Intro · The course map"
- Skills: "Skills · The problem", "Skills · Loading", "Skills · Comparisons", "Skills · Scripts", "Skills · Writing", "Skills · In Claude Code", "Skills · In practice", "Skills · Sharing, trust"
- RAG: "RAG · The problem", "RAG · Embeddings", "RAG · Chunking", "RAG · Storage and search", "RAG · Generation", "RAG · Retrieval quality", "RAG · Images and docs", "RAG · Data poisoning", "RAG · Agentic retrieval", "RAG · Course close"
- Recap after the last part: "Intro · Recap", "Skills · Recap", "RAG · Recap"
- Activities: "Retrieval check", "Exercise · NN min", "Exercise · debrief", "Live demo".

## 8. Code conventions

| Item | Rule |
|---|---|
| Size | 20 px, line height 1.4, deck monospace |
| Length | ≤ 12 lines per block (the content zone holds 12). In A5 panels ≤ 6 lines each |
| Count | One block per slide; A5 allows one per panel |
| Label | `.ce-codelabel` line directly above: file name or "Language · what" ("check_model.py · 180 lines on disk", "Terminal output", "Folder"). 20 px / 600 muted. Never a comment line inside the code |
| Highlight | Slidev line ranges (`{1-6\|8-13}`), ≤ 4 steps, in speech order. Dimmed lines are not meant to be read |
| Box | `--ce-surface` background, radius 6, no border |
| Token colours | ≥ 4.5:1 on surface; override in `.ce` CSS if a theme colour fails. Comments carry no content |
| Elision | `...` on its own line |

## 9. Interaction and animation

- A click reveals what the speaker says next. No reveal for suspense; a prediction answer comes on the next slide.
- One build style: Slidev `v-click` default fade. No swap of one visual for another in the same place: use two slides. No `v-motion`, no custom enter effects, no `v-if` (space stays reserved, nothing moves).
- ≤ 4 clicks per slide; each click adds ≤ 3 new elements (usually 1).
- Anchors advance through props bound to `$clicks`. Same step behaviour on every anchor slide.
- Keep the deck transition from the headmatter. No per-slide `transition`.
- Interactive components: the presenter operates them; speaker notes list each move; controls ≥ 20 px.
- Components respect `prefers-reduced-motion`.

## 10. Reviewer checklist (per slide)

1. The slide is one archetype A1 to A8, with the right kicker text.
2. Title: one sentence claim (questions only on A6, A7), sentence case, ≤ 2 lines, no prefix.
3. Element counts are within the archetype limits; one idea.
4. No text the audience must read is below 18.4 px (check computed size, SVG at rendered size).
5. Body 24.5 px; compact 22 px only in tables, panels, chat, callouts.
6. No uppercase or letter-spaced text.
7. Accent on one element or one active group only.
8. Each colour matches its token meaning; kind colours only on context content.
9. Meaning never by colour alone: label, ✓ / ✗ + word, or marker.
10. Text contrast ≥ 4.5:1; nothing dimmed by opacity.
11. Diagrams follow §5: labels in place, no legend, same box and arrow style.
12. Pictures follow §6 (cropped, large, legible); source in the footnote row. No appendix slides.
13. Code ≤ 12 lines, one block, label above, highlight steps synced with speech.
14. Invented cases or numbers carry "Illustrative:".
16. The chapter has no questions to the room.
15. Builds: ≤ 4 clicks, default fade, positions match the previous slide of the same archetype.

## 11. Mapping: helpers and components

| Item | Action | How |
|---|---|---|
| `.slidev-layout.ce` base | change | Body 24.5 px, h1 32 px, code 20 / 1.4. Define all §2 tokens here |
| new: kicker and title | add | `.slidev-layout.ce .dm-section-label { font-size: 18.4px; opacity: 1; color: var(--ce-muted) }`; `.slidev-layout.ce .dm-default-body h1:first-child { padding-right: 240px }` |
| new: accent clean-up | add | Inline code ink on surface; links inherit colour, underlined; `li::marker` muted |
| new: statement size | add | `.slidev-layout.ce.dm-statement h1 { font-size: 40px }` |
| `.ce-lead` | keep | 26 px / 500 |
| `.ce-muted` | change | Colour `--ce-muted` |
| `.ce-small` | change | 22 px (compact). Never smaller |
| `.ce-source` | change | Footnote row: 18.4 px muted, max-width 760 px; citation text and links 16 px muted, underlined |
| `.ce-tag` | drop | Write `<b>Illustrative:</b>` at the start of `.ce-source` |
| `.ce-ask` | change | Surface, 4 px ink left rule, "?" disc Ø 28 ink via `::before`, 24.5 px, absolute (left / right 56, bottom 64). No prefix text, no accent |
| `.ce-cols.c2`, `.c3` | keep | Only for A5 panels and ≤ 3 big numbers. No inline `grid-template-columns` |
| `.ce-cols.c4`, inline 5-column grids | drop | Use a table or a diagram |
| `.ce-card` | change | Rename `.ce-panel`, A5 only: surface, radius 8, padding 16 20, no h3 |
| `.ce-card .ce-k` | change | Panel kicker: 20 px / 600 ink, sentence case, "✓ / ✗ + word" or a neutral name |
| `.ce-card.hl` | change | `.ce-panel.pick`: 3 px accent top border, no accent fill |
| `.ce-card.bad`, `.good` | drop | Use ✓ / ✗ words |
| `.ce-card pre` | change | ≤ 6 lines, 20 px, no `pre-wrap` |
| `.ce-big` | change | 56 px ink; `.ce-big.key` accent for the one number; drop `.grey` |
| `.ce-table` | change | `th` 20 px / 600 ink, sentence case, 2 px ink rule; `td` 22 px; `tr.hl` accent tint + 600; `tr.dim` muted text |
| `.ce-quiz` | change | Rename `.ce-check`: question 24.5 px on surface; answer 24.5 px / 700 ink; reason 18.4 px muted |
| `.ce-chat`, `.ce-msg` | change | A1 only, ≤ 4: 22 px; user white + 2 px ink border, right; agent surface, left; `.who` 18.4 px / 600 muted, sentence case |
| `.ce-tree` | drop | Code block with label "Folder" |
| `.ce-outcomes` | keep | `li` 24.5 px; counter ink 700, not accent |
| `.ce-next` | change | 22 px muted; next chapter name bold ink |
| new: `.ce-codelabel` | add | 20 px / 600 muted, 6 px above a code block |
| new: `.ce-marker` | add | Ø 28 ink circle, white 18.4 px / 700 number, inline before callout text |
| new: `.ce-brief` | add | A8 table: column 1 20 px / 600 muted, column 2 24.5 px |
| `CeContextWindow` | change | §5.2: in-place labels, no legend, full width; kinds `fixed`/`memory` → `instructions`, `result` → `results`, `retrieved` → `chunks`; dim via `--ce-kind-dim`; drop `note` |
| `CeRagPipeline` | change | §5.3: viewBox 868, 7-column grid, lane labels muted above rows, short labels, inactive by colour, ink markers, drop `height` |
| `CeChunker` | change | §5.4: chunk tints, ink boundaries, numbers 18.4 px (no 12 px `sup`), text 22 px, controls 20 px, ✓ / ✗ status ink on surface |
| `CeEmbeddingMap` | change | §5.4: viewBox = rendered px, labels ≥ 18.4 px, no opacity, sentence-case headings, buttons 20 px, ranked list 20 px, scores 18.4 px |
| `CeFigure` | change | §6: no caption under the image (citation goes to `.ce-source`), drop `zoom` and `kind`, height ≤ 370, optional `width` |

## 12. Chapter structure

The slide content and order come from the chapter files (the outline is the long version). Each chapter follows this frame:

| Position | Archetype |
|---|---|
| First content slide | A1 hook case |
| Map seams | A4 with the anchor |
| Last slide | A3 or A4 summary that states the chapter's point and bridges to the next chapter |

No lead line by default (author decision, 17 November): a takeaway sentence under the visual stays only when it carries a fact that the title and the visual do not show (for example a number or a rule). Text that restates or comments on the title goes to the speaker notes. The visual may then use the takeaway band.

No "After this chapter you can..." promise slide and no "You can now..." outcome list (author decision, 17 November). No slide mentions the exercises for now.
