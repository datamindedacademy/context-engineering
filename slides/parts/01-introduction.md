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

Owner: Ege. About 29 min of slides. [speaker: total time with questions, and the exercise if there is one]

The flow: three parts (Parts 2 and 3 open with a divider; Part 1 starts right after this slide). The example is inside the flow since 30 November 2026 (after the rehearsal): the support agent and its problem open Part 2, so the room sees a concrete problem before the methods.
1. What the agent sees (~8 min), a recap of agents and harnesses: an agent is an LLM in a loop with a task (the picture of the LLM that acts on an environment). A model only writes text. It has three limits: it can't act, it knows only its training, and it predicts, so an exact answer can be wrong. A harness gives the model a context window and tools, and a model in a harness is an agent. A tool does what the model can't: it acts, looks up and computes; its result goes into the window, and the model writes the reply. The model keeps nothing between calls, so it rereads the whole window at every step.
2. Why is context so important? (~8 min): the context window is limited: it has a fixed size, everything the agent does goes into it, and the model reads all of it at every step, so treat it like gold. Then the general effect, on a published benchmark of agent tasks: given more to read, the same models do the same tasks worse. The cause is attention, which is shared over everything in the window; a larger window is not the fix. Then the agent of this course, the store's support agent and its one tool. Its first ticket is a refund for headphones bought last month; the orders tool returns the whole order history, and the reply, added last in the full window, says they were already refunded in December 2022.
3. Context engineering (~11 min): the right context at the right time: keep only what the step needs in the window. Four methods control the window: Select, Write, Compress, Isolate (the names of Lance Martin's article, June 2025), first as principles, then on a second slide with one example each from tools the room uses. One slide gives two things to keep in mind for every method: do in code what needs no model, and evaluate each change (run the same set of your own tasks before and after, and compare; the agent evaluation course goes deeper [speaker: name of the agent evaluation course]). Then the map of the course, on the support agent's window: which later chapter repairs which part, with which method: RAG brings in passages, MCP repairs the tool list and the tool results (one order, not the history), Skills bring in the procedure, Subagents bring back findings. The part ends on what to remember: four takeaways.
The chapter ends on what to remember; the next slide is the workshop setup. Its extras are not in the chapter: back to the ticket (the repair with three methods), one order, not the history, and the case notes (close-ups of the repair), context compaction, how much an agent reads, attention is shared, the middle is read worst, more tools worse choices. They are in `introduction/extras/` and the deck shows them at the end, after the last chapter.

Slides that can go fast if time is short: [speaker: decide after the first run].

Takeaway: the right context at the right time. Keep only what the step needs in the window.

Running example: the store's customer support agent (`slides/RUNNING-EXAMPLE.md`), the agent that runs through the whole course. It is hypothetical. It starts as a bare loop with one tool that reads the customer's orders.
The ticket: a customer (Lena Vos in the fixtures; the slides show the quote alone, no name) writes "I want a refund for the broken headphones I bought last month." The slides name no ids: the right order is "last month's order", the look-alike is "the 2022 order". Exact values, for the presenter: today is 18 March 2026; customer c-1042, since 2019; the right order is 4417, placed 12 February 2026, over-ear wireless headphones, 89.00 euro; the 2022 order is 1794, December 2022 ([verify] the slide shows it as refunded; the fixtures do not yet).
- Problem: for a ticket about one order, the orders tool returns the whole order history (about 90 orders, about 15,000 tokens). All of it stays in the window, and the reply, added last, closes the request with a fact from a look-alike: "These headphones were already refunded in December 2022."
- Obvious fix, and why it fails: give the model everything. More in the window makes the answers worse.
- Method: the window as a budget. Keep only what the step needs: the four methods of Part 3. The Introduction does not repair the ticket; the later chapters do. The map of the course, near the end of Part 3, shows which later chapter repairs each part of the window.
- Repair: none in the flow. The extra "Back to the ticket", at the end of the deck, shows one: the orders tool returns one order, the case notes hold the facts, the old steps are cleared, and in a small window the reply uses the right order.
- At the end: the agent still answers from the wrong order, and it does not know this store's rules. What to remember, the last slide of the chapter, hands over to the workshop setup, then RAG.

Bridge: "We start with the Introduction: what an agent is, and what it sees."
-->

---
src: ../introduction/slides.md
---
