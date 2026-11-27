# Context engineering: Skills

Outline of the Skills chapter only. One `## N.` card per slide, in deck order. The part dividers have cards of their own (`Type: Section divider`), so every slide in `skills/slides.md` has a card. The page for card N is `pages/NN-slug.md` with `outline: N`. Its speaker notes are `notes/NN-slug.md`, the only copy of what the speaker says. The chapter divider (the title slide and the owner's notes) is `parts/02-skills.md`, which imports `skills/slides.md`. The decision log is in `story.md`.

## The story

**Question.** How does the agent handle every ticket the support team's way, without reading every procedure on every turn?

**Big idea.** A skill brings in the team's procedure only when a ticket needs it.

**Promise.** You can turn a procedure your team repeats into a skill that loads on the tickets that need it, and say when the instructions, a tool or a script is the better place.

**From-to.** `[added]` Today they type the team's procedure into the request, or put every procedure in the instructions. Afterwards they turn a repeated procedure into a skill that loads only on the tickets that need it, and keep in the instructions or in a script what must hold every time.

## Sections

The chapter follows the narrative pattern of the course brief (`slides/COURSE-BRIEF.md`), in the shape of Mario's MCP and Subagents chapters. The problem has no divider. Each part opens with a divider: the section index "Skills · Part N of 3" and the part name as the title. An Extras divider opens the Extras.

| Part | Question | GOAL | TRADE-OFF | Slides | Minutes |
| --- | --- | --- | --- | --- | --- |
| The problem | Why does the agent handle the same kind of ticket a different way each time? | Every ticket of one kind gets the team's steps and reply form, and nobody types them. | Typed into each request, the procedure changes; in the instructions, every turn reads all of them. | 1 to 4 | 8 |
| How skills work | What is a skill on disk, and what enters the window when? | The procedure waits on disk, and enters the window only when a task needs it. | Only the description is in the window up front, so that one line decides if the rest is read. | 5 to 9 | 7 |
| Designing a good skill | How do you write a skill that loads on the right tickets and holds only what the model needs? | It loads when it should, and its body is short. | Each line you add is read on every load; each line you leave out, the model must guess. | 10 to 13 | 6 |
| When to use a skill, or not | When is a skill the right place for know-how, and when are the instructions, a tool or a script? | Each piece of know-how sits where it is read when it is needed and still holds. | A skill is cheap because it loads only on a match, and for the same reason it may not load. | 14 to 20 | 13 |
| What to remember | What do you take away? | | | 21 | 2 |
| Extras | Good slides outside the flow. | | | 22 to 26 | |

- No goal slide and no remember slide per part. "What to remember about skills" holds the takeaways: four columns, one small drawing each from the chapter, one per click, no example.
- No separate why or history slide in the flow. The history is one line on "One procedure per ticket". The Extras keep "Why skills" and "Where skills come from".
- No slide shows the four moves diagram (`DgFourMoves`) (user, 24 November 2026: the callback is bloat). The notes may name the move in a few words: "write it outside" (the procedure on disk) and "load it just in time" (the skill loads on a match). Isolate stays with Subagents.
- Context windows (user, 24 November 2026): a window shows only the blocks the slide's point needs, each with a label a first-time viewer understands. The chapter's window (`SkillWindow`) holds the instructions as one block that visibly contains its rows (the five procedures, or one line per skill), then the ticket, then what the slide adds. No tool list.
- No customer names on the slides (user, 24 November 2026). Notes name the customer only on the first slide, for the exercise data.
- Scripts come up in "A script runs outside the window" and in the repair. "Deterministic where you can" sits in the Extras. Do in code what needs no model: name it, do not explain it again.
- Evaluation comes up once, on "Build a skill with one agent, test it with another" (on your own tickets). Deeper evaluation is for a later course.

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
- Ticket values: placeholders until the exercises. Concrete values come from the exercise fixtures (`exercises/store/fixtures/` on the `exercises/setup` branch). A value the chapter needs and the fixtures lack is added with Mario, never invented on a slide. Few numbers on a slide (user, 24 November 2026): no order ids, customer ids or case numbers; the ticket text without its order number; round what stays and say "about"; prefer the relative form ("2 weeks after delivery"). The exact values stay in the notes and the cards.
- Candidates, not yet accepted: `[added]` the broken-item procedure as the skill `broken-on-arrival`; `[added]` the refund limit of `policies/payments` as the rule that must always hold; `[added]` a script that checks the days since delivery against the window of `broken-on-arrival`.
- Still wrong at the end: a ticket with several issues puts several investigations, and all their tool results, in one window. Subagents start there; the slides do not say it.

## Names

- Allowed on slides: Anthropic and Agent Skills on the history line of "One procedure per ticket", and in the Extras "Why skills" and "Where skills come from". A screenshot shows names as published.
- Allowed on slides: `SKILL.md`, the front matter fields `name` and `description`, and the folder parts (references, scripts). Generic labels elsewhere: model provider, coding agent, harness.
- Allowed on slides: MCP (an open protocol, which the room knows from the MCP chapter), CLI and API, on "A skill with a CLI can replace an MCP server" only.
- Adoption wording (`research/B.md`): "Anthropic, OpenAI, Microsoft and Google document support", never "every provider".
- Citation line only on a slide with a picture from a source or a specific value or measure. Source names appear there and in the notes.
- The creators' numbers (about 100 tokens per skill, a body under 500 lines) go in the notes only.

## 1. Typed from memory
- **Title**: Typed from memory, one ticket ends two ways
- **Section**: The problem
- **Beat**: what can go wrong
- **Headline**: Typed into each request from memory, the procedure changes with who types it, and so do the resolution and the reply.
- **Visual**: contrast: the same headphones ticket, typed in by two colleagues from memory. Side by side: each typed request, then the resolution and the reply it led to (one refunds at once and the customer keeps the headphones; the other asks for a photo and the headphones back). No order number, no amounts on the slide.
- **Sources**: the policy (a full refund within 30 days of delivery; no photo and no return needed under 150 euro): `exercises/store/fixtures/policies/broken-on-arrival.md`; the procedure: `exercises/procedures/broken-item.md`; the ticket `broken-headphones` (order 4417, 89 euro, ordered 12 February, delivered 3 March): `tickets.json`, `orders.json`, `shipments.json` (branch `origin/exercises/rag-skills`).
- **Open**: the two typed requests and their replies are made up for the slide (the exercise's simple step 2 asks the room to imagine colleagues who type the procedure from memory). `[verify]` with the course model that each typed request leads to the resolution shown; no model run yet.

## 2. The instructions grow
- **Title**: In the instructions, every turn reads all five
- **Section**: The problem
- **Beat**: what can go wrong
- **Headline**: Moved into the instructions, every procedure is read on every turn.
- **Visual**: contrast: the window holds the ticket and the instructions, one block that visibly contains the five procedures; the one this ticket needs is marked, the other four are marked as read on every turn anyway. No tool list, no customer name.
- **Open**: `[verify]` the measured sizes in the notes (five procedures about 1,000 tokens, broken item about 340), measured on the exercise files; no source on this card.

## 3. One procedure per ticket
- **Title**: A skill loads only the procedure a ticket needs
- **Section**: The problem
- **Beat**: solved
- **Headline**: A skill loads each procedure only for the ticket that needs it.
- **Visual**: mechanism: the same window; the instructions block now holds one line per skill instead of five procedures; one procedure enters for this ticket. Caption AGENT SKILLS, one history line (Anthropic, 2025; now an open standard the major providers support). No four moves diagram (user, 24 November 2026).
- **Sources**: Introducing Agent Skills (Anthropic, 2025): https://claude.com/blog/skills; Agent Skills open standard: https://agentskills.io; verified in `research/B.md` (G1).
- **Open**: the history is one line on this slide, with the names (user, 23 November 2026): created by Anthropic in 2025, now an open standard that the other model providers support. The article's cropped screenshot stays in the Extras slide "Why skills". `[verify]` the wording of the adoption: `research/B.md` confirms "Anthropic, OpenAI, Microsoft and Google document support" and warns against "every provider".

## 4. What you get, what you pay
- **Title**: The team's steps load if the description matches
- **Section**: The problem
- **Beat**: goal
- **Headline**: Skills buy the team's steps, and cost a description that must match.
- **Visual**: contrast: WHAT IT PROVIDES and WHAT TO KEEP IN MIND (the wording of the RAG chapter), in Mario's form: three items per column. Each item is a plain statement that continues its heading ("What to keep in mind: you are limited by how well the description matches the ticket"), no sub lines (user, 24 November 2026).
- **Sources**: the refund limit in the notes (100 euro per ticket without approval): `exercises/store/fixtures/policies/payments.md` (branch `origin/exercises/rag-skills`).
- **Open**: `[added]` the three costs, each paid back in Part 2 or Part 3.

## 5. Part 1 divider
- **Title**: How skills work
- **Section**: How skills work
- **Type**: Section divider

## 6. A skill is a folder
- **Title**: A skill is a folder with a SKILL.md
- **Section**: How skills work
- **Beat**: under the hood
- **Headline**: A skill is a folder: SKILL.md, plus scripts and references; the folder lives in the repo or in your home folder.
- **Visual**: example: the folder of the broken-item skill: the real SKILL.md and script, and two reference files made up for the slide (`partner-items.md`, `warranty.md`, marked WHAT IF). Then where the folder lives: in the repo (a project skill, shared with everyone who works in it) or in your home folder (a personal skill, in all your projects). Generic labels, no paths.
- **Sources**: Introducing Agent Skills (Anthropic, 2025): https://claude.com/blog/skills; verified in `research/B.md` (G1: "folders that include instructions, scripts, and resources"). Where skills live, checked 24 November 2026: Agent Skills, How to add skills support to your agent: https://agentskills.io/client-implementation/adding-skills-support ("Project-level (relative to the working directory): Skills specific to a project or repository"; "User-level (relative to the home directory): Skills available across all projects for a given user"; "the Agent Skills specification does not mandate where skill directories live"); Extend Claude with skills (Anthropic): https://code.claude.com/docs/en/skills ("Save it under your home directory to get it in every project, commit it to a repository to share it with everyone who works there").
- **Open**: `references/partner-items.md` and `references/warranty.md` are made up for the slide: the exercise's skill has no references. `partner-items.md` is the rare case of "Rare cases wait outside" (`policies/marketplace.md`); `warranty.md` fits step 4 of the skill ("Tell the customer about the warranty"; `policies/warranty.md`). The place of the folder is a convention of the tools, not part of the standard: the slide says "in the repo" and "in your home folder" and names no path.

## 7. The front matter
- **Title**: SKILL.md opens with a name and a description
- **Section**: How skills work
- **Beat**: under the hood
- **Headline**: SKILL.md opens with front matter: a name and a description.
- **Visual**: example: the real first lines of SKILL.md, the name and description marked; the standard's fields against one tool's extras.
- **Sources**: Agent Skills specification: https://agentskills.io/specification; Extend Claude with skills (Anthropic): https://code.claude.com/docs/en/skills; verified in `research/B.md` (G2).

## 8. Three levels
- **Title**: A skill enters the window in three levels
- **Section**: How skills work
- **Beat**: under the hood
- **Headline**: A skill enters the window in three levels, each when needed.
- **Visual**: mechanism: three levels enter the window: the description always, the body on a match, references and scripts when needed.
- **Sources**: Agent Skills overview (Anthropic): https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview; verified in `research/B.md` (G3).
- **Open**: `[verify]` the measured sizes in the notes (the list with one skill about 140 tokens, the broken-item body about 300), measured on the exercise files; no source on this card.

## 9. A script runs outside the window
- **Title**: Only the script's output enters the window
- **Section**: How skills work
- **Beat**: under the hood
- **Headline**: A script runs outside the window; only its output comes back.
- **Visual**: mechanism: the script runs outside the window; only its output enters.
- **Sources**: Agent Skills overview (Anthropic): https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview; verified in `research/B.md` (G4).

## 10. Part 2 divider
- **Title**: Designing a good skill
- **Section**: Designing a good skill
- **Type**: Section divider

## 11. What and when
- **Title**: Say what the skill does and when to use it
- **Section**: Designing a good skill
- **Beat**: solved
- **Headline**: Describe what the skill does and when to use it.
- **Visual**: contrast: a vague description and one that says what and when; the silent earbud ticket matches only the second.
- **Sources**: Skill authoring best practices (Anthropic): https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices; verified in `research/CD.md` (G1).
- **Open**: `[added]` "one skill per procedure" as a note here, or as a fourth rule of its own (`[verify]` no creators' source yet). The notes say it as a fact of the example only. `[verify]` that the vague description ("Helps with broken items.") does not load on `silent-earbud` with the course model (the skills exercise still checks this); the slide says "may not load".

## 12. Only what it can't know
- **Title**: Write only what the model can't know
- **Section**: Designing a good skill
- **Beat**: solved
- **Headline**: Write only what the model can't know: your steps and format.
- **Visual**: contrast: a body with general advice struck out, and one with only the team's steps and reply format.
- **Sources**: Skill authoring best practices (Anthropic): https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices; verified in `research/CD.md` (G2).
- **Open**: the steps and reply form are the real lines of `solutions/skills/skills/broken-item/SKILL.md`; the general-advice draft on the left is made up for the slide (the notes say so).

## 13. Rare cases wait outside
- **Title**: Move rare cases to references
- **Section**: Designing a good skill
- **Beat**: solved
- **Headline**: Move rare cases to references, so most tickets never read them.
- **Visual**: mechanism: rare cases in a reference file, read only by the ticket that needs it.
- **Sources**: Skill authoring best practices (Anthropic): https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices; verified in `research/CD.md` (G2: references one level deep, unread files cost nothing).
- **Open**: `[verify]` the rare case: items sold by a partner (`policies/marketplace.md`), a what if, since the broken-item skill has no references. The same file, `references/partner-items.md`, is in the folder of "A skill is a folder" (made up there too, with `warranty.md`). The presenter confirms it or names another. The three real tickets are `broken-headphones`, `silent-earbud` and `cracked-vacuum` of `tickets.json`.

## 14. Part 3 divider
- **Title**: When to use a skill, or not
- **Section**: When to use a skill, or not
- **Type**: Section divider

## 15. Always needed stays put
- **Title**: What all tickets need stays in the instructions
- **Section**: When to use a skill, or not
- **Beat**: under the hood
- **Headline**: What every ticket needs stays in the instructions, not in a skill.
- **Visual**: contrast: what every ticket needs, in the instructions; what some tickets need, in a skill.
- **Open**: keep the contrast here, or move it to the end of Part 1 (Mario's contrast slot). `[verify]` no checked source yet; `research/CD.md` (G6, not researched) lists one related line of the Agent Skills overview.

## 16. A skill may not load
- **Title**: A must-hold step can't depend on a skill
- **Section**: When to use a skill, or not
- **Beat**: what can go wrong
- **Headline**: A step that must always hold can't depend on a skill loading.
- **Visual**: example: a step that must hold, skipped when the skill did not load; it belongs in code.
- **Sources**: Extend Claude with skills (Anthropic): https://code.claude.com/docs/en/skills; Agent Skills overview, security considerations (Anthropic): https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview; verified in `research/CD.md` (G4). The refund limit (100 euro per ticket): `exercises/store/fixtures/policies/payments.md`; the refusal of the refund tool: `exercises/store/__init__.py` and `exercises/mcp_servers/actions.py`; the ticket `cracked-vacuum` (order 5150, 189 euro): `tickets.json`, `orders.json` (all on branch `origin/exercises/rag-skills`).
- **Open**: `[added]` the must-hold rule is the refund limit of `policies/payments` (step 6 of the skill), shown on `cracked-vacuum` as a what if: the skill does not load. `[verify]` no model run; the refusal text is the store's own message.

## 17. MCP server or skill
- **Title**: A skill with a CLI can replace an MCP server
- **Section**: When to use a skill, or not
- **Beat**: under the hood
- **Headline**: A skill that tells the agent which CLI commands or API calls to run reaches the same service as an MCP server, without the server and its tool definitions; a server still wins without a shell or when each user signs in.
- **Visual**: contrast: one service (the returns system), reached two ways: MCP server and skill + CLI or API. Four rows, two per click: in the window (all tool definitions / one line per skill), to set up (a server to run and connect / a SKILL.md and the CLI), works in (any client, also a chat app / agents with a shell), signs in as (each user / the keys on the machine). The winning side of each row bold. Takeaway: a shell and one set of keys, a skill with a CLI is enough.
- **Sources**: `research/E-server-or-skill.md`. Code execution with MCP (Anthropic Engineering, 2025): https://www.anthropic.com/engineering/code-execution-with-mcp ("Most MCP clients load all tool definitions upfront directly into context"); How to add skills support to your agent (Agent Skills): https://agentskills.io/client-implementation/adding-skills-support ("Each skill adds roughly 50-100 tokens to the catalog"); Agent Skills overview (Anthropic): https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview (skills run with filesystem and bash; on the API "No network access: Skills cannot make external API calls"); MCP specification 2025-06-18, Authorization: https://modelcontextprotocol.io/specification/2025-06-18/basic/authorization (OAuth 2.1 for HTTP transports; STDIO takes credentials from the environment); MCP specification 2025-06-18, Tools: https://modelcontextprotocol.io/specification/2025-06-18/server/tools (structured results, output schema); Claude Skills are awesome, maybe a bigger deal than MCP (Simon Willison, 2025): https://simonwillison.net/2025/Oct/16/claude-skills/ (skills depend on a filesystem; models know `--help`); What if you don't need MCP at all? (Mario Zechner, 2025): https://mariozechner.at/posts/2025-11-02-what-if-you-dont-need-mcp/; Skills explained (Anthropic, 2026): https://claude.com/blog/skills-explained ("MCP for connectivity, Skills for procedural knowledge"). All checked 24 November 2026. No citation line: the slide shows no number.
- **Open**: `[added]` new slide (user, 24 November 2026). The MCP chapter's "A CLI reaches the same system through a shell" and "Three questions decide if a tool needs a server" already compare a server with a CLI; this slide adds the skill's side, and the notes call back to them. The returns CLI is the MCP chapter's choice for the returns system (a what if in the exercises). Structured results and trust stay in the notes.

## 18. Four questions
- **Title**: Four questions decide if it belongs in a skill
- **Section**: When to use a skill, or not
- **Beat**: solved
- **Headline**: Four questions decide if know-how belongs in a skill.
- **Visual**: words: four questions as a small decision flow, in Mario's form.

## 19. Back to the ticket
- **Title**: Back to the ticket: both follow the procedure
- **Section**: When to use a skill, or not
- **Beat**: solved
- **Headline**: Back to the ticket: both tickets follow the team's procedure.
- **Visual**: callback: both tickets, the headphones and the silent earbud, follow the same steps and reply form. Rounded values on the slide (about 90 and about 60 euro, 2 weeks and 1 week after delivery); the exact values in the notes.
- **Sources**: the values of `broken-headphones` (order 4417, delivered 3 March, 15 days, refund 89 euro) and `silent-earbud` (order 5144, delivered 9 March, 9 days, refund 59 euro): the fixtures and the trainer notes of `exercises/skills_exercises.md`; the limits: `policies/broken-on-arrival.md`, `policies/payments.md` (branch `origin/exercises/rag-skills`).
- **Open**: the script is `refund_facts.py` of the solution skill. `[verify]` with the course model that the solution agent reaches both resolutions, and the same steps and form on three runs of each (the notes say so); the replies on the slide show the team's form, not a recorded run.

## 20. Test with another agent
- **Title**: Build a skill with one agent, test it with another
- **Section**: When to use a skill, or not
- **Beat**: solved
- **Headline**: Build a skill with one agent from how you handled your own tickets, and test it with a second, fresh agent on those tickets.
- **Visual**: mechanism: your own tickets and how you handled them go to one agent, which helps you write SKILL.md; a second, fresh agent gets only the skill and one ticket; where it guesses, the skill is unclear; fix that line and run again. No ticket ids on the slide.
- **Sources**: Skill authoring best practices (Anthropic): https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices ("Work with one instance of Claude ('Claude A') to create a Skill that is used by other instances ('Claude B')"; "Give Claude B (with the Skill loaded) actual tasks, not test scenarios"); verified in `research/CD.md` (G3). Agent Skills, Best practices for skill creators: https://agentskills.io/skill-creation/best-practices ("Complete a real task in conversation with an agent, providing context, corrections, and preferences along the way. Then extract the reusable pattern into a skill."; "Run the skill against real tasks"), checked 24 November 2026. No citation line: the slide shows no quote or number.
- **Open**: `[speaker: name the later course on evaluation]`. The ticket is `cracked-vacuum`, as in advanced exercise C; the guessed step (must the item come back?) is a what if, `[verify]` with the course model.

## 21. What to remember about skills
- **Title**: What to remember about skills
- **Section**: What to remember
- **Beat**: remember
- **Headline**: A skill brings in the team's procedure only when a ticket needs it.
- **Visual**: anchor: four takeaways, each with a small drawing from the chapter.
- **Open**: `[added]` the takeaway order follows Mario's Subagents slide. The last Bridge names the medium exercise of `exercises/skills_exercises.md` (broken-headphones and the kettle ticket), then Subagents in the notes only.

## 22. Extras divider
- **Title**: Extras
- **Section**: Extras
- **Type**: Section divider

## 23. Why skills
- **Title**: Agents needed a portable way to carry expertise
- **Section**: Extras
- **Beat**: under the hood
- **Headline**: General agents needed a portable way to carry a team's expertise.
- **Visual**: evidence: the provider's 2025 article, its sentence on portable expertise underlined (`/images/skills/05-why-skills.png`).
- **Sources**: Equipping agents for the real world with Agent Skills (Anthropic Engineering, 2025): https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills; verified in `research/B.md` (G1, and section 4 for the screenshot).

## 24. Where skills come from
- **Title**: One provider's skills became an open standard
- **Section**: Extras
- **Beat**: under the hood
- **Headline**: Skills began at one provider in 2025 and are now an open standard.
- **Visual**: contrast: one provider's launch, then the open standard, then the four providers that document it.
- **Sources**: Introducing Agent Skills (Anthropic, 2025): https://claude.com/blog/skills; https://agentskills.io; https://agentskills.io/specification (two required fields); provider docs https://learn.chatgpt.com/docs/build-skills, https://code.visualstudio.com/docs/copilot/customization/agent-skills, https://geminicli.com/docs/cli/skills/; verified in `research/B.md` (G1, G2).

## 25. Deterministic where you can
- **Title**: A script gives the same count every run
- **Section**: Extras
- **Beat**: under the hood
- **Headline**: A step in words can come out different; as a script, it can't.
- **Visual**: contrast: the step "count the days since delivery" run three times in words (one run counts from the order date) and three times as `refund_facts.py` (the same answer). Weeks on the slide, rounded (about 2 weeks; about 5 weeks, past the limit); the exact days in the notes.
- **Sources**: Equipping agents for the real world with Agent Skills (Anthropic Engineering, 2025): https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills; verified in `research/B.md` (G4: "because code is deterministic"). Skill authoring best practices (Anthropic): https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices, "Prefer scripts for deterministic operations" and the low-freedom bullets, checked 23 November 2026. Values: order 4417 (placed 12 February 2026), delivered 3 March, today 18 March, from the fixtures; the policy `broken-on-arrival` counts 30 days from delivery.
- **Open**: `[verify]` with the course model that a run in words can count from the order date. Until then the notes call the wrong run an illustration, not a measured result.

## 26. Progressive disclosure table
- **Title**: The provider's numbers for each level
- **Section**: Extras
- **Beat**: under the hood
- **Headline**: The provider's own table gives the size and timing of each level.
- **Visual**: evidence: the provider's table of the three levels, cropped to the table (`/images/skills/skill-levels.png`).
- **Sources**: The table image: Equipping agents for the real world with Agent Skills (Anthropic Engineering, 2025): https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills (image source recorded in commit af2a134; the article's text says the bundled context is "effectively unbounded", checked 23 November 2026; the table's asterisk has no footnote). Agent Skills overview (Anthropic): https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview; verified in `research/B.md` (G3).
