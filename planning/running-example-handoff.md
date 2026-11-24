# Running example: changes for the Subagents and MCP chapters

The Introduction, Skills and RAG chapters are being reworked around the trip planner (`slides/RUNNING-EXAMPLE.md`). Some decisions in that rework touch the Subagents and MCP chapters. This file lists them, so the owner of those chapters can apply them. Nothing in `parts/03-subagents.md` or `parts/05-mcp.md` is changed by the rework.

Status: open items are not yet applied in the Subagents and MCP chapters.

## 1. The trip request no longer says "Budget"

**Why.** In the lexicon, "budget" means the context window seen as a limited resource. The trip request used the same word for the money. The money is now "the 1,500 euro" everywhere.

**New wording.** "Plan a 4-day trip to Lisbon in May for two people, for at most 1,500 euro."

**Places to change:**

- `slides/parts/03-subagents.md:25` (divider notes)
- `slides/parts/03-subagents.md:47` (the trip request drawn in SVG, second line)
- `slides/parts/03-subagents.md:197` (`.sm-ask` quote)
- `slides/parts/05-mcp.md:22` (divider notes)
- `slides/parts/05-mcp.md:41` (`.sm-ask` quote)

"Budget check" (the cost script) keeps its name.

## 2. Other changes to `slides/RUNNING-EXAMPLE.md` (2026-11-17)

Check the Subagents and MCP chapters against these:

- **Budget means only the context window.** The money is "the 1,500 euro". The budget check "compares the costs with the 1,500 euro".
- **New lexicon term: instructions.** The text at the start of every context, what some call the system prompt. It holds the preferences.
- **File tool.** The agent gets a file tool in the Introduction's repair, to write and read the trip file (`trip.md`).
- **Travel documents include the traveller's history:** the trip files and itineraries of past trips, notes, saved guides, the insurance policy. `parts/05-mcp.md` mentions the travel documents once; check that it still fits.
- **Pills.** One "what if" pill per chapter, on the first slide where the trip planner appears.
- **Shared drawing.** Pattern 13 in `slides/introduction/patterns.md` draws the trip request card and the itinerary card, and the pill (`ix-pill`, `ix-card` in `styles/introduction.css`). The trip request in HTML stays `<p class="sm-ask">`, as in your chapters.

## 3. What the Introduction, Skills and RAG assume from your chapters

Already true on `main` (checked 2026-11-17), listed so it stays true:

- Subagents adds `search_activities` and gives one subagent per search; each returns a shortlist.
- MCP gives the providers (flights, hotels, calendar, weather, maps) as MCP servers. The RAG chapter assumes the agent has them.
- The Skills chapter ends on two search results (flights, hotels) still filling the window, and hands over to Subagents.

## 4. Seams found while writing the Introduction outline

- **Name the move "Isolate it".** `slides/parts/03-subagents.md:139` says "Link back to the introduction if it covered the context-engineering strategies (write, select, compress, isolate)". The Introduction covers them, with the names "Load it just in time", "Write it outside", "Shrink what is there", "Isolate it". The link can be unconditional and say "Isolate it" (the second desk in another room).
- **A tool setting does not make the shortlist.** On the MCP slide "Tool results cost context too", `search_flights(..., after="08:00", limit=3)` returns "the three best options", so the tool makes the shortlist. The Introduction ("Give back only what the step needs") says a tool setting is mechanical: a filter drops the early flights (LIMIT "20, paged"), and only the model picks the three that fit this traveller. Keep the filter and use a larger page size, or say that this server also ranks.
- **The Introduction's repair** ("Shortlist and trip file") says: "To write it, the agent still reads the whole search result once." That sets up the Subagents opening.

## 5. Seams found while writing the Skills outline

- **"System prompt" → "instructions".** Both chapters use "system prompt" on slides and in notes. The lexicon word is now "instructions".
- **Invented numbers.** The Subagents notes give dates and money per search (14 to 17 May; about 450, 650 and 400 euro). The running example's rule is that no other number about the trip planner is said, and none is presented as measured. Keep them only as clearly invented, or drop them.
- **Optional: a skill description in the Subagents opening.** A grey "skill description" slab in the first Subagents window would match the Skills close (instructions, tool list, skill description, trip request, then the search results). The handover works without it.
- **Offered to MCP:** the "150,000 to 2,000 tokens" figure (code execution with MCP) left the Skills notes. It fits the MCP slide "Let the agent call tools from code".

## 6. Seams found while writing the RAG outline

- **RAG refers back to the MCP chapter.** The poisoning slide calls back to the MCP slide "The ticket can steer the agent". The agentic retrieval slide relies on the MCP point "return compact tool results". Keep both.
- **Optional: name the trip files in the MCP bridge.** The MCP bridge into RAG already asks both questions and names `search_travel_documents(query)`. It could add "the trip files of past trips", because RAG answers "Which area did we like last time?" from the trip file of the last Lisbon trip.

## 7. Round 1 feedback (2026-11-17)

- **Code tool.** The harness can run code. The agent gets a tool that runs code in the Skills chapter, to run the skill's scripts (the budget check). From Subagents on it has it.
- **Citations.** The user wants proper citations, bottom left, small grey print, real source short (authors or organisation, title, year), as `<p class="sm-src">` (your class). Only on slides with a sourced fact; no generic labels that look like a citation. Your chapters may want the same.
- **Memory.** The Introduction's tag "Keeps no memory" now pays off: the trip file and the itinerary are kept after each trip, and the RAG chapter searches them as past trips.

## 8. RAG chapter, round 2 (2026-11-17)

The RAG chapter is rebuilt around two challenges and five knobs on one pipeline. What the MCP chapter's bridge into RAG should change:

- **The two questions.** The bridge still asks the rental car and "last time" questions. The new ones: "Can I travel to Japan with my passport?" (about a later trip) and "Give me an itinerary that fits my preferences from my past trips."
- **The tool.** `search_travel_documents(query)` is a custom tool in the harness that returns only the relevant passages (no MCP server for it). The RAG chapter does not cover access control; it gives notice of poisoning only.
- **The workshop pointer** ("Jan's RAG workshop") stays only as an optional `[speaker: …]` line in RAG; a person's name does not go on a slide.
- **Travel documents** in `RUNNING-EXAMPLE.md` now hold passport and visa papers and saved guides with entry rules; the insurance policy is gone.

## 9. Narrative review (2026-11-18): the MCP → RAG seam

The RAG narrative reviewer marked the seam from MCP into RAG as a must fix. The MCP bridge still asks the old questions (the Portugal rental-car insurance question and "Which area did we like last time?") and names `search_travel_documents` before RAG sets up the problem. A bridge that hands over cleanly:

> "The trip planner now reaches every provider. None of them holds the traveller's own files: the passport, the saved guides, the trip files of past trips."

RAG slide 1 then asks "Can I travel to Japan with my passport?" and "Give me an itinerary that fits my preferences from my past trips."
- **The Skills → Subagents seam.** Skills now ends on the third search still to come, without the question "Where should that reading happen?". The first Subagents slide asks it. Please confirm that your opening carries that question.
