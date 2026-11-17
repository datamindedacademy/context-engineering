# Art direction: Heads-up

Scope: the context engineering deck (Slidev, 980 × 552 canvas), all chapters with `class: ce`. Tokens: `slides/design/tokens.css`. Specimen: `slides/design/specimen.html`.

This file sets the principles. It does not describe one diagram. Every diagram in the deck (the context window meter, the RAG pipeline, the chunker, the embedding map, any new one) follows the same principles. `slides/ART-DIRECTION.md` keeps the slide archetypes, kickers and text conventions; where the two disagree on colour or diagram drawing, this file wins.

## 1. Concept

- **Idea:** a heads-up display for ideas. A player reads a health bar in a fraction of a second while their attention is on the fight. The audience reads our diagrams the same way: at a glance, while they listen to the speaker. The diagram carries the shape of the point; the speaker carries the detail.
- **Keywords:** clear, calm, glanceable.
- **Not:** dashboard, infographic, template.
- **Signature:** big, simple meters and numbers; one part in focus, the rest faded.

## 2. Principles

Each principle comes from game HUD design and has a check a reviewer can apply to any slide.

### 2.1 Glance first, read second

A HUD element is read in peripheral vision, so it must work before anyone reads a word. A diagram on a slide is the same: the shape gives the message, the labels confirm it.

- Check: show the slide for one second, then hide it. A colleague can say what the slide claims.
- Check: the message survives at thumbnail size (245 px wide).

### 2.2 One message per view

Good HUDs show only what the player needs now and hide the rest until it matters (a full health bar can disappear; it comes back when damage happens). A slide shows only what proves its title.

- At most **3 parts at full strength** per view, plus capacity or free space. Merge the rest into "Other" or "Rest of the session", or fade them (§2.6).
- A map the audience already knows (the pipeline at a part seam) may show more parts, but only the parts of this step are at full strength; the rest are faded.
- The full breakdown goes to the next click, its own slide, the appendix, or the speaker notes. Never all at once.
- Check: count the parts at full strength. More than 3 fails.

### 2.3 Draw on the object

Labels live on the thing they name, the way a HUD bar carries its own number. Remote keys make the eye travel.

- Labels sit inside the part, at `--fs-part` with the count at `--fs-part-num`.
- A part too narrow for its label gets no text. Merge it into a larger part, or give it the diagram's **one outside label**, joined by one short straight line.
- No legends, colour keys, scales or axis rows unless the scale is the point of the slide.
- Check: no element on the slide exists only to explain another element.

### 2.4 Big and few

The slide feels full because the one object is big, not because there are many objects. Empty space around one large object is calm; empty space under one small object looks unfinished.

- The visual fills its band (`--band-visual-top`, `--band-visual-h`): 75 to 100 % of the band height, centred in it.
- A meter is full width (`--content-w`) and `--meter-h` tall; two stacked meters are `--meter-h-pair` each.
- No empty horizontal strip taller than about 60 px between title and takeaway.

### 2.5 Same place, same shape

Players learn where the HUD is and stop searching for it. When the HUD changes, it changes state, not position.

- An anchor diagram (the one the deck returns to) appears at the same position and size on every slide that uses it.
- A build or a focus change alters fill, colour or text. It never moves or resizes the diagram.
- Check: flip between two slides of the same archetype; nothing jumps.

### 2.6 Focus by fading

In a HUD the urgent element gets the strongest contrast and everything else stays quiet. On a slide, the point gets full strength and the rest steps back.

- Idle: every part in its kind colour (`--kind-*`) with its label colour (`--on-kind-*`).
- Focus: the part that is the point keeps its colour and gets the `--focus-ring`; every other part becomes `--faded` with `--fg-muted` text.
- One focus per view. The accent is not used for focus inside diagrams; it stays free for the one number or box that is "look here".
- Never dim with opacity: faded text must still pass 4.5:1.

### 2.7 Show capacity

A bar needs a track, a fill and a label; without the track the eye cannot judge "how full". Any quantity with a limit shows the limit.

- The empty part of a meter is `--track`, labelled once ("60k free"), never striped or hatched.
- A quantity without a limit (a count, a score) is a big number, not a bar.

### 2.8 Show change as a ghost

Fighting games keep the lost health visible for a moment as a lighter "ghost" bar, so the player sees how much changed. When a slide is about change (before and after compaction, a window filling up), the old state stays visible.

- Before / after on one slide: two stacked meters at `--meter-h-pair`, same scale, old above new; or one meter where the old extent is an outline and the new fill is solid.
- Name the change once, in the takeaway band ("140k → 38k after compaction").

### 2.9 Units only when counting is the point

Segmented health bars (one segment per unit) help players count. Use tick marks or segments only when the audience must count units; otherwise a smooth fill is calmer.

### 2.10 Shape for proportion, one number for the exact value

Bars show proportion and rate of change quickly; numbers give the exact value. Pair them, but show only the number that matters: the one in the title or the takeaway.

### 2.11 Test on the worst screen

HUDs are tested over the brightest, busiest scenes, not on flat mock-ups. Slides are tested on the projector and as thumbnails.

- Check: every text pair passes `palette.py check` (WCAG ≥ 4.5 and APCA |Lc| ≥ 60, large text ≥ 3 and ≥ 45).
- Check: render at 980 × 552 and at 245 × 138; the message reads at both.

## 3. Colour

### 3.1 Roles

| Token | Value | Meaning | Contrast |
|---|---|---|---|
| `--bg` | #fcfcfe | Slide ground on every content slide | |
| `--fg` | #080635 | Text, strokes, flow arrows | 18.9 on bg |
| `--fg-muted` | #5f5b78 | Secondary text, faded labels | 6.3 bg, 4.9 on faded |
| `--surface` | #f2f2f4 | Code, ask box, panels | |
| `--track` | #f2f3f7 | Capacity: the empty part of any meter | |
| `--faded` | #dedfe8 | Parts that are not the point of this view | fg 14.5 |
| `--line-off` | #8a86a3 | Inactive strokes, never text | 3.4 on bg |
| `--stage` | #080635 | Dividers | on-stage 17.4 |
| `--field` | #543edc | Prediction questions | white 6.8 |
| `--accent` | #543edc | "Look here": the key number or active box, one per view | 6.6 on bg |

The accent hue is an open decision. Violet is the default. Teal (#007c77), cobalt (#004ad1) and burnt orange (#cb4b00) are evaluated in `options.html`; orange requires a new colour for "your request".

### 3.2 Content kinds (Jewel)

Kind colours mean "this kind of content is in the context window". They appear only on objects that are that content. One colour, one meaning, deck-wide. No pastel, no yellow, no green.

| Kind | Colour | Label | Label contrast | Fill on ground |
|---|---|---|---|---|
| Instructions | #080635 navy | white | 19.3 | |
| Tools | #005bb4 blue, oklch(0.48 0.16 255) | white | 6.6 | 6.5 |
| Skills | #9f1b9a magenta, oklch(0.50 0.21 330) | white | 6.8 | 6.6 |
| Your request | #cc342d red, oklch(0.56 0.19 28) | white | 5.1 | 5.0 |
| Tool results | #00787d teal, oklch(0.52 0.10 200) | white | 5.3 | 5.2 |
| Retrieved chunks | #dc7700 orange, oklch(0.67 0.17 58) | navy, ≥ 24 px 600 | 6.2 (APCA Lc 45) | 3.1 |
| Conversation | #5f6177 slate, oklch(0.50 0.035 280) | white | 6.0 | 5.9 |

Each kind has one colour; there is no light and strong pair. Focus is shown by fading the others (§2.6), not by changing the colour of the part in focus.

A merged part ("Other", "Rest of the session") mixes kinds, so it takes no kind colour: it is always `--faded`.

The kinds sit at different hues around the wheel so any three side by side stay distinct. Blue (tools) is the kind closest to the violet accent; the accent never appears inside a meter, so they do not meet.

### 3.3 Proportions

About 75 % ground, 12 % navy (text, dividers), 10 % kind colours (meters are the largest coloured objects), 2 % accent, 1 % faded. The accent covers one element per view.

## 4. Typography

| Role | Family | Size | Weight | Use |
|---|---|---|---|---|
| Hero number | El Messiri | 200 px | 700 | One per slide, in accent |
| Question | El Messiri | 44 px | 700 | Prediction slides on the field |
| Title | El Messiri | 34 px | 700 | One sentence claim, ≤ 2 lines |
| Part name | DM Sans | 24 px | 600 | Inside diagram parts |
| Part count | JetBrains Mono | 30 px | 700 | Inside diagram parts, under the name |
| Lead | DM Sans | 26 px | 500 | The takeaway band |
| Body | DM Sans | 24.5 px | 400 | Lists, ask box |
| Label | DM Sans | 20 px | 600 | Diagram name above a meter |
| Note | DM Sans | 18.4 px | 400 | Floor for anything the room reads |
| Source | DM Sans | 16 px | 400 | Citations only |

JetBrains Mono appears only for numbers inside diagrams. No uppercase, no letter-spacing on text.

## 5. Layout

Every content slide has three bands:

| Band | y (px) | Holds |
|---|---|---|
| Title | 40 to 140 | Title, hairline rule, kicker |
| Visual | 150 to 412 | The one visual, centred vertically |
| Takeaway | 424 to 494 | One lead sentence or the ask box |

Margins 56 px left and right; content width 868 px. The footnote row sits at the bottom edge.

## 6. Diagram grammar

These apply to every diagram type.

| Element | Rule |
|---|---|
| Meter | Full width, `--meter-radius`, track + parts, parts `--part-radius` with `--part-gap` between them |
| Box | 2 px navy stroke, `--radius-box`, white fill, label inside |
| Active box | The one box that is the point: accent fill, white label. One per view |
| Inactive box | `--line-off` stroke, `--fg-muted` label |
| Flow arrow | 2 px navy, straight or one right angle, filled head |
| Outside label | One per diagram, one straight line to its part |
| Focus | §2.6: focus colour + ring, others faded |
| Change | §2.8: ghost outline of the old extent, or two meters on one scale |

## 7. Motion

- A value change snaps (`--dur-snap`). A ghost of the old value holds for `--ghost-hold`, then catches up over `--dur-ghost`.
- A focus change fades colours over `--dur-fade`. Nothing moves.
- Builds add one part per click. The diagram's frame is present from the first click, so nothing shifts.
- `prefers-reduced-motion` sets every duration to 0.

## 8. Do and don't

| Do | Don't |
|---|---|
| 3 big parts with labels inside | 6 thin parts with leader lines |
| One outside label for the one thin part that matters | A legend under the diagram |
| Fade everything that is not the point | Colour every part at full strength |
| Empty capacity as a quiet track with one label | Stripes or hatching for free space |
| One number, the one in the title | A count header, a scale and a percentage on one slide |
| Same diagram, same place, next slide | A diagram that moves between builds |

## 9. Review checklist

1. The message reads in one second and at thumbnail size.
2. At most 3 parts at full strength; the rest merged or faded.
3. Labels sit on their parts; at most one outside label; no legend.
4. The visual fills 75 to 100 % of the visual band; no empty strip taller than 60 px.
5. One focus, with all other parts faded; no opacity on text.
6. Any limited quantity shows its capacity as a track.
7. Before / after uses a ghost or two meters on one scale.
8. One number, and it is the number in the title or the takeaway.
9. The accent marks one element.
10. All text pairs pass `palette.py check`.
11. An anchor diagram has the same position and size as on the previous slide that uses it.

## 10. Sources

- Glanceability, fixed positions, testing over busy scenes: [Made Good Designs, Game UI design](https://madegooddesigns.com/game-ui-design/), [Wandr, Game HUD design](https://www.wandr.studio/blog/game-hud-design).
- Number plus bar, bars for rate of change: [Accessible Game Design, HUD guidelines](https://accessiblegamedesign.com/guidelines/HUD.html).
- Track, fill, ticks and label; show only what is needed constantly: [Generalist Programmer, Game UI best practices](https://generalistprogrammer.com/tutorials/game-ui-design-best-practices).
- Contextual HUD (Destiny 2 hides a full health bar): [iABDI, AAA HUD design](https://www.iabdi.com/designblog/2022/6/1/nier-automata-chips).
- Ghost bar, hold then catch up: [Game Juice, UI feedback design](https://gamejuice.pages.dev/articles/ui-feedback-design), [abratabia, Health bars](https://www.abratabia.com/game-ui-design/health-bars-indicators.php).
- Stacked resource layers in one bar, segments as units: [Overwatch wiki, Hit points](https://overwatch.fandom.com/wiki/Hit_points).
- Segmented, on-object health (Dead Space): [Game Developer, Dead Space's immersive UI](https://gamedeveloper.com/design/video-designing-i-dead-space-i-s-immersive-user-interface).
- Diegetic, non-diegetic, spatial and meta UI: [Game Developer, User interface design in video games](https://gamedeveloper.com/design/user-interface-design-in-video-games).
