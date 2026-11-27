---
layout: section
class: course-divider
title: "Skills"
---

<p class="section-index">Day 2</p>

# Skills

<!--
Owner: Ege. About 37 min of slides; the exercise follows.

The flow, the same for every chapter:
1. The problem (~10 min): typed into each request from memory, the team's procedure changes with who types it, and one ticket ends two ways. Moved into the instructions, every procedure is read on every turn. A skill loads each procedure only for the ticket that needs it. What it provides and what to keep in mind: the team's steps load if the description matches. Where skills come from: Anthropic in 2025, an open standard the same year, a neutral foundation and more than 70 agent platforms in 2026.
2. How skills work (~7 min): a skill is a folder with SKILL.md, scripts and references, in the repo or in your home folder. SKILL.md opens with front matter: a name and a description. A skill enters the window in three levels, each when needed; the skill tools cost about 800 tokens on every call. A script runs outside the window, and only its output comes back, if the step says "run".
3. Designing a good skill (~7 min): describe what the skill does, when to use it and when not (the earbuds load, the sweater does not). Write only what the model can't know: your steps and format. Move rare cases to references (the item of 150 euro or more), so most tickets never read them.
4. When to use a skill, or not (~9 min): what every ticket needs stays in the instructions. A step that must always hold can't depend on a skill loading. A skill with a CLI or an API can replace an MCP server when the agent has a shell and one set of keys. Then back to the ticket: both tickets follow the team's procedure.
5. One summary slide (~2 min), then the lead-up to the exercise (~2 min).

The Skills extras (`skills/extras/`) are not in this flow: a separate extras file at the end of the deck imports them, among them the four questions flow.

Slides that can go fast if time is short: [speaker: choose after the first run].

Takeaway: a skill brings in the team's procedure only when a ticket needs it.

Running example: the store's customer support agent, the agent that runs through the whole course. By now it has the orders tool and the case notes (Introduction), the search over the policies and past cases (RAG) and the store's systems (MCP). In this chapter it gets one skill per procedure. (The agent of the Skills exercise is simpler: it reads orders and shipments, and a colleague carries out what its reply says.)
The ticket (from Lena Vos in the exercise data; no customer names on the slides): "My headphones from order 4417 arrived broken. I'd like my money back." (`broken-headphones`; 89 euro, backordered, delivered 3 March 2026, 15 days before the ticket). The slides drop the order number and round the values (user, 24 November 2026).
- Problem: two colleagues type the procedure from memory; one gets a refund at once and the customer keeps the headphones, the other a request for a photo and the headphones back. Moved into the instructions, all five procedures are read on every turn of every ticket.
- Method: one skill per procedure, loaded when a ticket needs it; the skill of the exercise is `refund`; exact steps are scripts in the skill (Part 1 steps back from the example).
- Repair: the refund skill with the solution's description, which also catches the silent earbud ticket ("no sound") and leaves the sweater alone, its reference for an item of 150 euro or more, and its script refund_facts.py: both tickets get a refund (89 and 59 euro), the customer keeps the item, and the reply has the team's four sentences.
- Still wrong at the end: a ticket with several issues puts several investigations, and all their tool results, in one window. Subagents start there; the slides do not say it.
-->

---
src: ../skills/slides.md
---
