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
1. What the agent sees (~9 min): the model can't act, and knows only its training and its context window. A tool is a function with a name, a description and a result. Every tool result stays in the window, and the model rereads it each turn. For a ticket about one order, the orders tool returns the whole order history.
2. Why more context makes answers worse (~5 min): given more to read, the same model does the same task worse. The reply is written last, in the fullest window, from a similar order.
3. Context engineering (~12 min): context engineering keeps only what the next step needs in the window. Four moves decide what enters the window, what leaves it, and when: load it just in time, write it outside, shrink what is there, isolate it. A step with one right answer runs in code, not in the model. The orders tool finds the order in code and returns only it (load it just in time). The case notes keep the facts outside the window until a step needs them (write it outside). Back to the ticket: in a small window, the reply uses the right order.
4. What to remember (~2 min): four takeaways. Say here that every later chapter tests its method on your own tickets.
5. Extras, after the summary: context compaction, AGENTS.md, how much an agent reads, attention is shared, the middle is read worst, more tools worse choices. They are not in the flow.

Slides that can go fast if time is short: [speaker: decide after the first run].

Takeaway: the right context at the right time. Keep only what the step needs in the window.

Running example: the store's customer support agent (`slides/RUNNING-EXAMPLE.md`), the agent that runs through the whole course. It is hypothetical. It starts as a bare loop with one tool that reads the customer's orders.
The ticket: [speaker: ticket text, customer, order number and date, from the exercise fixtures].
- Problem: for a ticket about one order, the orders tool returns the whole order history ([speaker: number of orders, from the fixtures]). Many turns later, all of it is still in the window, and the reply is written last, from a similar older order ([speaker: the similar order, from the fixtures]).
- Obvious fix, and why it fails: give the model everything. More in the window makes the answers worse.
- Method: the window as a budget. Keep only what the step needs: load it just in time, and write it outside.
- Repair: the orders tool returns one order, and the case notes hold the facts. In a small window, the reply uses the right order (end of Part 3).
- Still wrong at the end: the agent answers from what models know about stores in general, not from this store's rules. The RAG chapter starts there.

Bridge: [speaker: the first sentence of the chapter]
-->

---
src: ../introduction/slides.md
---
