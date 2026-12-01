---
layout: section
class: course-divider
title: "Skills"
---

<p class="section-index">Day 2</p>

# Skills

<!--
Owner: Ege. About 30 min of slides; the exercise follows. The slides are in `skills2/` (the rework of 1 December 2026); the first version is still in `skills/`.

The flow, the same for every chapter:
1. The problem (~7 min): without a procedure, the agent handles the same request in different ways: one run refunds at once, the next asks for a photo. You want the same steps on every run, and most of those steps need the model's judgement, so one tool with a fixed flow is not enough. A skill is the procedure written once, in words, and loaded when a request needs it. Anthropic introduced skills in 2025, and they are an open standard that many agents read.
2. How skills work (~6 min): a skill is a folder with a SKILL.md; scripts, references and assets are optional. SKILL.md holds a name, a description and the steps, and a step can point to another file. The harness adds one line per skill to the window, and the model loads a skill with a tool call. Progressive disclosure: the description always, the body when a request matches, the other files when a step needs one.
3. Designing a good skill (~6 min): the description decides if the skill loads, so say what it does, when to use it and when not. Write only what the model can't know. Isolate computation in a script that the skill calls: only its output enters the window.
4. When to use a skill (~8 min): make a skill for a task you repeat with an agent. Three possible uses: a procedure, how to use a tool, knowledge of a source. Facts go in the instructions, tasks in skills, hard rules in code, because the model decides if a skill loads. A skill says how to use the agent's tools and MCP servers.
5. One summary slide (~2 min), then the lead-up to the exercise (~2 min).

The Skills extras (`skills/extras/`) are not in this flow: a separate extras file at the end of the deck imports them, among them the four questions flow.

Slides that can go fast if time is short: [speaker: choose after the first run].

Takeaway: a skill gives every run of the agent the same procedure, in words, and loads it only when a request needs it.

Running example: the store's customer support agent, the agent that runs through the whole course. By now it has the orders tool and the case notes (Introduction), the search over the policies and past cases (RAG) and the store's systems (MCP). In this chapter it gets one skill per procedure. (The agent of the Skills exercise is simpler: it reads orders and shipments, and a colleague carries out what its reply says.)
The ticket (from Lena Vos in the exercise data; no customer names on the slides): "My headphones from order 4417 arrived broken. I'd like my money back." (`broken-headphones`; 89 euro, backordered, delivered 3 March 2026, 15 days before the ticket). The slides drop the order number and round the values (user, 24 November 2026).
- Problem: two runs of the agent on the same ticket; one refunds at once, the other asks for a photo first. The four steps you want on every run: is the item faulty, count the days since delivery, must the item come back first, write the reply.
- Method: one skill per procedure, loaded when a ticket needs it; the skill of the exercise is `refund`; its computation is the script refund_facts.py.
- Repair: the refund skill with the solution's description, which also catches the silent earbud ticket ("no sound") and leaves the sweater alone, its reference for an item of 150 euro or more, and its script refund_facts.py: both tickets get a refund (89 and 59 euro), the customer keeps the item, and the reply has the team's four sentences.
- Still wrong at the end: a ticket with several issues puts several investigations, and all their tool results, in one window. Subagents start there; the slides do not say it.
-->

---
src: ../skills2/slides.md
---
