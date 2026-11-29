# Context engineering: Skills

Outline of the Skills chapter only. One `## N.` card per slide, in deck order. The part dividers have cards of their own (`Type: Section divider`), so every slide in `skills/slides.md` has a card. The page for card N is `pages/NN-slug.md` with `outline: N`. Its speaker notes are `notes/NN-slug.md`, the only copy of what the speaker says. The chapter divider (the title slide and the owner's notes) is `parts/02-skills.md`, which imports `skills/slides.md`. The decision log is in `story.md`. Slides outside the flow have their cards in `extras/outline.md`, their pages in `extras/pages/` and their notes in `extras/notes/`.

## The story

**Question.** How does the agent handle every ticket the support team's way, without reading every procedure on every turn?

**Big idea.** A skill brings in the team's procedure only when a ticket needs it.

**Promise.** You can turn a procedure your team repeats into a skill that loads on the tickets that need it, and say when the instructions, a tool or a script is the better place.

**From-to.** `[added]` Today they type the team's procedure into the request, or put every procedure in the instructions. Afterwards they turn a repeated procedure into a skill that loads only on the tickets that need it, and keep in the instructions or in a script what must hold every time.

## Sections

The chapter follows the narrative pattern of the course brief (`slides/COURSE-BRIEF.md`), in the shape of Mario's MCP and Subagents chapters. The problem has no divider. Each part opens with a divider: the section index "Skills · Part N of 3" and the part name as the title. The chapter has no Extras divider: the Extras moved out of the flow, to the end of the deck (`extras/`). The last slide leads up to the exercise (action points, 27 November 2026).

| Part | Question | GOAL | TRADE-OFF | Slides | Minutes |
| --- | --- | --- | --- | --- | --- |
| The problem | Why does the agent handle the same kind of ticket a different way each time? | Every ticket of one kind gets the team's steps and reply form, and nobody types them. | Typed into each request, the procedure changes; in the instructions, every turn reads all of them. | 1 to 5 | 9 |
| How skills work | What is a skill on disk, and what enters the window when? | The procedure waits on disk, and enters the window only when a task needs it. | Only the description is in the window up front, so that one line decides if the rest is read. | 6 to 10 | 7 |
| Designing a good skill | How do you write a skill that loads on the right tickets and holds only what the model needs? | It loads when it should, and its body is short. | Each line you add is read on every load; each line you leave out, the model must guess. | 11 to 14 | 7 |
| When to use a skill, or not | When is a skill the right place for know-how, and when are the instructions, a tool or a script? | Each piece of know-how sits where it is read when it is needed and still holds. | A skill is cheap because it loads only on a match, and for the same reason it may not load. | 15 to 19 | 9 |
| What to remember | What do you take away? | | | 20 | 2 |
| Exercise | What do you build next? | | | 21 | 2 |

- No goal slide and no remember slide per part. "What to remember about skills" holds the takeaways: four columns, one small drawing each from the chapter, one per click, no example.
- One history slide in the flow, "Skills began at Anthropic, now an open standard", after "The team's steps load if the description matches", just before the Part 1 divider (user, 27 November 2026; moved there after review so that it does not split the solution from its trade-off: an approved exception to the brief's rule that history is not a slide of its own). It replaces the Extras "Agents needed a portable way to carry expertise" and "One provider's skills became an open standard", and the history line of "One procedure per ticket".
- No slide shows the four methods diagram (`DgFourMoves`) (user, 24 November 2026: the callback is bloat). The notes may name the method in a few words: "load it just in time" (the skill loads on a match). Isolate stays with Subagents.
- Context windows (user, 24 November 2026): a window shows only the blocks the slide's point needs, each with a label a first-time viewer understands. The chapter's window (`SkillWindow`) holds the instructions as one block that visibly contains its rows (the five procedures, or one line per skill), then the ticket, then what the slide adds. No tool list.
- No customer names on the slides (user, 24 November 2026). Notes name the customer only on the first slide, for the exercise data.
- Scripts come up in "A script runs outside the window" and in the repair. "Deterministic where you can" sits in the Extras (`extras/`). Do in code what needs no model: name it, do not explain it again.
- No test or evaluation slide in the chapter (action points, 27 November 2026): the testing approach comes up in the Introduction and at the end of the deck. "Build a skill with one agent, test it with another" is deleted.
- The four questions flow ("Four questions decide if it belongs in a skill") sits in the Extras (`extras/`), with the flowcharts of the other chapters (action points, 27 November 2026). The other slides of Part 3 stay.

## Voice

- Plain short sentences. No em dashes. No AI writing tics, no filler. Keep a simple concept simple.
- Terms from `slides/RUNNING-EXAMPLE.md`, word for word: instructions (never system prompt), ticket, reply, resolution, procedure, policies, systems, case notes. A policy says what the store allows; a procedure says how the team handles one kind of case. "Budget" means only the context window.
- Say "front matter" for the fields at the top of SKILL.md. Tell the standard's fields from one tool's extra fields.
- Everyday comparison: a runbook on the shelf, spoken in the notes, never drawn. The provider's "onboarding guide for a new hire" is not used.
- Notes follow the course brief: the minutes first ("~2 min."), `[click]` where the speaker clicks, the point of the slide, and a last line "Bridge:" to the next slide. Notes never say slide numbers.
- One link to MCP on the slides: "A skill with a CLI can replace an MCP server" compares the two ways to reach a service (user, 24 November 2026). Elsewhere no link to MCP on the slides: skills and MCP solve different problems. No hand-off to Subagents on the slides. The notes may link back to the Introduction. The last note ends with a Bridge to the exercise or to Subagents.
- Questions in the notes are for the speaker to answer.

## Running example

The store's support agent of `slides/RUNNING-EXAMPLE.md`. It is hypothetical.

- At the start of the chapter the agent has the orders tool and the case notes (Introduction), the search over the policies and past cases (RAG) and the store's systems (MCP).
- Problem: the support team's procedures. Typed into each request, they change each time. Moved into the instructions, they grow with every kind of issue, and every turn reads all of them.
- Method: one skill per procedure, loaded when a ticket needs it. Exact steps are scripts in the skill.
- Where it appears: the problem and "Back to the ticket" are about the ticket. Part 1 steps back to generic labels; the front matter slide shows a generic SKILL.md beside the example's, with only the necessary fields. Parts 2 and 3 show each rule and each choice on the support agent.
- Ticket values: concrete values come from the exercise data (`exercises/data/`: `tickets.json`, `orders.json`, `shipments.json`, `policies/`). A value the chapter needs and the fixtures lack is added with Mario, never invented on a slide. Few numbers on a slide (user, 24 November 2026): no order ids, customer ids or case numbers; the ticket text without its order number; round what stays and say "about"; prefer the relative form ("2 weeks after delivery"). The exact values stay in the notes and the cards.
- The skill is `refund`, as in the exercise (`exercises/3-skills/skills/refund/SKILL.md`; decided 27 November 2026): every slide, component and note says `refund`, and a slide that shows the skill's text uses the real lines of that file (its first description, keywords only) or of the solution (`solutions/3-skills/skills/refund/`: the description that says what and when, the reference `item-of-150-euro-or-more.md`, the script `refund_facts.py`). The refund limit of `policies/payments` is the rule that must always hold.
- Still wrong at the end: a ticket with several issues puts several investigations, and all their tool results, in one window. Subagents start there; the slides do not say it.

## Names

- Allowed on slides: Anthropic (its logo), Agent Skills and the foundation on the history slide "Skills began at Anthropic, now an open standard". The name of the exercise's framework, Agno, on the exercise slide only. A screenshot shows names as published.
- Allowed on slides: `SKILL.md`, the front matter fields `name` and `description`, the folder parts (references, scripts), and the exercise's skill tools (`get_skill_instructions`, `get_skill_script`). Generic labels elsewhere: model provider, coding agent, harness.
- Allowed on slides: MCP (an open protocol, which the room knows from the MCP chapter), CLI and API, on "A skill with a CLI can replace an MCP server" only.
- Adoption wording: "more than 70 agent platforms support it" (Anthropic, Donating Agent Skills to the Agentic AI Foundation, 22 October 2026); never "every provider".
- Citation line only on a slide with a picture from a source or a specific value or measure. Source names appear there and in the notes.
- The creators' numbers (about 100 tokens per skill, a body under 500 lines) go in the notes only. Measured numbers of the exercise that a point needs (about 800 tokens for the skill tools) may be on a slide, rounded.

## 1. Typed from memory
- **Title**: Without a written procedure, two colleagues give different answers
- **Section**: The problem
- **Beat**: what can go wrong
- **Headline**: Typed into each request from memory, the procedure changes with who types it, and so do the resolution and the reply.
- **Visual**: contrast: the same headphones ticket, typed in by two colleagues from memory. As one picture (redesign, 30 November 2026): the ticket forks into two lanes, one per colleague, each with the typed request, then a tag with the resolution (one bold line) and the reply it led to; the two tags face each other across a large "≠" (one refunds at once and the customer keeps the headphones; the other asks for a photo and the headphones back; those details are in the notes since the simplification of 29 November 2026). No order number, no amounts on the slide.
- **Sources**: the policy (a full refund within 30 days of delivery; no photo and no return needed under 150 euro): `exercises/data/policies/broken-on-arrival.md`; the procedure: `exercises/3-skills/procedures/refund.md`; the ticket `broken-headphones` (order 4417, 89 euro, ordered 12 February, delivered 3 March): `exercises/data/tickets.json`, `orders.json`, `shipments.json`.
- **Open**: the two typed requests and their replies are made up for the slide. `[verify]` with the course model that each typed request leads to the resolution shown; no model run yet. The agent of the Skills exercise only reads orders and shipments; the slides keep the agent as the MCP chapter left it (the notes say so).

## 2. The instructions grow
- **Title**: The model reads all five procedures on every turn
- **Section**: The problem
- **Beat**: what can go wrong
- **Headline**: Moved into the instructions, every procedure is read on every turn.
- **Visual**: contrast: the window holds the ticket and the instructions, one block that visibly contains the five procedures (refund, double charge, late parcel, missing item, return: the files of `exercises/3-skills/procedures/`); the one this ticket needs is marked, the other four are marked as read on every turn anyway. No tool list, no customer name.
- **Sources**: the sizes in the notes (five procedures about 1,000 tokens, refund about 340), counted with the viewer's encoding on the exercise files on 27 November 2026; the exercise's EX 1 says the same 1,000.

## 3. One procedure per ticket
- **Title**: A skill loads only the procedure a ticket needs
- **Section**: The problem
- **Beat**: solved
- **Headline**: A skill loads each procedure only for the ticket that needs it.
- **Visual**: mechanism: the same window; the instructions block now holds one line per skill instead of five procedures; the refund line matches (one bold line: its description matches; the quote "asks for money back", the exercise's first description, is in the notes) and the procedure enters through `get_skill_instructions`, the exercise's tool. Caption AGENT SKILLS with one line; the history moved to the next slide.
- **Sources**: the description and the tool: `exercises/3-skills/skills/refund/SKILL.md`, `exercises/3-skills/README.md` (EX 2).

## 4. What you get, what you pay
- **Title**: What skills give you and what they depend on
- **Section**: The problem
- **Beat**: goal
- **Headline**: Skills buy the team's steps, and cost a description that must match.
- **Visual**: mechanism, then contrast: a strip on top draws the title: the ticket ("money back") → matches → the description ("… or asks for money back.") → loads → the SKILL.md body (the team's steps). Under it a 3 x 2 grid in the form of the RAG trade-off slide (RagGetPay): WHAT IT PROVIDES and WHAT TO KEEP IN MIND (the wording of the RAG chapter), each cell a small drawing and a short bold line (two tickets, one set of steps; one line per skill up front; one file to change / the description must match; every load reads the whole body; it may not load), one column per click.
- **Sources**: the refund limit in the notes (100 euro per ticket without approval): `exercises/data/policies/payments.md`.
- **Open**: `[added]` the three costs, each paid back in Part 2 or Part 3.

## 5. Where skills come from
- **Title**: Skills started at Anthropic and became an open standard
- **Section**: The problem
- **Beat**: under the hood
- **Headline**: Skills began at Anthropic in 2025, and became an open standard that a neutral foundation holds.
- **Visual**: timeline: the Anthropic logo over the illustration of its skills article on the left; three points on a vertical line, one per click, one bold line each, the year once per year: 2025 a folder with a SKILL.md; other agents read the same folders; 2026 a neutral foundation holds the standard. The two required fields, the open standard of 2025 and the 70 platforms are in the notes. The problem it answered (a coding agent that did general work well but did not know a team's procedures) is in the notes only: the first slides show it. Citation line.
- **Sources**: Introducing Agent Skills (Anthropic, 16 October 2025): https://claude.com/blog/skills, with its update note on the open standard (18 December 2025); OpenAI Codex, experimental skills support (2 December 2025): https://github.com/openai/codex/pull/7412; Donating Agent Skills to the Agentic AI Foundation (Anthropic, 22 October 2026): https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation ("It handled general knowledge work well, but often lacked the procedural knowledge that real business tasks need"; "Within weeks of our October 2025 launch ... wrote loaders for Codex, Cursor, and OpenCode"; "More than 70 agent platforms"); the two required fields from the first version: the launch spec (screenshot `public/images/skills/candidates/skills-2025-10-launch-spec-frontmatter.png`). Logo: the wordmark of anthropic.com, taken from the site's header on 27 November 2026 (`public/images/skills/anthropic-logo.svg`).
- **Open**: `[added]` an approved exception to the course brief (history as a slide of its own, user 27 November 2026). `[verify]` source of the illustration (`public/images/skills/skills-illustration.svg`, copied from the demegroup workshop deck, whose SOURCES.md names Anthropic's engineering article of 16 October 2025). `[verify]` the URL of the launch spec behind the screenshot of the two required fields.

## 6. Part 1 divider
- **Title**: How skills work
- **Section**: How skills work
- **Type**: Section divider

## 7. A skill is a folder
- **Title**: A skill is a folder with a SKILL.md
- **Section**: How skills work
- **Beat**: under the hood
- **Headline**: A skill is a folder: SKILL.md, plus scripts and references; the folder lives in the repo or in your home folder.
- **Visual**: example: the real folder of the exercise's refund skill, as it ends: `SKILL.md`, `scripts/refund_facts.py`, `references/item-of-150-euro-or-more.md`; beside each part a card with what it is, one line (the peeks at the first lines left the slide in the simplification of 29 November 2026). Then where the folder lives: in the repo (three heads: everyone who works in it) or in your home folder (one head: you). Generic labels, no paths.
- **Sources**: the folder: `exercises/3-skills/skills/refund/` and `solutions/3-skills/skills/refund/`. Introducing Agent Skills (Anthropic, 2025): https://claude.com/blog/skills (G1: "folders that include instructions, scripts, and resources"). Where skills live, checked 24 November 2026: https://agentskills.io/client-implementation/adding-skills-support; https://code.claude.com/docs/en/skills.
- **Open**: the place of the folder is a convention of the tools, not part of the standard: the slide says "in the repo" and "in your home folder" and names no path.

## 8. The front matter
- **Title**: SKILL.md opens with a name and a description
- **Section**: How skills work
- **Beat**: under the hood
- **Headline**: SKILL.md opens with front matter: a name and a description.
- **Visual**: example: the real first lines of the exercise's `refund/SKILL.md` (name refund, the first description: "Use it when the customer writes the word refund or asks for money back."), the name and description marked, a line from each to its tag; the standard's fields against one tool's extras.
- **Sources**: `exercises/3-skills/skills/refund/SKILL.md`; Agent Skills specification: https://agentskills.io/specification; Extend Claude with skills (Anthropic): https://code.claude.com/docs/en/skills; verified in `research/B.md` (G2).

## 9. Three levels
- **Title**: A skill enters the window in three levels
- **Section**: How skills work
- **Beat**: under the hood
- **Headline**: A skill enters the window in three levels, each when needed.
- **Visual**: mechanism, as three moments of the same window side by side (redesign, 30 November 2026, in the form of the Introduction's "The whole window is reread every turn"): LEVEL 1 the window as a ticket arrives (the instructions with the description line, the skill tools, the ticket), always; LEVEL 2 the body drops in, on a match; LEVEL 3 a reference drops in on top, when a step needs it. One cap and one bold line per window, no sub lines; the parts on disk are not drawn (each slab names its part). The skill tools cost (about 800 tokens) is in the notes.
- **Sources**: Agent Skills overview (Anthropic): https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview; verified in `research/B.md` (G3). The skill tools and their cost: a recorded run of the exercise (`exercises/runs/20261126-142126-broken-headphones.jsonl`, counted with the viewer's encoding on 27 November 2026: the three tool definitions about 400 tokens, the framework's skill text in the instructions with the one skill about 400).
- **Open**: `[verify]` the 800 tokens on the course model's run before the session (the encoding is the viewer's estimate).

## 10. A script runs outside the window
- **Title**: Only the output of a script enters the window
- **Section**: How skills work
- **Beat**: under the hood
- **Headline**: A script runs outside the window; only its output comes back.
- **Visual**: mechanism: the window of "Three levels", grey, with the skill tools; step 2 of the body says "run" (a note at the body), the call `get_skill_script(…)` goes out, the script runs outside the window, only its output enters (two real lines). SKILL.md is the solution's (step 2 runs the script), on this slide and on "Move rare cases to references".
- **Sources**: Agent Skills overview (Anthropic): https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview; verified in `research/B.md` (G4). The step and the output: `exercises/3-skills/hints.md` (EX 5), `exercises/3-skills/refund_facts.py`; the README's EX 5 says that a step that says "use" can get the script read, not run.

## 11. Part 2 divider
- **Title**: Designing a good skill
- **Section**: Designing a good skill
- **Type**: Section divider

## 12. What and when
- **Title**: Say what the skill does and when to use it
- **Section**: Designing a good skill
- **Beat**: solved
- **Headline**: Describe what the skill does and when to use it.
- **Visual**: contrast: two tickets on top, the silent earbuds (must load) and the sweater that is too small (must not); the exercise's first description (keywords only) gets both wrong; the solution's description, with brackets WHAT, WHEN and NOT, gets both right; a cross or a tick per ticket; the part labels WHAT, WHEN, NOT horizontal.
- **Sources**: Skill authoring best practices (Anthropic): https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices; verified in `research/CD.md` (G1). The descriptions and the expected results: `exercises/3-skills/skills/refund/SKILL.md`, `exercises/3-skills/hints.md`, `exercises/3-skills/README.md` (EX 3: "in most runs").
- **Open**: `[verify]` with the course model that the first description does not load on `silent-earbud` and loads on `sweater-return` in most runs, and the solution's the other way round.

## 13. Only what it can't know
- **Title**: Write only what the model can't know
- **Section**: Designing a good skill
- **Beat**: solved
- **Headline**: Write only what the model can't know: your steps and format.
- **Visual**: contrast: a body with general advice struck out, and one with only the team's steps and reply format.
- **Sources**: Skill authoring best practices (Anthropic): https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices; verified in `research/CD.md` (G2).
- **Open**: the steps and reply form are the real lines of `exercises/3-skills/skills/refund/SKILL.md` (steps 4 and 5, cut with "…"); the general-advice draft on the left is made up for the slide (the notes say so).

## 14. Rare cases wait outside
- **Title**: Move rare cases to references
- **Section**: Designing a good skill
- **Beat**: solved
- **Headline**: Move rare cases to references, so most tickets never read them.
- **Visual**: mechanism: the solution's SKILL.md; step 4 (an item of 150 euro or more) moves out, and the reference `item-of-150-euro-or-more.md` appears with its real first lines; a pointer line takes the step's place; the headphones and earbuds (one tag) read only SKILL.md; the vacuum cleaner (about 190 euro) reads the reference.
- **Sources**: Skill authoring best practices (Anthropic): https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices; verified in `research/CD.md` (G2: references one level deep, unread files cost nothing). The case: `exercises/3-skills/README.md` (EX 4), `exercises/3-skills/hints.md`; the tickets `broken-headphones` (89 euro), `silent-earbud` (59 euro), `cracked-vacuum` (189 euro): `exercises/data/`.

## 15. Part 3 divider
- **Title**: When to use a skill, or not
- **Section**: When to use a skill, or not
- **Type**: Section divider

## 16. Always needed stays put
- **Title**: Keep in the instructions what every ticket needs
- **Section**: When to use a skill, or not
- **Beat**: under the hood
- **Headline**: What every ticket needs stays in the instructions, not in a skill.
- **Visual**: contrast: what every ticket needs, in the instructions (the job in four steps, a short and plain reply, today's date: `exercises/3-skills/instructions.md`); what some tickets need, in a skill.
- **Open**: keep the contrast here, or move it to the end of Part 1 (Mario's contrast slot). `[verify]` no checked source yet; `research/CD.md` (G6, not researched) lists one related line of the Agent Skills overview.

## 17. A skill may not load
- **Title**: A skill can fail to load: enforce critical rules in code
- **Section**: When to use a skill, or not
- **Beat**: what can go wrong
- **Headline**: A step that must always hold can't depend on a skill loading.
- **Visual**: example: cap SUPPOSE IT DOES NOT LOAD; on disk steps 4 and 5, which would both stop this refund (150 euro or more; above 100 euro); the refund call goes out, the refund tool refuses, with the Introduction's code box and an arrow into the refusal: the limit of step 5 belongs in code (no grey notes since the simplification of 29 November 2026).
- **Sources**: Extend Claude with skills (Anthropic): https://code.claude.com/docs/en/skills; Agent Skills overview, security considerations (Anthropic): https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview; verified in `research/CD.md` (G4). The refund limit (100 euro per ticket): `exercises/data/policies/payments.md`; the refusal of the refund: `support/store.py`; the ticket `cracked-vacuum` (order 5150, 189 euro): `exercises/data/`.
- **Open**: `[added]` a what if: the skill does not load, and the agent has a refund tool (the agent of the MCP chapter; the agent of the Skills exercise has none). `[verify]` no model run; the refusal text is the store's own message.

## 18. MCP server or skill
- **Title**: A skill with a CLI can replace an MCP server
- **Section**: When to use a skill, or not
- **Beat**: under the hood
- **Headline**: A skill that tells the agent which CLI commands or API calls to run reaches the same service as an MCP server, without the server and its tool definitions; a server still wins without a shell or when each user signs in.
- **Visual**: contrast: one service (the returns system), reached two ways: MCP server and skill + CLI or API. Four rows, two per click: in the window (all tool definitions / one line per skill), to set up (a server to run and connect / a SKILL.md and the CLI), works in (any client, also a chat app / agents with a shell), signs in as (each user / the keys on the machine). The winning side of each row bold. Takeaway: a shell and one set of keys, a skill with a CLI is enough.
- **Sources**: `research/E-server-or-skill.md`. Code execution with MCP (Anthropic Engineering, 2025): https://www.anthropic.com/engineering/code-execution-with-mcp ("Most MCP clients load all tool definitions upfront directly into context"); How to add skills support to your agent (Agent Skills): https://agentskills.io/client-implementation/adding-skills-support ("Each skill adds roughly 50-100 tokens to the catalog"); Agent Skills overview (Anthropic): https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview (skills run with filesystem and bash; on the API "No network access: Skills cannot make external API calls"); MCP specification 2025-06-18, Authorization: https://modelcontextprotocol.io/specification/2025-06-18/basic/authorization (OAuth 2.1 for HTTP transports; STDIO takes credentials from the environment); MCP specification 2025-06-18, Tools: https://modelcontextprotocol.io/specification/2025-06-18/server/tools (structured results, output schema); Claude Skills are awesome, maybe a bigger deal than MCP (Simon Willison, 2025): https://simonwillison.net/2025/Oct/16/claude-skills/ (skills depend on a filesystem; models know `--help`); What if you don't need MCP at all? (Mario Zechner, 2025): https://mariozechner.at/posts/2025-11-02-what-if-you-dont-need-mcp/; Skills explained (Anthropic, 2026): https://claude.com/blog/skills-explained ("MCP for connectivity, Skills for procedural knowledge"). All checked 24 November 2026. No citation line: the slide shows no number.
- **Open**: `[added]` new slide (user, 24 November 2026). The MCP chapter's "A CLI reaches the same system through a shell" and "Three questions decide if a tool needs a server" already compare a server with a CLI; this slide adds the skill's side, and the notes call back to them. The returns CLI is the MCP chapter's choice for the returns system (a what if in the exercises). Structured results and trust stay in the notes.

## 19. Back to the ticket
- **Title**: Both tickets now follow the same procedure
- **Section**: When to use a skill, or not
- **Beat**: solved
- **Headline**: Back to the ticket: both tickets follow the team's procedure.
- **Visual**: callback, as one picture (redesign, 30 November 2026): both tickets, the headphones and the silent earbuds, run into one skill card (refund) and come out as their own resolution (refund about 90 and about 60 euro, keep them), one per click; then a dashed arrow from the skill to the reply line both share (four sentences in the team's order, signed "The support team"). The facts and the exact values in the notes.
- **Sources**: the values of `broken-headphones` (order 4417, delivered 3 March, 15 days, refund 89 euro) and `silent-earbud` (order 5144, delivered 9 March, 9 days, refund 59 euro): `exercises/data/`; the limits: `exercises/data/policies/broken-on-arrival.md`, `policies/payments.md`; the solution: `solutions/3-skills/`.
- **Open**: `[verify]` with the course model that the solution agent reaches both resolutions, and the same steps and form on three runs of each (the notes say so); the slide shows the team's form, not a recorded run.

## 20. What to remember about skills
- **Title**: What to remember about skills
- **Section**: What to remember
- **Beat**: remember
- **Headline**: A skill brings in the team's procedure only when a ticket needs it.
- **Visual**: anchor: four takeaways, each with a small drawing from the chapter; column 4 draws the three places for know-how (the instructions at the floor of the window, a skill on disk that loads on a match, a code box), not the four questions flow.
- **Open**: `[added]` the takeaway order follows Mario's Subagents slide. The Bridge leads to the exercise slide.

## 21. Exercise
- **Title**: Exercise: the refund procedure as a skill
- **Section**: Exercise
- **Beat**: remember
- **Headline**: The exercise turns the refund procedure into a skill, on the same ticket.
- **Visual**: the exercise form shared with the RAG exercise slide (29 November 2026): the ticket (the broken headphones) and the four test tickets as ids (what each tests is in the notes); the five steps, a few words each with a small drawing of the chapter (the window with five procedures, the folder, the description line, a step moving to a reference, the code box); what to watch in the viewer, a tag with `runs/view.html` and `uv run python -m support.view`.
- **Sources**: `exercises/3-skills/README.md`, `exercises/README.md` (the viewer).
- **Open**: `[added]` the lead-up slide (action points, General: "Add a short lead-up slide before each exercise"). The other chapters' lead-up slides may set a shared form; align when they exist.
