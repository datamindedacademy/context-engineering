---
layout: section
class: course-divider
title: "Introduction"
---

<p class="section-index">Day 1</p>

# Introduction

<!--
Owner: Ege. About 30 min of slides. [speaker: total time with questions, and the exercise if there is one]

The flow: three parts, each with its divider, then one summary slide. Each part states a principle first, then the support agent shows it.
1. What the agent sees (~11 min): a model only writes text. It has three limits: it can't act, it knows only its training, and it predicts, so an exact answer can be wrong. A tool does what the model can't: it acts, looks up and computes. The model keeps nothing between calls, so the whole window is reread every turn: the instructions, the tool list, the user's message, the model's own tool calls and reply, and every tool result. Then the support agent of the course, on its own slide, and its first ticket: the orders tool returns the whole order history.
2. Why more context makes answers worse (~5 min): given more to read, the same model does the same task worse. The reply is written last, in the fullest window, from a similar order.
3. Context engineering (~12 min): context engineering keeps only what the step needs in the window. A step with one right answer runs in code, not in the model. Four moves shape the window, in one picture that every later chapter shows small with its own move lit; the slide shows them on the ticket, one per click: load it just in time (the orders tool finds the order in code and returns only it), write it outside (the facts go to the case notes), shrink what is there (the old turns are cleared), isolate it (a side task reads the whole order history in its own window, and one line comes back). Back to the ticket: in a small window, the reply uses the right order. One ticket is not proof: run the same set of your own tickets before and after each change to the context, and compare; the agent evaluation course goes deeper [speaker: name of the agent evaluation course].
4. What to remember (~2 min): four takeaways. Say again that every later chapter tests its method on your own tickets.
5. Extras, after the summary: one order, not the history, and the case notes (close-ups of two moves), context compaction, AGENTS.md, how much an agent reads, attention is shared, the middle is read worst, more tools worse choices. They are not in the flow.

Slides that can go fast if time is short: [speaker: decide after the first run].

Takeaway: the right context at the right time. Keep only what the step needs in the window.

Running example: the store's customer support agent (`slides/RUNNING-EXAMPLE.md`), the agent that runs through the whole course. It is hypothetical. It starts as a bare loop with one tool that reads the customer's orders.
The ticket: Lena Vos, a long-time customer, writes "The headphones I ordered last month arrived broken." The slides name no ids: the right order is "last month's order", the look-alike is "the 2022 order". Exact values, for the presenter: today is 18 March 2026; customer c-1042, since 2019; the right order is 4417, placed 12 February 2026, over-ear wireless headphones, 89.00 euro; the 2022 order is 1794, December 2022.
- Problem: for a ticket about one order, the orders tool returns the whole order history (about 90 orders, about 15,000 tokens). Many turns later, all of it is still in the window, and the reply is written last, from a similar older order (the 2022 order).
- Obvious fix, and why it fails: give the model everything. More in the window makes the answers worse.
- Method: the window as a budget. Keep only what the step needs: the four moves on the ticket (load it just in time, write it outside, shrink what is there, isolate it).
- Repair: the orders tool returns one order, the case notes hold the facts, the old turns are cleared, and a side task's one line comes back. In a small window, the reply uses the right order (Part 3).
- Still wrong at the end: the agent answers from what models know about stores in general, not from this store's rules. The RAG chapter starts there.

Bridge: [speaker: the first sentence of the chapter]
-->

---
src: ../introduction/slides.md
---
