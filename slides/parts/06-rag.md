---
layout: section
class: course-divider
title: "RAG"
---

<p class="section-index">Day 2</p>

# RAG

<!--
Owner: Ege. Talk time: about 25 minutes.
Chapter 5: RAG, the last chapter, 17 content slides.
Line of argument: the trip planner can't answer two questions from the traveller's own documents, and putting all of them in the window stops working as the history grows. The chapter has two goals, the correct information and only the approved information (documents that someone you trust added), and a wider search serves the first and threatens both. The core idea is easy: a retriever finds the closest passages by meaning, and the generator answers from them. A plain version fails on both questions, which gives two challenges: find the most relevant passages (the visa question fails there), and make good use of them (the itinerary question fails there). Five knobs on the pipeline answer them, one slide each, with one evidence slide after the third knob (the published contextual-retrieval test); the first knob also says who adds documents to the index. Then the pipeline becomes one tool behind an MCP server, the agent decides when to search, a published poisoning attack shows that whoever can add a document can write into the window, both questions are answered with their sources, and the course closes on its one rule.
Running example: the trip planner arrives from the MCP chapter with the shortlist and the trip file, the planning skill with the budget check, one subagent per search, and the providers as MCP servers. None of them holds the traveller's own files: the passport, visa papers, saved guides, and the trip files of past trips. Those are the travel documents. The visa question is about a later trip to Japan; the itinerary question is about the Lisbon trip. The "what if" pill is on the first slide only.
No questions to the room in this chapter.
The slides that were cut, and the backups, are listed in `rag/outline.md`, under "Backups and cut slides".
Bridge: "The traveller now asks the trip planner about their own papers and past trips."
-->

---
src: ../rag/slides.md
---
