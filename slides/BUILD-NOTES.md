# Build notes for the chapter agents

Content comes from `OUTLINE.md`. Two art direction files apply:

- `design/ART-DIRECTION.md` ("Heads-up"): colour, diagram drawing, meters, focus, type sizes, layout bands. It wins on these.
- `ART-DIRECTION.md`: archetypes A1 to A8, kickers, text conventions, pictures (section 6), chapter frame. No appendix slides. At most two questions to the room per chapter.

## 1. Files and commands

| File | Purpose |
|---|---|
| `styles/index.css` | Tokens, frame, bands, helper classes. All rules need `class: ce` |
| `styles/chapters.css` | Slide-specific rules (`ci-`, `cs-`, `cr-`), each starting with `.slidev-page` |
| `components/Ce*.vue` | Components, registered automatically |
| `utils/ce.ts` | Kind colours, text width estimates, arrow geometry |
| `setup/shiki.ts` | Code colours for `.ce` slides. Do not change |
| `ch-intro.md`, `ch-skills.md`, `ch-rag.md` | Chapter entries. Do not edit |
| `parts/01-introduction.md`, `02-skills.md`, `06-rag.md` | Chapter files |

```sh
npx slidev export ch-intro.md --format png --with-clicks --output .export/intro
npx slidev ch-intro.md --port 3031        # live preview (3040 is reserved)
```

Look at every PNG in its final click state. The components do not stop overflow.
No `<style>` blocks in part files: Slidev 52.19.1 rejects them in the dev server.

## 2. Tokens

`styles/index.css` holds the Heads-up tokens of `design/tokens.css` with a `--ce-` prefix, on `.slidev-layout.ce`. Use only these. No hex values in slides or components.

| Token | Use |
|---|---|
| `--ce-bg` | Slide ground (#fcfcfe) |
| `--ce-white` | Box fill, label on dark kinds |
| `--ce-ink` | Text, strokes, flow arrows |
| `--ce-muted` | Secondary text, faded labels |
| `--ce-surface` | Code, ask box, panels |
| `--ce-track` | Empty part of a meter (capacity) |
| `--ce-faded` | Parts that are not the point of this view |
| `--ce-line-off` | Inactive strokes, non-key bars. Never text |
| `--ce-accent` | "Look here": one element per view |
| `--ce-accent-tint` | The one highlighted table row |
| `--ce-kind-*` | `instructions` navy, `tools` blue, `skills` magenta, `user` red, `results` teal, `chunks` orange, `history` slate |
| `--ce-on-kind`, `--ce-on-kind-chunks` | Labels on kinds (white; navy on orange, 24 px / 600 only) |
| `--ce-focus`, `--ce-focus-w` | The focus ring (2.5 px navy) |
| `--ce-fs-*` | `hero` 200, `question` 44, `title` 34, `part` 24, `part-num` 30, `lead` 26, `body` 24.5, `compact` 22, `label` 20, `note` 18.4, `source` 16 |
| `--ce-band-*`, `--ce-meter-*`, `--ce-part-*`, `--ce-radius-box` | Bands and meter geometry |

Kind colours mean "this content is in the window". A merged part ("Fixed part", "Rest of the window") mixes kinds and is always faded (`kind: 'other'`). No green, no yellow, no stripes. All text pairs pass `palette.py check` (WCAG ≥ 4.5, APCA ≥ 60; navy on orange only as large text).

## 3. Frame and bands

Every default `.ce` slide has three bands. The title rule is at y 140 on every slide, one line or two.

| Band | y (px) | Holds |
|---|---|---|
| Title | 40 to 140 | `#` title (34 px, ≤ 2 lines, ≤ 84 characters), kicker |
| Visual | 150 to 412 | `<div class="ce-visual">`: the one visual, centred vertically |
| Takeaway | 424 to 494 | A direct `.ce-lead`, `.ce-ask`, `.ce-callouts` or `.ce-next` |

- With no takeaway element, the visual band runs to 494 (344 px). The hero meter keeps the 262 px band so that it does not move.
- Wrap the visual in `<div class="ce-visual">`. Put a blank line before Markdown tables, lists and code fences inside it, and before `</div>` after them.
- Tables, lists, A5 panels and A7 checks inside the band stretch to about 80 % of its height.
- `.ce-callouts` start at y 420. Add `tall` (start at y 398) for four two-line callouts or a block that would touch the footnote row.
- A2: put the lead and `.ce-outcomes` inside `.ce-visual`; the close puts `.ce-next` after it.
- Footnote row: `<div class="ce-source">`, one line, at the bottom edge.

Check per slide (Heads-up section 9): one message, at most 3 parts at full strength, labels on their parts, at most one outside label, no legend, the visual fills 75 to 100 % of its band, no empty strip over about 60 px, one focus, one accent.

## 4. Rules for every slide

- Frontmatter: `layout: default`, `class: ce`, `label: "<kicker>"`. A6: `layout: statement`, `class: ce`, no label.
- Speaker notes: one HTML comment at the end. List every click.
- One accent per slide: one `key` bar, one `pick` panel, one `hl-N` row, one active box, or the hero number.
- Clicks: set `clicks: N` when a component reads `$clicks`. Maximum 4.
- Kickers and activity labels: see `ART-DIRECTION.md` section 7.

## 5. CeContextWindow: the meter

Full width, 150 px (`--ce-meter-h`) at slide y 224 to 374, the same on every slide. The SVG is 262 px tall and fills the visual band. The header row (diagram name + muted note) sits above the meter. Items (files, stores) sit above the meter with straight arrows.

| Prop | Meaning |
|---|---|
| `preset="budget"` | The seven parts: `system`, `tools`, `instructions`, `skills`, `messages`, `results`, `free` |
| `segments` | `[{id, kind, label, count, flex or tokens, part, at, outside}]`. `\n` in a label gives two lines. `count` is a mono number under the name |
| `set`, `add` | Patch preset parts by id; insert parts before free space (free space shrinks) |
| `compact="fixed"` | Merge the fixed part into one faded part "Fixed part" (`part-labels` renames it) |
| `highlight` | Ids (an id wins over a kind of the same name), kinds, parts or labels. Matched parts keep their kind colour; all others fade |
| `ring` | Default true: the ring appears when exactly one part matches. Set `:ring="false"` on comparisons |
| `title`, `capacity-text` | Header: name in 20 px / 600, note in muted |
| `outside` on a segment | `true`: the label goes outside. A string: an extra outside label. One per meter, above it, with one straight line |
| `ghost`, `ghost-from`, `ghost-at` | Old extent as an outline: from the start of part `ghost-from` (or 0) to `ghost` × width |
| `clicks`, `build`, `at` | Pass `$clicks`. A part shows when `at <= clicks`; hidden parts leave track |
| `items` | `[{label, into, x, arrow: in/out/both/none, arrowLabel, labelSide, shape: box/file/store, off, at, note}]`. Place `x` so the box covers its target part |
| `pair` | 96 px meter, 124 px tall. Two pair meters in `.ce-stack` fill the band (before/after, two cases) |

Labels sit inside the part at 24 px / 600. A part too narrow for its label loses it: the free-space label goes first, then the narrowest parts. Name a thin part with an item or the outside label.

### The budget scheme (three parts at full strength)

1. I-17 introduces the seven parts as a build: system prompt and tools, then instruction files and skill metadata, then messages and tool results with free space. At each click only the new parts are at full colour; the earlier parts fade and keep their labels.
2. After I-17 the map is known. A slide shows the preset with only the parts of its step at full strength (`highlight`), at most three. One part: ring. Two or three parts: no ring.
3. A slide about one part merges the rest: `compact="fixed"` or `kind: 'other'` parts ("Fixed part", "Rest of the window in use"). Merged parts are always faded.
4. A slide that compares two cases uses two `pair` meters at the same flex totals.
5. Change over time: a build that adds parts (I-07, R-26), a ghost of the old extent (I-21, I-27), or two pair meters (I-34, R-43).
6. The course map (I-38, R-44) moves the focus one chapter per click, with the chapter name as the outside label.

```html
<div class="ce-visual">
<CeContextWindow preset="budget" :highlight="['instructions', 'skills']"
  :items="[{ label: 'Procedures', shape: 'file', into: 'instructions', arrow: 'out', arrowLabel: 'move out' }]" />
</div>

<div class="ce-visual">
<CeContextWindow preset="budget" compact="fixed" highlight="results"
  :set="{ results: { flex: 5, label: 'orders_daily.log', count: '4,800 lines' }, free: { flex: 0.8 } }" />
</div>
```

## 6. CeRagPipeline

| Prop | Meaning |
|---|---|
| `active` | The one box in the accent (a name, or an array for compatibility) |
| `step` | Boxes at full strength (navy). Groups `index`, `query` work |
| (others) | With `active` or `step`, every other box is inactive (line-off stroke, muted label) and so are its arrows. Without both: all boxes idle |
| `markers` | `{ boxName: number }`, 1 to 4 |
| `variant="hybrid"`, `omit`, `labels` | Keyword search and merge; boxes to leave out; renamed boxes (≤ 8 characters) |

Box names: `documents`, `parse`, `chunk`, `embedDocs`, `store`, `question`, `embedQuery`, `search`, `rerank`, `generate`, `keyword`, `merge`. Height 222 px (hybrid 260 px). The query lane label sits left of row 2.
At most three boxes at full strength: build with clicks (`:step="[[...], [...]][$clicks]"`) when a slide needs more.

## 7. Other components

**CeBarChart**: `bars` `[{label, value, display, key}]`, `unit`, `max`, `title`, `height` (default 236; 300 to 320 without a takeaway). The key bar is in the accent with its value in 30 px mono; the other bars are line-off with muted labels and no value. `values="all"` shows every value.

**CeChunker**: `text`, `fact`, `size`, `overlap`, `min-size`, `max-size`, `:controls="false"` (static, 28 px text). Chunks of a document alternate faded and track. The key fact has the accent underline.

**CeEmbeddingMap**: `points`, `clusters`, `query` or `queries`, `k`, `stage`, `ring`, `list`, `scores`, `height`. The query point and label are the accent; arrows to the nearest chunks are navy; the ring is line-off; other points are inactive.

**CeFigure**: `src`, `alt` (required), `width` and `height` as upper limits. Inside `.ce-visual` the picture takes the largest size that fits the band. Cite in `ce-source`.

**Hero number** (one per slide, accent, 200 px):

```html
<div class="ce-visual">
<div class="ce-hero">
  <p class="ce-hero-num">90%</p>
  <div class="ce-hero-cap"><p>attack success rate</p><p class="ce-muted">5 malicious texts per target question</p></div>
</div>
</div>
```

## 8. Diagram pattern (CeDiagram, CeBox, CeArrow)

`CeDiagram` is an SVG canvas, 1 unit = 1 px, width 868. Set `:height` to the drawn content so that the band centres it.

| Part | Props and rules |
|---|---|
| `CeBox` | `x`, `y`, `w` (140), `h` (52), `label` (`\n` for two lines), `state`: `idle` (white, navy stroke), `active` (accent, one per view), `off` (inactive), `faded` (a content part that is not the point), `dashed`, `marker`, `kind` (content-kind fill, only for objects that are that content) |
| `CeArrow` | `points` from source edge to target edge, `label` (≤ 3 words), `side`, `off` (line-off), `relation` (dashed, no head) |
| Free text | `class="ce-d-lane"` or `ce-d-note`. Dots: `class="ce-d-dot"` (+ `off`, `faint`, `accent`) |
| Builds | `:state="$clicks >= 1 ? 'faded' : 'idle'"`; show or hide with `<g class="ce-d-fade" :class="{ 'ce-d-hidden': $clicks < 1 }">` |

At most three boxes at full strength (idle or active). Set inputs and outputs that are not the point to `off`, with their arrows. Box radius 8.

## 9. Limits (measured on exported PNGs)

| Item | Limit |
|---|---|
| Title | About 84 characters on two lines. The first line is about 630 px wide (the kicker float) |
| Lead | Two lines (about 68 characters each) |
| Callouts | Two columns sized to content. Four two-line callouts need `tall` and no footnote |
| Table | 4 rows with one wrapped cell each fit the 262 px band. The first column does not wrap |
| Code | 8 lines with a label in the 262 px band; 9 lines need `ci-code` (line height 1.3) |
| Meter labels | 24 px: about 13 px per lowercase letter + 28 px padding |
| Pair meters | Header text ≤ about 70 characters including the note |

## 10. Other pitfalls

- A Markdown table or list inside an HTML `<div>` needs a blank line before and after it.
- An HTML `<table>` needs `<tbody>`.
- Props with arrays or objects need the colon: `:bars="[...]"`. Use single quotes inside.
- `✗` and `✓` are the only state marks. No red or green for states.
- `v-click` on A7 answers and callouts, and Slidev code ranges, are the click styles. No `v-if`.
- No theme components (`Dm*`) and no `.dm-accent` on `.ce` slides.
- Verified in PNG export only. Move the CeChunker sliders and CeEmbeddingMap buttons once in `npx slidev`.
