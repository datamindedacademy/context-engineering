---
layout: default
class: ce
title: "Introduction"
label: "Introduction"
diagram:
  days:
    - day: Day 1
      items:
        - { name: Introduction, frame: true, start: true }
        - { name: Retrieval Augmented Generation (RAG) }
        - { name: MCP }
    - day: Day 2
      items:
        - { name: Recap of day 1, frame: true }
        - { name: Skills }
        - { name: Subagents }
        - { name: Conclusions, frame: true }
  start: we start here
---

# Over two days, we cover four technologies that control the context window

<FrameOverview />

<!--
~1.5 min. Course overview, and the start of the Introduction: this slide is also the Introduction's chapter divider.
Day 1 starts here, with the Introduction: what an agent sees, and why a full context window makes it worse. Then two technologies: RAG and MCP. Between the Introduction and RAG, a short workshop setup: the repository in Codespaces, and Agno, the framework of the exercises.
Day 2 starts with a recap of day 1. Then two more technologies: Skills and Subagents.
Each of the four technologies controls what enters the context window. The conclusions at the end show one window with the part that each one controls, and when to use which.

The Introduction's chapter notes:

Owner: Ege. About 27 min of slides. [speaker: total time with questions, and the exercise if there is one]

The flow: three parts (Parts 2 and 3 open with a divider; Part 1 starts right after this slide), then one summary slide, then an example, which ends the chapter. The parts give the concepts in general terms; the example shows the problem on the support agent afterwards.
1. What the agent sees (~7 min): a model only writes text. It has three limits: it can't act, it knows only its training, and it predicts, so an exact answer can be wrong. The instructions tell the model its job: they are made of the system prompt (role, rules, tone and format) and AGENTS.md files in the home folder, the repo and a subfolder. A tool does what the model can't: it acts, looks up and computes; its result goes into the window, and the model writes the reply. The model keeps nothing between calls, so the whole window is reread every turn: three windows, turn 1 to 3, each fuller than the last.
2. Why more context makes answers worse (~3 min): given more to read, the same model does the same task worse.
3. Context engineering (~11 min): the right context at the right time: keep only what the step needs in the window. Four moves shape the window, in one picture: load it just in time, write it outside, shrink what is there, isolate it. Two practices hold for every move: do in code what needs no model, and measure the change (run the same set of your own tasks before and after, and compare; the agent evaluation course goes deeper [speaker: name of the agent evaluation course]). The part ends on the map of the course: which later chapter repairs which part of an agent's window, with which move: RAG brings in passages, MCP repairs the tool list and the tool results (one order, not the history), Skills bring in the procedure, Subagents bring back findings.
4. What to remember (~2 min): four takeaways.
5. Context engineering on an example agent (~4 min): what is the agent: the store's support agent and its one tool; what is the problem: its first ticket, a refund for headphones bought last month, where the orders tool returns the whole order history, and the reply, added last in the full window, says they were already refunded in December 2022. It is the window of the map of the course.
The chapter ends with the example; the next slide is the workshop setup. Its extras are not in the chapter: back to the ticket (the repair with three moves), one order, not the history, and the case notes (close-ups of the repair), context compaction, how much an agent reads, attention is shared, the middle is read worst, more tools worse choices. They are in `introduction/extras/` and the deck shows them at the end, after the last chapter.

Slides that can go fast if time is short: [speaker: decide after the first run].

Takeaway: the right context at the right time. Keep only what the step needs in the window.

Running example: the store's customer support agent (`slides/RUNNING-EXAMPLE.md`), the agent that runs through the whole course. It is hypothetical. It starts as a bare loop with one tool that reads the customer's orders.
The ticket: a customer (Lena Vos in the fixtures; the slides show the quote alone, no name) writes "I want a refund for the broken headphones I bought last month." The slides name no ids: the right order is "last month's order", the look-alike is "the 2022 order". Exact values, for the presenter: today is 18 March 2026; customer c-1042, since 2019; the right order is 4417, placed 12 February 2026, over-ear wireless headphones, 89.00 euro; the 2022 order is 1794, December 2022 ([verify] the slide shows it as refunded; the fixtures do not yet).
- Problem: for a ticket about one order, the orders tool returns the whole order history (about 90 orders, about 15,000 tokens). All of it stays in the window, and the reply, added last, closes the request with a fact from a look-alike: "These headphones were already refunded in December 2022."
- Obvious fix, and why it fails: give the model everything. More in the window makes the answers worse.
- Method: the window as a budget. Keep only what the step needs: the four moves of Part 3. The Introduction does not repair the ticket; the later chapters do. The map of the course, the last slide of Part 3, shows which later chapter repairs each part of the window.
- Repair: none in the flow. The extra "Back to the ticket", at the end of the deck, shows one: the orders tool returns one order, the case notes hold the facts, the old turns are cleared, and in a small window the reply uses the right order.
- At the end: the agent still answers from the wrong order, and it does not know this store's rules. The problem slide, the last of the chapter, hands over to the workshop setup, then RAG.

Bridge: "We start with the Introduction: what an agent is, and what it sees."
-->

---
src: ../introduction/slides.md
---
