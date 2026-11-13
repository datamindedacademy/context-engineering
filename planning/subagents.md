# Subagents chapter: source material and draft outline

Working notes for `slides/parts/03-subagents.md` (Day 1, 1h, owner Mario). Not course content.

## 1. What Dataminded already has

### Directly reusable (highest value first)

| # | Asset | What's in it for us | Where |
|---|---|---|---|
| A | **DEME AI Workshop, Block II "Subagents & development workflows"** (Ege, Jan, Sep 2026) | ~15 Slidev slides in **the same Dm theme as this repo**: context-bloat motivation, subagent-context diagram, lead + subagents (Anthropic research system), "give it a bounded assignment" prompt, skill = procedure / subagent = worker, six workflow patterns, Google Research scaling study (finance +57–81% vs planning −39–70%), "where subagents help / keep the work together" table, "compare it with one agent" rubric (quality/time/cost). Speaker notes carry sources and caveats. Also covers plugin distribution, which we don't need. | `github.com/datamindedacademy/demegroup-ai-workshop` → `slides/parts/block-2-subagents-development.md`, images in `slides/public/images/block2/` |
| B | **DEME Exercise 2: ship a reviewer** | Skill `change-review` delegates to subagent `dbt-reviewer` (read-only tools, verdict + evidence output). Local files only, no Databricks needed. Has a checker (`just check 2`), "done when" list, and a **cost challenge: delegated vs direct review from `/clear`**. Packaging-as-plugin part could be dropped for us. | same repo → `exercises/2-distribution/`, `solutions/2-distribution/` |
| C | **Agent Skills for Data Practitioners workshop, stage 2 "Add subagents"** (Jan, Ege, Jesús) | Three tracks, each grows a skill into a fan-out: `failure-triage` (one subagent per failed DAG → incident summary), `multi-panel-report`, `remediate-products`. Good teaching lines: "one failure: inline; many: fan out, then synthesize", "your conversation holds verdicts, not raw logs", and a **cheapest-passing-run challenge** (tight brief, compact return, smaller model for workers, exact output spec). Depends on Conveyor Airflow for the DE track. | `github.com/datamindedacademy/agent-skills-workshop` → `exercises/*/2-subagents/`, `solutions/*/2-subagents/` |
| D | **TechEx S2E10 "Building an AI Agent with Subagents and Skills"** (Jesús, Jonny, 32 min) | Arete demo. 17:23–29:44 covers: fresh context window per subagent, main agent writes the brief, only the output comes back, debugging with ctrl+O, Haiku/Sonnet for subagents and Opus for the main thread, skills (in-context phases) vs agents (side work that shouldn't derail the conversation). Good 2–3 min clip candidate. | [hub](https://hub.knowledge.dataminded.com/publications/techex/season-2/building-an-ai-agent-with-subagents-and-skills/) · [YouTube](https://www.youtube.com/watch?v=KExht8wZ2Ng) · [transcript](https://share.transistor.fm/s/17aa48a1/transcript.txt) |
| E | **Arete** (Jesús) | Real subagent definitions to show on a slide: `agents/researcher.md` (model: haiku, input/output contract, repo vs web mode), `architect.md`, `teacher.md`. | `github.com/jesgarram/arete` |
| F | **"Applied Context Engineering: Skills (and a bit more)"** deck (Jesús; H&B Mar 2026, client Jun 2026, Academy Aug 2026) | "Advanced concepts" section: "The best friend of an agent is a subagent", "subagent spec ≈ skill spec", workflow patterns, "share context by communicating, not communicate by sharing context" (Phil Schmid), file system as context (Manus), compaction. Mostly image slides with source links. | Drive: [H&B deck](https://docs.google.com/presentation/d/1UHfS8vc671YklVzVI5jj34ZCvVMNFDUEkiHrgdlPTK8/edit), [client deck](https://docs.google.com/presentation/d/1ajwmPbflPr1cWgrFFpBHe_jOF-3pgduh0SUTytu93BA/edit), H&B [recording](https://drive.google.com/file/d/1I1qQr-2EhugUH3LpU0LykCLTE8ie-WOe/view) |

### Production case material (internal, anonymise before use)

| Asset | Relevance |
|---|---|
| **imec Atlas F&B** (Jesús, Ege, May 2026) | Only real production subagent we have: a slide-analysis subagent on a smaller multimodal model so **slide images never enter the main agent context**. Also: "one message has multiple ramifications" (fan-out under load), Phoenix traces for observability. Slide content is mostly images; details are in the recording/transcript. [slides](https://docs.google.com/presentation/d/18R7Z8VXjkcdbKWdjb50Vzs14W4yhfII2OmEY6vreSdM/edit) · [transcript](https://docs.google.com/document/d/1XW1TeydszzulWCQvpZ3JtFvbDrxAqZqh-U2YxRJYGT8/edit) |
| **Agents in Production course** (lead: Jesús) | Adjacent: "one message fanning out into many calls", cost limits, permissions enforced outside the LLM. Link, don't duplicate. |

### Secondary / background

- TechEx S2E9 "From Prompts to Agents" (Jesús): PR-review skill that **forks context** (`context: fork`). Overlaps with the Skills chapter.
- TechEx S2 "AI Workflows in Agno": deterministic multi-agent workflows; a non-Claude-Code angle.
- Slack-shared: Dex Horthy, "No Vibes Allowed" ("sub-agents are context forks, not job titles"; quality drops around 40% context fill; 16 replies in #learning). Uber "efficient software factory" (more subagents on smaller models = biggest token-cost lever, #new-waters-agentic-ai).
- Cheatsheet in agent-skills-workshop: `context: fork` and `agent:` frontmatter fields.

### External sources our decks already cite

- Anthropic: [building effective agents](https://www.anthropic.com/engineering/building-effective-agents), [multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system), [effective context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents), [session management & 1M context](https://claude.com/blog/using-claude-code-session-management-and-1m-context), [subagents in Claude Code](https://claude.com/blog/subagents-in-claude-code), [dynamic workflows](https://claude.com/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code), [sub-agents docs](https://code.claude.com/docs/en/sub-agents)
- Phil Schmid, [context engineering part 2](https://www.philschmid.de/context-engineering-part-2) · Manus, [context engineering lessons](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus) · Lance Martin, [context engineering categories](https://rlancemartin.github.io/2025/06/23/context_engineering)
- Google Research, [towards a science of scaling agent systems](https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/)

### People

- **Jesús García Ramírez**: Arete, the H&B/client decks, imec Atlas, lead of Agents in Production.
- **Ege Ozan Özyedek, Jan Vanbuel**: DEME Block II and Exercise 2, agent-skills workshop. Ege also owns our Intro and Skills chapters, so coordinate overlap with him.

## 2. Draft outline (60 min), for discussion

> Superseded by the drafted slides in `slides/parts/03-subagents.md`: 30 min theory along problem → mechanism → four consequences → judgement, with one running example (pipeline triage). Kept below for reference.

Thread: *a subagent is a context boundary, not a teammate.* The production question is where to put that boundary and what crosses it.

| Min | Block | Content | Reuse |
|---|---|---|---|
| 0–7 | **Demo first** | Bounded side task (repo research or a review) done once inline and once delegated. Show the brief going out, the report coming back, ctrl+O into the subagent. | A (demo slide), D/E |
| 7–15 | **Why: isolation** | The main thread needs a verdict and evidence, not 40 file reads. Context bloat → separate context. "Context forks, not job titles." Tie back to context rot from the Intro. | A (two Anthropic figures), Horthy |
| 15–23 | **Anatomy** | Fresh window, own loop, own tools, own model. Brief in, report out. Subagent spec ≈ skill spec. Skill = procedure, subagent = worker. **For builders: under the hood it's a tool call that runs another agent loop** (one slide with Agent SDK or plain-loop pseudocode). | A, E (`researcher.md`), F |
| 23–30 | **Designing the boundary** | The brief: task, original inputs (not a summary that can hide the defect), constraints, return contract (structured verdict). Read-only tools enforced by the harness, not the prompt. Cheap workers, capable synthesizer. | A ("bounded assignment"), C (failure-triage prompt + JSON), D (model choice) |
| 30–35 | **Patterns and when not to** | Fan-out/synthesize as the default, plus the other five patterns at a glance. Google study: parallel helps, sequential hurts. Delegate vs keep-together table. More agents ≠ lower cost. | A |
| 35–40 | **Production lens** | Anonymised imec case (multimodal subagent keeps images out of main context). Observability (traces per subagent), cost of fan-out under load, debugging. Pointer to Agents in Production. | imec F&B |
| 40–60 | **Exercise + debrief** | Adapt DEME Ex. 2 without the plugin packaging: write a reviewer subagent + skill that delegates, then the **cost/coverage challenge: delegated vs direct**. Debrief on whether delegation paid off. | B (or C's `failure-triage`) |

## 3. Exercise (decided: yes, ~20 min)

Budget: ~15 min hands-on + ~5 min debrief. That leaves ~40 min for content, so the outline above stays as is.

Constraints from this repo today: Codespaces devcontainer with Python 3.14 + uv only (no Claude Code feature yet, credentials undecided), no shared course dataset, Skills exercise not written yet.

### Options

| Option | Pattern shown | Fits 15 min? | Infra | Verdict |
|---|---|---|---|---|
| **1. Port DEME Ex. 2** (reviewer subagent on a diff) | Single delegation, read-only reviewer | Only without plugin packaging, and the planted defects depend on DEME's marine dbt project, which we'd have to rebuild and rename | None | Good lesson, expensive to port, isolation benefit is less visible with one subagent |
| **2. Port agent-skills `failure-triage` to static logs** | Fan-out, synthesize | Yes, with TODO skeletons | None once logs are local files | **Recommended** |
| **3. Extend the Skills-chapter exercise** ("grow your skill into a fan-out", like the agent-skills workshop) | Fan-out on top of the participant's own skill | Depends on Ege's exercise | Whatever Skills uses | Nicest story, but blocked until Skills is designed. Option 2 can be reshaped into this later |

### Recommended design: "What broke last night?"

Why this one: it makes every point from the content blocks visible in one run. Parallel dispatch shows in the UI, the main context holds verdicts instead of logs (checkable with `/context`), and a planted **shared root cause** across two failures is something only the parent can see, which motivates the synthesis step. Incident triage is also a realistic production agent job.

**Starter files** (`exercises/subagents/`):

- `logs/`: 5 pipeline runs, 3 failed, 2 green. Each log is a few thousand lines of realistic noise. Two failures share an upstream cause (for example, a renamed source column); one is independent (for example, out of memory).
- `.claude/agents/log-diagnoser.md`, skeleton with TODOs: `description` (when the parent should delegate), `tools` (read-only: Read, Grep), `model` (a small one), and the **return contract** (JSON: run, failed step, root cause, evidence line, severity).
- `.claude/skills/triage/SKILL.md`, skeleton with TODOs: find failed runs, **one subagent per failure in a single message**, pass the log path (not a summary), synthesize a ranked summary and call out shared causes.
- `check.py`: structural checker (frontmatter fields present, `Agent` allowed, read-only tools).

**Steps:**

1. Baseline (3 min): fresh session, ask "what broke last night?" with no skill. Note `/cost` and `/context`.
2. Fill the TODOs (8 min).
3. `/clear`, run again, note `/cost` and `/context` (4 min).

**Done when:**

- Three subagents are dispatched visibly in parallel.
- The main context holds three verdicts, not raw logs.
- The summary names the shared root cause.
- The subagent cannot edit files.

**Stretch goals:**

- Cheapest passing run (from the agent-skills workshop).
- Hand the subagent a summary instead of the log and watch it miss the evidence.
- *Build it yourself*: the same fan-out in ~40 lines with the Claude Agent SDK.

**Debrief (5 min):**

- Did delegation cost more or less than the baseline, and why?
- What did the parent see that no subagent could?
- When would you *not* fan out here (one failure, so inline)?

## 4. Open questions

1. **Exercise base:** see section 3; recommended option 2.
2. **Claude Code only, or also "build it yourself"?** The audience wants to ship their own agents, so a slide (or the demo) showing a subagent in the Agent SDK or a raw loop could be what makes it transfer.
3. **Overlap with Skills (Ege):** `context: fork` and skills that orchestrate subagents sit at the boundary. Decide who covers what.
4. **Scope of "multi-agent":** do peers, agent teams and long-running orchestration stay out (stick to the parent-child subagent) or get a slide?
5. **Exercise base:** DEME reviewer (local files, no infra, client-themed dataset to rename) vs agent-skills `failure-triage` (needs Conveyor Airflow) vs something new on this course's own dataset.
