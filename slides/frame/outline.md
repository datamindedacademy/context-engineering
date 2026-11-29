# Context engineering: the frame around the chapters

Outline of the frame slides only: the slides around the chapters, not inside one. One `## N.` card per slide; the page for card N is `pages/NN-slug.md` with `outline: N`, and its speaker notes are `notes/NN-slug.md`, the only copy of what the speaker says. Drawings are components in `components/frame/`. Images go in `public/images/frame/`. Written on 27 November 2026 (feedback round 2, "General" in `slides/ACTION-POINTS.md`).

The frame has no `slides.md` of its own, because its slides sit in three places in the deck. `slides/slides.md` and two part files import the pages:

| Where in the deck | Imported by | Cards |
| --- | --- | --- |
| After the cover | `slides/slides.md` | 1 |
| Between the Introduction and RAG (day 1) | `parts/07-workshop-setup.md` | 2, 3 |
| After the Subagents chapter (day 2), the end of the course | `parts/08-conclusions.md` | 4, 5 |

One frame slide is not in `pages/`: the course overview. It is the first slide of `parts/01-introduction.md`, because it is also the Introduction's chapter divider and carries the Introduction's chapter notes in its HTML comment (see "Outside pages/" at the end).

## The story

**Question.** Who teaches, what do the two days hold, what do you need to run the exercises, and what do you take home from all four technologies?

**Big idea.** Four technologies, one context window: each one controls one part of it, and you choose between them by what the step needs.

**Promise.** After the conclusions, you can name the part of the window each technology controls, and choose one for a need of your own agent, with the cheaper choice it competes with.

The frame does not follow the pattern of a technology chapter. It opens the course (trainers, overview), sets up the exercises before the first one (the repository, Agno), and closes the course (one recap picture, one decision table).

## Voice

As in the chapters (`slides/COURSE-BRIEF.md`): spoken, plain, short sentences, second person. The terms of `slides/RUNNING-EXAMPLE.md`, word for word. The move names: load it just in time, write it outside, shrink what is there, isolate it.

## Names

- The technology names (RAG, MCP, Skills, Subagents) are allowed: the frame is about the four of them.
- Agno is named on the Agno slide: an approved exception to the brief's rule on product names (user, 27 November 2026). Its names on the slide (`system_message=`, `Toolkit`, `knowledge=`, `Knowledge`, `skills=`, `Skills`, `MCPTools`, `Agent`) are checked against the exercise code (`exercises/*/agent.py`, `exercises/*/hints.md`, `exercises/2-mcp/README.md`, `exercises/4-subagents/README.md`).
- GitHub Codespaces and VS Code are named on the setup slide, because the room uses them.

## Testing

"Test it on your own tickets" is said two times in the deck: in the Introduction ("For every move: measure the change") and on the last line of "When to use what" (card 5). No other frame slide says it.

## 1. Trainers
- **Title**: Your trainers
- **Section**: Opening
- **Beat**: who teaches
- **Headline**: Ege and Mario teach the course.
- **Visual**: two columns, one per trainer, in the form of the speaker slide of the Agentic AI in production deck: a tall rounded portrait (head and shoulders, `public/images/frame/ege-ozan-ozyedek.jpg`, `mario-massimetti.jpg`), the name, the role line (Data & AI engineer · Dataminded), and three fact rows with small labels, one line each: ROLE (Agentic AI engineering; Platform engineering), BACKGROUND, IN THIS COURSE. No fun fact (presenter).
- **Component**: FrameTrainers
- **Open**: none. Pictures and facts supplied by the presenter (30 November 2026).

## 2. Workshop setup
- **Title**: Workshop setup
- **Section**: Workshop setup (between the Introduction and RAG)
- **Beat**: the exercises run
- **Headline**: Open the repository in Codespaces with options (the badge or New with options, the only page that asks for the key), fill in the OpenRouter key, check that the agent runs, and open the viewer.
- **Visual**: the path drawn, a few words per step (29 November 2026): left, the repository as a QR code of its URL (checked to decode to exactly that URL) with the URL under it; right, a two by two grid of four numbered steps: 1 open it in Codespaces (the buttons Code, then New with options), 2 paste the OpenRouter key (the MODEL_API_KEY field, then Create codespace), 3 choose Allow (the button), 4 check that it runs (the three commands in a pale monospace box), 5 open the viewer (`runs/view.html`). The step numbers have the style of the exercise slides. What each step does is in the notes. No clicks: the slide stays up while the room works.
- **Sources**: the root `README.md` ("Getting started in GitHub Codespaces"), `exercises/README.md` ("Run an agent", "See what the model read"), `.devcontainer/devcontainer.json` (the `MODEL_API_KEY` secret), `.devcontainer/setup.sh`, `.vscode/tasks.json`; recommended secrets show only on the "New with options" page: https://docs.github.com/en/codespaces/setting-up-your-project-for-codespaces/configuring-dev-containers/specifying-recommended-secrets-for-a-repository
- **Component**: FrameSetup
- **Open**: `[speaker]` where the API key comes from (trainers or each participant's own OpenRouter account; `exercises/ACTION-POINTS.md`, Setup). `[verify]` that `runs/view.html` opens from a Codespace (same file).

## 3. Agno
- **Title**: The exercises build the support agent with Agno
- **Section**: Workshop setup
- **Beat**: what the code is made of
- **Headline**: The exercises build the support agent with Agno, and each term of the course has a name in it.
- **Visual**: left, the real `Agent(...)` call of `exercises/1-rag/agent.py`, as a code block. Right, a table from the course's terms to Agno's names: instructions to `system_message=`; tool to a function or a `Toolkit` (its docstring is the description); search to `knowledge=`, or your own search function as a tool (from EX 4 on); skill to `skills=`; MCP server to `MCPTools(...)`; subagent to an `Agent` inside a tool. Since 29 November 2026 the table has no grey sub lines (they are in the notes), and the two lines of the code that the table names (`system_message=`, `tools=`) are marked: they stay full ink, the rest of the code fades, and their two rows sit on a pale violet band. No clicks.
- **Sources**: `exercises/README.md` ("Agno in one minute"), `exercises/*/agent.py`, `exercises/1-rag/hints.md` (EX 3), `exercises/3-skills/hints.md` (EX 2), `exercises/2-mcp/README.md` (EX 1), `exercises/4-subagents/README.md` (the `investigate` tool), https://docs.agno.com
- **Component**: FrameAgno

## 4. Final recap
- **Title**: Each technology controls one part of the window
- **Section**: Conclusions (after "What to remember about subagents")
- **Beat**: the course in one picture
- **Headline**: Each technology controls one part of the context window; context engineering is the right information, at the right time, in the right amount.
- **Visual**: the context window (DgWindow), filled from the floor up: instructions, tool list, ticket, then the passages, the procedure and the findings. Beside it, one row per technology with an arrow to its part of the window: the name, what it puts in the window, and its moves by name in the accent colour (no small four moves drawings: too small to read, review of 27 November 2026). RAG: the passages, found by meaning with embeddings (load it just in time). MCP: the tool list, few tools and small results (load it just in time). Skills: the procedure, only when a ticket needs it (write it outside, load it just in time). Subagents: the findings, the reading in its own window (isolate it). One click per technology, in chapter order, then the line on context engineering.
- **Component**: FrameRecap

## 5. When to use what
- **Title**: When to use what
- **Section**: Conclusions
- **Beat**: choose
- **Headline**: Each technology has a need it fits, a cheaper choice for the other cases, and a cost; test each choice on your own tickets.
- **Visual**: one table, one row per technology (RAG, MCP, Skills, Subagents): use it when, not when (with the alternative in bold), what it costs. At most two lines per column, each a plain claim that reads without the notes. Since 30 November 2026 the RAG row reads "domain knowledge, found by what it means" and "general rules: the instructions" (the redesign of RAG 19: no stable against changing documents). One row per click, then the test line in violet serif.
- **Sources**: the four decision flows: RAG "Three questions decide if you need an index" (`rag/extras/`), MCP "Three questions decide if a tool needs a server" (`parts/05-mcp.md`), Skills "Four questions decide if it belongs in a skill" (`skills/extras/`), Subagents "Four questions decide if work goes to a subagent" (`parts/03-subagents.md`); the costs from each chapter's trade-off slide ("What RAG gives you and what it depends on", "The team's steps load if the description matches", "Isolation buys a clean context, and costs a handoff") and the MCP flow's "A server costs".
- **Component**: FrameWhenToUse
- **Open**: `[speaker]` the name of the later course on agent evaluation; the Bridge to the close of the course.

## Outside pages/

### Course overview (the first slide of `parts/01-introduction.md`)
- **Title**: Over two days, we cover four technologies that control the context window
- **Section**: Opening, and the Introduction's chapter divider
- **Beat**: the map of the two days
- **Headline**: Over two days, four technologies that control the context window; we start with the Introduction.
- **Visual**: the timeline of the course opening (co-timeline, slide class `ce`): Day 1 Introduction, RAG, MCP; Day 2 Recap of day 1, Skills, Subagents, Conclusions. The frame chapters are muted with a hollow dot. The Introduction is violet, with a violet dot and the pill "we start here". No clicks.
- **Component**: FrameOverview
- **Notes**: inline, in the slide's HTML comment: the overview first, then the Introduction's chapter notes, unchanged. The page has no `notes:` key, because a notes file would replace the comment.
