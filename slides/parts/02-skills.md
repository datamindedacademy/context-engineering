---
layout: section
class: course-divider
title: "Skills"
---

<p class="section-index">Day 1</p>

# Skills

<!--
Owner: Ege. Talk time: about 30 minutes.
Chapter 2: Skills. 18 content slides after this divider. No appendix.
The line of argument, one step per slide:
1. The cost: procedures in the instruction file are paid by every task (hook: six named procedures, and a rename that needs none). Typing them in every prompt is no better.
2. What a skill is: a folder with SKILL.md, a name and a description. The PDF skill from Anthropic is the running example.
3. Progressive disclosure, motivated by the RAG-MCP evidence (fewer descriptions in the window, better tool choice; moved here from the Introduction): the description first, the instructions when the task matches, other files only when needed. The six procedures of the hook now cost six descriptions.
4. What goes in natural language and what goes in a script.
5. How to write a good skill, a real example, trust, and the close that bridges to Subagents.
Running example: the PDF skill (https://github.com/anthropics/skills/tree/main/skills/pdf).
Questions to the room in this chapter: none. Questions in the notes are for the speaker to answer.
The slides that were cut are listed in a comment at the end of this file, with the reason for each.
Bridge: "Let us start with a file you already have: the instruction file."
-->

---
layout: default
class: ce
label: "Skills"
---

# An instruction file grows until every task pays for every procedure

<div class="ce-visual">
<CeDiagram :height="316" label="CLAUDE.md, in the window for every task, holds six procedures as long bars: how to review a pull request, how to write release notes, how to fill in a PDF form, how to run a database migration, how to deploy to staging, how to triage a bug report. Below, the request: rename a variable.">
  <text class="ce-d-lane" x="0" y="14">CLAUDE.md, in the window for every task</text>
  <rect class="cs-proc" x="0" y="26" width="760" height="32" rx="6" />
  <text class="cs-on" x="16" y="42">How to review a pull request</text>
  <rect class="cs-proc" x="0" y="64" width="780" height="32" rx="6" />
  <text class="cs-on" x="16" y="80">How to write release notes</text>
  <rect class="cs-proc" x="0" y="102" width="868" height="32" rx="6" />
  <text class="cs-on" x="16" y="118">How to fill in a PDF form</text>
  <rect class="cs-proc" x="0" y="140" width="820" height="32" rx="6" />
  <text class="cs-on" x="16" y="156">How to run a database migration</text>
  <rect class="cs-proc" x="0" y="178" width="700" height="32" rx="6" />
  <text class="cs-on" x="16" y="194">How to deploy to staging</text>
  <rect class="cs-proc" x="0" y="216" width="740" height="32" rx="6" />
  <text class="cs-on" x="16" y="232">How to triage a bug report</text>
  <text class="ce-d-lane" x="0" y="274">Your request</text>
  <rect class="cs-req" x="0" y="284" width="300" height="32" rx="6" />
  <text class="cs-on" x="16" y="300">Rename a variable</text>
</CeDiagram>
</div>

<div class="ce-source"><b>Illustrative:</b> an invented instruction file; bar lengths are not measured.</div>

<!--
S-02 (A1 hook, first content slide)
The file is the instruction file from I-24, now six months older. Each time the team repeated a task, someone added the procedure: how to review a pull request, how to write release notes, how to fill in a PDF form, how to run a database migration, how to deploy to staging, how to triage a bug report.
Each section was added for a good reason. Together they are in the window for a task that needs none of them. This is the confusion failure from I-15, and it costs tokens on every step.
Point at the six navy bars, then at the red one: the procedures are large, the task is small.
Say, do not ask: "Which of these six procedures does a rename need? None. And it pays for all six, on every step."
The bar lengths are invented. Each bar stands for a procedure of one to two thousand tokens.
Bridge: "So why did the procedures go in this file? Because the other place to put them is worse."
-->

---
layout: default
class: ce
label: "Skills · The problem"
---

# Today a repeated procedure goes in every prompt or in the instruction file

<div class="ce-visual">
<div class="ce-cols c2">
  <div class="ce-panel">
    <p class="ce-k">✗ In every prompt</p>
    <p>You type the steps again for each pull request review, release note or PDF form.</p>
    <p class="ce-note">Costs your time. A step you forget, the agent does not know.</p>
  </div>
  <div class="ce-panel">
    <p class="ce-k">✗ In the instruction file</p>
    <p>The agent reads the steps at the start of every session, for every task.</p>
    <p class="ce-note">Costs tokens on every task, also on a rename.</p>
  </div>
</div>
</div>

<!--
S-03 (A5), the motivation
A skill is useful for repetitive tasks: a task you do often, with steps that are the same each time. Today the procedure for such a task has two homes.
Left: you type it into the prompt each time. It costs your time, and the result depends on what you remember to say. Forget one step and the agent does not know it.
Right: you write it once in the instruction file. Now you do not forget it, but it costs tokens on every task, also on tasks that do not need it, as the hook showed.
A skill is a third place: on disk, until a task needs it. It takes the good part of each: written once, like the instruction file, and loaded only when the task needs it, like a prompt.
Bridge: "Here is where that third place sits in the picture of the window."
-->

---
layout: default
class: ce
label: "Skills · The problem"
---

# Skills move procedures out of the fixed part

<div class="ce-visual">
<CeContextWindow
  preset="budget"
  :highlight="['instructions', 'skills']"
  :items="[
    { label: 'Procedures', shape: 'file', into: 'instructions', arrow: 'out', arrowLabel: 'move out' },
  ]"
/>
</div>

<!--
S-01 (A4 map seam)
Seam slide. This is the budget from I-17 with the two parts that this chapter changes. The instruction files get shorter. The skills part is the small price for that: one short entry per skill.
This is the select move from I-27: a procedure waits outside the window until a task needs it. Keep the content outside the window and put a short reference to it inside.
Bridge: "What is a skill on disk? A folder."
-->

---
layout: default
class: ce
label: "Skills · Loading"
---

# A skill is a folder with a SKILL.md file and the files it needs

<div class="ce-visual">
<p class="ce-codelabel">Folder · anthropics/skills</p>

```text {2|3-4|6-9}
pdf/
├── SKILL.md       name, description, instructions
├── FORMS.md       how to fill in a form
├── REFERENCE.md   advanced features and troubleshooting
├── LICENSE.txt
└── scripts/       8 scripts for form filling
    ├── extract_form_field_info.py
    ├── fill_fillable_fields.py
    └── ...
```

</div>

<div class="ce-source"><cite>Source: Anthropic, <a href="https://github.com/anthropics/skills/tree/main/skills/pdf">anthropics/skills, skills/pdf</a> (read November 2026)</cite></div>

<!--
S-04, S-05, S-06 (merged)
"A skill is a directory containing a SKILL.md file." (Anthropic). No new runtime and no new protocol: files in a folder. Anthropic compares it to an onboarding guide for a new colleague: the procedure, the reference material and the tools for one kind of task.
This skill is the example for the whole chapter.
Clicks, with the four terms said aloud:
1. SKILL.md: the skill metadata (name and description, in the frontmatter) and the instructions (the body).
2. FORMS.md and REFERENCE.md: resources. Form filling is a separate case, so its instructions are in a separate file. That keeps SKILL.md short.
3. scripts/: code in the skill that the agent runs.
Verified against the repository (17 November 2026): SKILL.md, FORMS.md, REFERENCE.md, LICENSE.txt and scripts/ with 8 Python files. Anthropic's article figures still show the older names forms.md and reference.md.
Source: https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills · https://github.com/anthropics/skills
Bridge: "Open SKILL.md. The first lines are the most important ones."
-->

---
layout: default
class: ce
label: "Skills · Loading"
---

# SKILL.md starts with a name and a description of when to use it

<div class="ce-visual">
<p class="ce-codelabel">pdf/SKILL.md · 314 lines on disk</p>

```md {1-6|7-8}
---
name: pdf
description: Use this skill whenever the user wants to do
  anything with PDF files. ... If the user mentions a .pdf
  file or asks to produce one, use this skill.
---
# PDF Processing Guide
...
```

</div>

<div class="ce-source"><cite>Source: Anthropic, <a href="https://github.com/anthropics/skills/blob/main/skills/pdf/SKILL.md">pdf/SKILL.md</a> · <a href="https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview">Agent Skills overview</a></cite></div>

<!--
S-07
The description says what the skill does and when to use it. Until a task matches, the agent sees only the name and description: these lines are all it sees until it decides to open the skill. The 300 lines below are on disk, not in the window.
Clicks: the frontmatter first, then the body.
Limits: name at most 64 characters, description at most 1,024 characters.
Verified: this is the real description, shortened at "...". The removed part lists the tasks: reading or extracting text and tables, merging, splitting, rotating pages, watermarks, creating PDFs, filling PDF forms, encryption, extracting images, OCR. The real frontmatter also has a line "license: Complete terms in LICENSE.txt", left out here to fit the slide.
Source: https://github.com/anthropics/skills/blob/main/skills/pdf/SKILL.md · https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
Bridge: "Why keep the rest out of the window? A study on tools measured what extra descriptions cost."
-->

---
layout: default
class: ce
label: "Skills · Loading"
---

# Fewer tool descriptions in the window tripled the accuracy of tool choice

<div class="ce-visual">
<CeBarChart
  title="Tool selection accuracy"
  unit="%"
  :max="100"
  :height="310"
  values="all"
  :bars="[
    { label: 'All tool descriptions\nin the prompt', value: 13.62 },
    { label: 'Only the relevant\ntool descriptions', value: 43.13, key: true },
  ]"
/>
</div>

<div class="ce-source"><cite>Source: Gan and Sun, <a href="https://arxiv.org/abs/2505.03275">RAG-MCP</a> (2025), Table 1</cite></div>

<!--
Why keep the body of SKILL.md out of the window until a task needs it? Because extra descriptions in the window cost quality, even when they fit.

The study is RAG-MCP. With all tool descriptions in the prompt, the model chose the right tool 13.6% of the time. With only the relevant descriptions, 43.1%: three times as often, with about half the prompt tokens. A second paper gives a clear case on a small model: the same request failed with 46 tools and succeeded with 19, and both sets fit in its 16K window. The window was not full. The extra descriptions were noise. This is the "wrong tool" failure from the Introduction.

Skill descriptions work like tool descriptions: the agent reads all of them at every step to choose one. So the same rule applies: put in the window only what the choice needs, and load the rest when the task needs it. Anthropic's test for tools: if a human engineer cannot say which tool to use in a situation, the model cannot either. Manus keeps about 20 core tools. The MCP chapter returns to tools.

Chart: the two values of Table 1 of the paper.

Sources:
Gan and Sun, "RAG-MCP", 2025: https://arxiv.org/abs/2505.03275
Paramanayakam et al., "Less is More", DATE 2025: https://arxiv.org/abs/2411.15399
https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents

Bridge: "Load only what the task needs. For skills, that idea has a name: progressive disclosure."
-->

---
layout: default
class: ce
label: "Skills · Loading"
---

# Progressive disclosure loads a skill in three levels, each when the task needs it

<div class="ce-visual">
<div class="ce-table hl-1">

| Level | The agent reads | When | Cost |
| --- | --- | --- | --- |
| 1 | Name and description | Always, at the start | About 100 tokens |
| 2 | The body of SKILL.md | When the task matches | Under 5,000 tokens |
| 3 | FORMS.md, scripts | Only when needed | Nothing until read |

</div>
</div>

<p class="ce-lead">Twenty installed skills cost about 2,000 tokens until a task needs one.</p>

<div class="ce-source"><cite>Source: Anthropic, <a href="https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview">Agent Skills overview</a> · <a href="https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills">Equipping agents for the real world with Agent Skills</a> (2025)</cite></div>

<!--
S-09, S-11 (merged)
Progressive disclosure: show a short summary first and the detail only when it is needed. A skill does this in three levels.
1. Level 1, always: the name and description of every installed skill are in the window from the start. About 100 tokens per skill.
2. Level 2, when the task matches the description: the agent reads the body of SKILL.md. The overview says under 5,000 tokens.
3. Level 3, only when the instructions point to them: other files like FORMS.md, and scripts. A file that the agent does not read costs nothing.
Why it saves the budget: only level 1 is a fixed cost. With 20 skills installed and none in use, the window holds 20 descriptions, about 2,000 tokens, instead of 20 procedures.
Anthropic compares it to a manual: "Like a well-organized manual that starts with a table of contents, then specific chapters, and finally a detailed appendix, skills let Claude load information only as needed." Because a file costs nothing until it is read, "the amount of context that can be bundled into a skill is effectively unbounded."
Verified on the overview page: "~100 tokens per Skill", "Under 5k tokens", "None until accessed". The overview has the same table as an image; its text is too small for the projector, so the slide shows it as a house table.
Source: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview · https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills
Bridge: "Now follow one task through the three levels: fill in a PDF form."
-->

---
layout: default
class: ce
label: "Skills · Loading"
clicks: 3
---

# A PDF form task loads SKILL.md and FORMS.md, and nothing else

<div class="ce-visual">
<CeContextWindow
  :highlight="['skills', 'skill-md', 'forms']"
  :ring="false"
  :clicks="$clicks"
  :segments="[
    { id: 'fixed', kind: 'other', label: 'Fixed part', flex: 1.5 },
    { id: 'skills', kind: 'skills', label: 'Skills', flex: 0.9 },
    { id: 'messages', kind: 'user', label: 'Request', flex: 1.4 },
    { id: 'skill-md', kind: 'skills', label: 'SKILL.md', flex: 1.4, at: 1 },
    { id: 'forms', kind: 'skills', label: 'FORMS.md', flex: 1.5, at: 2 },
    { id: 'free', kind: 'free', label: 'Free', flex: 1.4 },
  ]"
  :items="[
    { label: 'REFERENCE.md', shape: 'file', x: 90, off: true, note: 'never loaded' },
    { label: 'scripts/', shape: 'box', x: 470, arrow: 'none', at: 3 },
  ]"
/>
</div>

<div class="ce-callouts">
  <div><span class="ce-marker">1</span>Level 1: about 100 tokens per skill</div>
  <div v-click="1"><span class="ce-marker">2</span>Level 2: the agent reads <code>SKILL.md</code></div>
  <div v-click="2"><span class="ce-marker">3</span>Level 3: it reads <code>FORMS.md</code></div>
  <div v-click="3"><span class="ce-marker">4</span>It runs a script outside the window</div>
</div>

<div class="ce-source"><cite>Source: Anthropic, <a href="https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview">Agent Skills overview</a> · <a href="https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills">Equipping agents for the real world with Agent Skills</a> (2025)</cite></div>

<!--
S-10
Key slide of the chapter. One task: "Fill in this PDF form." Follow it through the window, one level per click.
1. At start, level 1: the window holds the fixed part, the skill descriptions ("Skills") and the request.
2. Click 1, level 2: the request matches the description of the PDF skill, so the agent reads pdf/SKILL.md.
3. Click 2, level 3: the task is a form, and SKILL.md says to read FORMS.md for forms. So the agent reads FORMS.md.
4. Click 3: FORMS.md tells the agent to run a script. The script runs outside the window.
Point at what did not load: REFERENCE.md, and every other skill.
Source: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview · https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills
Bridge: "How does the agent read SKILL.md? With a tool it already has."
-->

---
layout: default
class: ce
label: "Skills · Loading"
---

# Loading a skill is an ordinary file read

<div class="ce-visual">
<CeFigure src="/images/skills/skill-context-window-reads.jpg" alt="Anthropic's figure Skills and the context window, cropped to the conversation: the user asks Claude to fill out a PDF. Claude says it will use the PDF skill, calls Bash to cat /mnt/skills/pdf/SKILL.md, gets the contents, then calls Bash to cat forms.md and gets its contents." :width="868" :height="370" />
</div>

<div class="ce-source"><cite>Source: Anthropic, <a href="https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills">Equipping agents for the real world with Agent Skills</a> (2025)</cite></div>

<!--
S-10b
The same request in Anthropic's figure. The agent uses a normal tool, Bash, and runs cat on SKILL.md. Then it follows the reference and reads forms.md. There is no special loader: a skill enters the window as a tool result.
The article: "Claude triggers the PDF skill by invoking a Bash tool to read the contents of pdf/SKILL.md", then "Claude chooses to read the forms.md file bundled with the skill".
The figure is cropped to the conversation. The full figure also shows one short entry for each installed skill in the system prompt; at full size its text is too small for the projector. It uses the older name forms.md.
Source: https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills (figure: skills and the context window)
Bridge: "Now go back to the instruction file from the start of the chapter."
-->

---
layout: default
class: ce
label: "Skills · Comparisons"
---

# As skills, the six procedures cost six descriptions until a task needs one

<div class="ce-visual">
<CeDiagram :height="316" label="The same six procedures as skills. Each long bar of the first slide is now an outline; inside it, a short magenta bar and a one-line description: review-pr, release-notes, pdf, db-migration, deploy, bug-triage. Below, the same request: rename a variable.">
  <text class="ce-d-lane" x="0" y="14">Skill descriptions, in the window for every task, about 100 tokens each</text>
  <rect class="cs-ghost" x="1" y="27" width="758" height="30" rx="6" />
  <rect class="cs-skill" x="0" y="26" width="40" height="32" rx="6" />
  <text class="cs-desc" x="54" y="42"><tspan class="cs-name">review-pr:</tspan> Reviews a pull request. Use when asked to review.</text>
  <rect class="cs-ghost" x="1" y="65" width="778" height="30" rx="6" />
  <rect class="cs-skill" x="0" y="64" width="40" height="32" rx="6" />
  <text class="cs-desc" x="54" y="80"><tspan class="cs-name">release-notes:</tspan> Writes release notes. Use when a version is tagged.</text>
  <rect class="cs-ghost" x="1" y="103" width="866" height="30" rx="6" />
  <rect class="cs-skill" x="0" y="102" width="40" height="32" rx="6" />
  <text class="cs-desc" x="54" y="118"><tspan class="cs-name">pdf:</tspan> Reads, fills in and merges PDFs. Use for any .pdf file.</text>
  <rect class="cs-ghost" x="1" y="141" width="818" height="30" rx="6" />
  <rect class="cs-skill" x="0" y="140" width="40" height="32" rx="6" />
  <text class="cs-desc" x="54" y="156"><tspan class="cs-name">db-migration:</tspan> Runs a database migration. Use when the schema changes.</text>
  <rect class="cs-ghost" x="1" y="179" width="698" height="30" rx="6" />
  <rect class="cs-skill" x="0" y="178" width="40" height="32" rx="6" />
  <text class="cs-desc" x="54" y="194"><tspan class="cs-name">deploy:</tspan> Deploys a branch to staging. Use when asked to deploy.</text>
  <rect class="cs-ghost" x="1" y="217" width="738" height="30" rx="6" />
  <rect class="cs-skill" x="0" y="216" width="40" height="32" rx="6" />
  <text class="cs-desc" x="54" y="232"><tspan class="cs-name">bug-triage:</tspan> Triages a bug report. Use when a new issue arrives.</text>
  <text class="ce-d-lane" x="0" y="274">Your request</text>
  <rect class="cs-req" x="0" y="284" width="300" height="32" rx="6" />
  <text class="cs-on" x="16" y="300">Rename a variable</text>
</CeDiagram>
</div>

<div class="ce-source"><b>Illustrative:</b> invented skills. <cite>Source: Anthropic, <a href="https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview">Agent Skills overview</a></cite></div>

<!--
S-13, S-35b (merged): the payoff of progressive disclosure
Same picture, same rows, same task as the hook. Each outline is the bar of a procedure from the first slide, at the same length: how to review a pull request, how to write release notes, how to fill in a PDF form, how to run a database migration, how to deploy to staging, how to triage a bug report. Each one is now a skill, and the window holds only its one-line description, about 100 tokens (Agent Skills overview: "~100 tokens per Skill"). Six descriptions: about 600 tokens in all. The rename pays for that and nothing more.
The instruction file keeps only what every task needs.
A PDF task still gets the full PDF procedure: it loads when the task needs it.
The test for each line in the instruction file, from I-24: is this line useful on an unrelated task? If not, it goes in a skill.
Instruction file and skill side by side: the instruction file is loaded at the start of every session, for every task in the project, and nobody decides. A skill loads when the task matches its description, for one kind of task, and the agent decides (or you, with /skill-name).
From S-14 (cut): a skill gives the agent knowledge of how to do a task, not a connection. A skill that says "query the database" does not give access to the database. The MCP chapter covers connections.
Bridge: "The PDF skill did one more thing: it ran a script. What does a script cost?"
-->

---
layout: default
class: ce
label: "Skills · Scripts"
---

# A script runs outside the window, and only its output costs tokens

<div class="ce-visual">
<CeContextWindow
  preset="budget"
  highlight="fields"
  :add="[{ id: 'fields', kind: 'results', flex: 0.4 }]"
  :items="[
    { label: 'form.pdf', shape: 'file', x: 120, arrow: 'none', note: 'read by the script' },
    { label: 'extract_form_field_info.py', shape: 'box', into: 'fields', x: 700, arrowLabel: 'list of fields' },
  ]"
/>
</div>

<div class="ce-source"><cite>Source: Anthropic, <a href="https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills">Equipping agents for the real world with Agent Skills</a> (2025)</cite></div>

<!--
S-17, with the point of S-16
The PDF skill has a script that reads a PDF and returns its form fields. The agent runs it. The article: "Claude can run this script without loading either the script or the PDF into context."
The script and the PDF do not enter the window. Three things stay out: the code, the file and the intermediate work. Zero tokens for the script, a few for the result.
From S-16 (cut): some work is cheaper and more reliable as code. Anthropic: "sorting a list via token generation is far more expensive than simply running a sorting algorithm". Code also gives the same result every time.
From S-18 (cut): Anthropic reports one workflow that went from 150,000 tokens to 2,000 when the agent filtered the data in code. [verify] Source: https://www.anthropic.com/engineering/code-execution-with-mcp
Verified in the repository: the script is scripts/extract_form_field_info.py. It writes the list of fields to a JSON file, and the agent reads that file. The article figure uses the older name extract_fields.py.
Source: https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills
Bridge: "So which steps of a skill go in a script, and which stay in text?"
-->

---
layout: default
class: ce
label: "Skills · Scripts"
---

# Put judgement in SKILL.md and steps that must never vary in a script

<div class="ce-visual">
<div class="ce-cols c2">
  <div class="ce-panel">
    <p class="ce-k">Instructions in SKILL.md</p>
    <p>Steps that depend on context: interpret, choose, judge.</p>
    <p class="ce-note">PDF: which fields the request asks to fill, and with what.</p>
  </div>
  <div class="ce-panel">
    <p class="ce-k">Code in scripts/</p>
    <p>Steps that must be the same every time: parse, validate, convert, collect.</p>
    <p class="ce-note">PDF: list the form fields, then check the filled form.</p>
  </div>
</div>
</div>

<div class="ce-source"><cite>Source: Anthropic, <a href="https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices">Skill authoring best practices</a></cite></div>

<!--
S-19, with the points of S-16 and S-24
Natural language for decisions that depend on context: interpreting a request, choosing the next step, judging if a result is good. A script for steps that must give the same result every time: parsing a file, validating a schema, converting a format, collecting data over a date range.
The PDF skill does both. SKILL.md and FORMS.md tell the agent how to read the request and which values go in which field. The scripts list the fields, fill them and check the result.
The instructions also say when to call each script and how to read its output. If the code for a step is the same every time, write it once in scripts/ and let the skill reuse it. Test the script on its own: code can still have bugs.
Anthropic's best practices call this degrees of freedom. Say: "An open field: describe the goal. A narrow bridge: give the exact script." An open field with no hazards: describe the goal and let the agent find a path. A narrow bridge with cliffs on both sides: give exact steps, or a script to run as it is. A code review is a field. A database migration is a bridge.
From S-24 (cut): a script can also check the work. "Run validator, fix errors, repeat." In the real PDF skill, scripts/check_bounding_boxes.py is such a check.
If every step of the task is fixed, the script alone may be enough, without an agent.
Source: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices · https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills
Bridge: "That is what goes in a skill. Now, how do you write one that works? Start with the line that decides if it loads at all."
-->

---
layout: default
class: ce
label: "Skills · Writing"
---

# The description decides if the skill loads

<div class="ce-visual">
<div class="ce-cols c2">
  <div class="ce-panel">
    <p class="ce-k">✗ Weak</p>
    <p>"Helps with documents"</p>
  </div>
  <div class="ce-panel pick">
    <p class="ce-k">✓ Better</p>
    <p><b>What:</b> "Extracts text and tables from PDF files, fills PDF forms, and merges multiple PDFs.</p>
    <p><b>When:</b> Use when working with PDF documents or when the user mentions PDFs, forms, or document extraction."</p>
  </div>
</div>
</div>

<div class="ce-source"><cite>Source: Anthropic, <a href="https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices">Skill authoring best practices</a> · <a href="https://agentskills.io/specification">Agent Skills specification</a></cite></div>

<!--
S-20, with the point of S-21
The description is level 1: the only part of the skill that is always in the window, and it competes with every other skill. If it is vague, the skill does not load, or it loads for the wrong task. "Helps with documents" says no task and no moment.
Say the rule: state what the skill does and when to use it, in the third person.
From S-21 (cut): a description can also be too broad. For a skill that reviews pull requests: "Use for every question about code, Git or GitHub" also loads for "undo my last commit". "Reviews a pull request for bugs and style. Use when the user asks for a review of a pull request or a diff" states the task and the moment.
Wording: the weak example is from the best practices guide ("description: Helps with documents"). The better example is the wording of the Agent Skills specification, because it is in the third person. The guide says: "Always write in third person."
Source: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices · https://agentskills.io/specification
Bridge: "Once the skill loads, every line of SKILL.md costs tokens. So write less."
-->

---
layout: default
class: ce
label: "Skills · Writing"
---

# Write only what the model does not already know

<div class="ce-visual">
<div class="ce-cols c2">
  <div class="ce-panel">
    <p class="ce-k">✗ Verbose · about 150 tokens</p>
    <p>"PDF (Portable Document Format) files are a common file format that contains text, images, and other content. To extract text from a PDF, you'll need to use a library. ..."</p>
  </div>
  <div class="ce-panel pick">
    <p class="ce-k">✓ Concise · about 50 tokens</p>
    <p>"Use pdfplumber for text extraction:"</p>
  </div>
</div>
</div>

<div class="ce-source"><cite>Source: Anthropic, <a href="https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices">Skill authoring best practices</a></cite></div>

<!--
S-22, with the points of S-23 and S-27
The model knows what a PDF is. It does not know your form conventions. For each paragraph ask: does the model need this, and does it justify its tokens? Your skill shares the window with everything else. The guide says: "The context window is a public good."
Left: the text explains what the model knows, then gives the code. Right: it names the library, then gives the code.
From S-23 (cut): keep the SKILL.md body under 500 lines. Link every reference file from SKILL.md directly, one level deep: with nested links the agent can read part of a file and miss the next link. A reference file over 100 lines starts with a table of contents.
From S-27 (cut), four mistakes cause most skill problems: a vague description (the skill does not load), everything in SKILL.md (every use pays for every case), many options for one step (the agent chooses without a reason), nested references (the agent misses a file).
Both texts on the slide are the example from the best practices guide ("Good example: Concise (approximately 50 tokens)" and "Bad example: Too verbose (approximately 150 tokens)"). The verbose text is cut at "...".
Source: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
Bridge: "How do you know what the model does not know? You test the skill in a window that has only the skill. Anthropic has a skill that sets this up for you."
-->

---
layout: default
class: ce
label: "Skills · Writing"
---

# Agent X drafts a skill with skill-creator, and a fresh Agent Y tests it

<div class="ce-visual">
<div class="ce-stack">
<CeContextWindow
  pair
  title="Agent X runs skill-creator and drafts the skill with you"
  :highlight="['creator', 'conv']"
  :ring="false"
  :segments="[
    { kind: 'instructions', label: 'System\nprompt', flex: 1.2 },
    { id: 'creator', kind: 'skills', label: 'skill-creator', flex: 2.1 },
    { id: 'conv', kind: 'history', label: 'The whole conversation', flex: 4.0 },
    { kind: 'free', label: 'Free', flex: 1.3 },
  ]"
/>
<CeContextWindow
  pair
  title="Agent Y, a new subagent, uses the draft on a test prompt"
  :highlight="['draft', 'test']"
  :ring="false"
  :segments="[
    { kind: 'instructions', label: 'System\nprompt', flex: 1.2 },
    { id: 'draft', kind: 'skills', label: 'Draft\nskill', flex: 1.5 },
    { id: 'test', kind: 'user', label: 'Test\nprompt', flex: 1.6 },
    { kind: 'free', label: 'Free', flex: 4.3 },
  ]"
/>
</div>
</div>

<div class="ce-source"><b>Illustrative:</b> part sizes. <cite>Source: Anthropic, <a href="https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md">skill-creator/SKILL.md</a> (read November 2026)</cite></div>

<!--
S-26, with the points of S-25 and S-31
skill-creator is a skill from Anthropic, in the same repository as the PDF skill: "A skill for creating new skills and iteratively improving them."
Agent X is the agent you talk to. It loads skill-creator and drafts the skill with you. If the conversation already shows the workflow ("turn this into a skill"), it takes the steps, the tools and your corrections from the conversation. Then it writes the name, the description and the instructions.
Agent Y is a new subagent. Agent X starts it with the draft skill and one test prompt. The SKILL.md: "Create a few test prompts and run claude-with-access-to-the-skill on them." It asks for "2-3 realistic test prompts — the kind of thing a real user would actually say."
Why a fresh agent: Agent X knows what you meant, so it cannot tell you what the skill fails to say. Agent Y has only what is written. The SKILL.md says it for claude.ai, where there are no subagents and the same agent runs the tests: "less rigorous than independent subagents (you wrote the skill and you're also running it, so you have full context)". This is context engineering applied to the writing process.
The loop in skill-creator: draft the skill, run the test prompts, you review the results, rewrite the skill, repeat. For each test prompt it starts two subagents: "one with the skill, one without". The run without the skill is the baseline. A viewer shows the outputs and a benchmark (pass rate, time, tokens). It can also test the description with 20 example requests, some that must load the skill and some that must not.
From S-25 (cut), build the evaluation before the skill: run the task without a skill and note where the agent fails, write at least three test cases from those failures, measure the baseline, write the minimum instructions that pass, repeat. Anthropic's best practices guide describes the same two roles as Claude A and Claude B.
From S-31 (cut): read real skills first: anthropics/skills (the PDF skill and the other document skills) and Superpowers (skills that call each other to form a development workflow).
Source: https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md · https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices · https://github.com/obra/superpowers
Bridge: "Skills are not only for coding agents. Here is one in a product."
-->

---
layout: default
class: ce
label: "Skills · In practice"
---

# A product agent uses skills to choose its procedure

<div class="ce-visual">
<CeDiagram :height="300" label="Two groups of skills. Question skills: find a known document, list all documents on a topic, explain a topic, find an expert. Search skills: search by meaning, filter by metadata, survey a topic, read the visual content of a page. One question skill is loaded and points to a search skill.">
  <text class="ce-d-lane" x="0" y="16">Question skills · one for each type of question</text>
  <CeBox :x="0" :y="28" :w="196" :h="92" :label="'Find a known\ndocument'" state="off" />
  <CeBox :x="224" :y="28" :w="196" :h="92" :label="'List all documents\non a topic'" state="active" />
  <CeBox :x="448" :y="28" :w="196" :h="92" :label="'Explain\na topic'" state="off" />
  <CeBox :x="672" :y="28" :w="196" :h="92" :label="'Find\nan expert'" state="off" />
  <CeArrow points="400,120 400,150 546,150 546,208" />
  <text class="ce-d-lane" x="0" y="196">Search skills · one for each search method</text>
  <CeBox :x="0" :y="208" :w="196" :h="92" :label="'Search\nby meaning'" state="off" />
  <CeBox :x="224" :y="208" :w="196" :h="92" :label="'Filter\nby metadata'" state="off" />
  <CeBox :x="448" :y="208" :w="196" :h="92" :label="'Survey\na topic'" />
  <CeBox :x="672" :y="208" :w="196" :h="92" :label="'Read the visual\ncontent of a page'" state="off" />
</CeDiagram>
</div>

<!--
S-32
An assistant that answers questions about internal documents, from a real project. Two groups of skills. Question skills: one skill for each type of question. Search skills: one skill for each search method.
A question arrives, one question skill loads, and it points to the search skills that it needs. The arrow on the slide shows one such link. This is progressive disclosure again: the question skill is level 2, the search skill it names is level 3.
Each question type needs a different retrieval procedure: a count needs a survey of all documents, and an explanation needs a few passages with evidence. The description of each question skill lists the question forms that trigger it. Most of these skills are under 50 lines. The names and details are generalised.
The Subagents chapter shows the vision subagent of the same assistant, and the RAG chapter returns to it in R-42.
Picture: no public picture of this project exists, so the slide keeps the house diagram.
Bridge: "Skills are easy to share and easy to install. That is also the risk."
-->

---
layout: default
class: ce
label: "Skills · Sharing, trust"
---

# A skill runs with your permissions, so install only what you have read

<div class="ce-visual">

1. Read the instructions.
2. Read the scripts and their dependencies.
3. Find every place where the skill contacts an external address.

</div>

<div class="ce-source"><cite>Source: Anthropic, <a href="https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview">Agent Skills overview</a></cite></div>

<!--
S-35, with the points of S-33 and S-34
Before you install a skill, read three things: the instructions, the scripts and their dependencies, and every place where the skill contacts an external address. A URL in the instructions and a network call in a script or a dependency are the places to look.
A skill is instructions that the agent follows plus code that the agent runs, both with your access. A skill from an unknown author is the same risk as a script from an unknown author. The RAG chapter shows the same problem with retrieved documents.
From S-33 (cut): skills are easy to share. Agent Skills is an open format (agentskills.io): a directory, a SKILL.md with name and description, and optional scripts/, references/ and assets/. Other agents read it too: on 17 November 2026 the client list included Claude Code, VS Code, GitHub Copilot, Cursor, ChatGPT and Codex, and Gemini CLI. That is why trust matters.
From S-34 (cut): the same skill behaves differently on each surface. Claude Code: full network access. Claude API: a container with no network access. claude.ai: depends on user and admin settings. Test the skill where you plan to use it.
Say the rule from the page: "Use Skills only from trusted sources: those you created yourself or obtained from Anthropic." [verify] The page words the risks as "data exfiltration, unauthorized system access, or other security risks".
Source: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview · https://agentskills.io/specification · https://agentskills.io/clients
Bridge: "Back to the window, for the point of the chapter."
-->

---
layout: default
class: ce
label: "Skills · Recap"
clicks: 1
---

# Skills keep the fixed part small, and the work of a task still fills the window

<div class="ce-visual">
<CeContextWindow
  preset="budget"
  :highlight="$clicks >= 1 ? 'results' : 'skills'"
  :set="{ results: { flex: 2.6 }, free: { flex: 0.6 } }"
/>
</div>

<p class="ce-next">Next: <b>Subagents</b></p>

<!--
S-36 (close, A4 summary)
The point of the chapter: a skill turns a fixed cost into a cost that the task pays only when it needs it. Level 1, the description, is always in the window. The instructions and the files enter when the task needs them. The instruction file keeps only what every task needs.
Click 1: the focus moves to tool results. A skill decides what the agent knows. The work that follows still fills the window: the files it reads, the command output, the logs.
In Claude Code a project skill lives in .claude/skills/<skill-name>/SKILL.md, a personal skill in ~/.claude/skills/<skill-name>/SKILL.md. Type /skill-name to start one yourself.
Bridge: to Subagents. "A skill tells the agent how to read three logs. The three logs still land in this window. The next chapter moves that work to another window."
-->

<!--
Cut slides. Each line: outline id, title, why it was cut. Take a slide back from the version before compaction if needed.
Promise slide "After this chapter you can turn a procedure into a skill" and the "You can now..." close: removed (author decision, 17 November). The close is now a summary on the budget meter.
S-04 · A skill is a directory with a SKILL.md file: merged into the folder slide; the anatomy figure showed an older description and file names.
S-05 · Four terms describe every skill: the four terms are said with the clicks of the folder slide.
S-06 · The PDF skill has instructions, reference files and scripts: merged into the folder slide.
S-08 · How many tokens do 20 installed skills cost when none is in use?: no questions to the room; the answer is the lead of the progressive disclosure slide (kept: it is a number that the table does not show).
S-11 · Progressive disclosure gives the agent a table of contents first: the term is now defined on its own slide (the three-level table); the manual quote is in its notes.
S-12 · A file that the agent does not read costs nothing: level 3 of the table says "Nothing until read"; the "effectively unbounded" quote is in its notes.
S-13 · An instruction file is always loaded; a skill loads when the task matches (table): replaced by the payoff slide (the hook's six named procedures as six one-line skill descriptions); the table rows are in its notes.
S-14 · A skill gives the agent a procedure and no new connection: a near-miss for the MCP chapter; one sentence in the notes of the payoff slide.
S-15 · A skill and an MCP server spend the budget in different ways: belongs to the MCP chapter.
S-16 · Some work is cheaper and more reliable as code: in the notes of the script slide and of the natural language or script slide.
S-18 · Code can reduce data before the model sees it: an MCP code-execution result, not a skill; the number is in the notes of the script slide.
S-19 (old) · Give the agent as much freedom as the task can tolerate: merged into "Put judgement in SKILL.md and steps that must never vary in a script"; open field and narrow bridge are in its notes.
S-21 · Which of these descriptions loads at the right moment?: no questions to the room; its "too broad" case is in the notes of the description slide.
S-23 · Keep SKILL.md under 500 lines and references one level deep: in the notes of the concise slide.
S-24 · A check inside the skill lets the agent correct its own work: in the notes of the natural language or script slide.
S-25 · Build the evaluation before the skill: in the notes of the skill-creator slide (Agent X and Agent Y).
S-27 · Four mistakes cause most skill problems: in the notes of the concise slide.
S-28 · A skill lives in your home folder, in the project, or in a plugin: the paths are in the notes of the close.
S-29 · The agent invokes a skill, or you invoke it with a command: in the notes of the payoff slide.
S-30 · All skill descriptions together get 1% of the context window: Claude Code detail.
S-31 · Public skills show the patterns of this chapter: the pointers are in the notes of the skill-creator slide.
S-31b · Anthropic's public repository holds the PDF skill and skill-creator: a screenshot that repeats the folder slide; skill-creator now has its own slide (Agent X and Agent Y).
S-33 · Agent Skills is an open format that other agents read: in the notes of the trust slide.
S-34 · The same skill behaves differently on each surface: in the notes of the trust slide.
-->
