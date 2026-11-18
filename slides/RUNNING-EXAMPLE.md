# Running example: the trip planner

One agent appears in every chapter. Each chapter starts with a problem that this agent has, and shows the method that repairs it.

## The agent

A personal trip planner. The traveller gives it a trip request. The agent returns an itinerary that fits the dates, the budget and the preferences of the traveller.

**The trip request used on the slides:**

> Plan a 4-day trip to Lisbon in May for two people, for at most 1,500 euro.

The money is always "the 1,500 euro" on slides and in notes. The word "budget" means only the context window (see the lexicon).

The agent starts as a bare loop with two tools: `search_flights` and `search_hotels`. It gets one new capability per chapter. In the Introduction's repair it also gets a file tool, to write and read the trip file. In the Skills chapter it runs the skill's scripts with a tool that runs code: the harness can run code.

## Lexicon

Use these terms and no synonyms.

**General terms**

| Term | Meaning |
| --- | --- |
| model | The LLM. |
| harness | The software around the model. It runs the loop and executes tools. |
| agent | Model plus harness. |
| tool | A function the model can ask the harness to run. |
| tool result | What a tool returns. It enters the context window. |
| context window | The fixed-size input of the model. |
| context | The content that is in the context window at one step. |
| budget | The context window seen as a limited resource. Never the money. |
| instructions | The text the builder of the agent puts at the start of every context: what some call the system prompt. Holds the preferences. |

**Terms of the example**

| Term | Meaning |
| --- | --- |
| traveller | The person who uses the agent. |
| trip request | The message from the traveller that starts a task. |
| itinerary | The final answer: flights, hotel and a plan for each day, with the total cost. |
| search result | The raw output of a search tool. Large: one flight search returns about 200 options. |
| shortlist | The three best options from a search result, with one line of reasons each. |
| trip file | `trip.md`. The agent writes decisions and open points here during the task. Every past trip leaves its own trip file. |
| preferences | Facts about the traveller that hold for every trip: no flights before 08:00, vegetarian, walks a lot. |
| planning procedure | The fixed steps the agent follows for every trip, and the format of the itinerary. |
| budget check | The script that adds up the costs and compares them with the 1,500 euro. Not to be confused with the budget (the context window). |
| provider | An external system the agent reaches: flights, hotels, calendar, weather, maps. |
| travel documents | The traveller's own files and history: passport and visa papers, the trip files and itineraries of past trips, notes from earlier trips, saved guides (with entry rules). Private to the traveller, like a company's documents; it grows with every trip. The preferences in the instructions are the fixed facts (vegetarian, walks a lot); the past trips show more (which area, what kind of hotel). |

## Problem and method per chapter

| Chapter | Problem the audience sees | Method |
| --- | --- | --- |
| Introduction | One flight search puts 200 options in the window. The agent needs three. After the hotel search, the agent loses the 1,500 euro under its search results. | The window as a budget. Keep a shortlist (compress). Write decisions to the trip file (write). |
| Skills | The traveller repeats the planning procedure and the itinerary format in every trip request. Then they move it to the system prompt, and it grows. | The planning procedure becomes a skill. |
| Skills, scripts | The agent adds up the costs itself and the total is wrong. | The budget check becomes a script in the skill. Exact work is code, judgement is the model. |
| Subagents | Flights, hotels and activities are three searches. Three search results fill one window. | One subagent per search. Each returns a shortlist. The main agent combines them into the itinerary. |
| MCP | The agent does not know when the traveller is free, or what the weather will be. Every provider needs its own integration. With five providers, the tool definitions fill the window before the task starts. | Providers as MCP servers. Few tools, compact tool results. |
| RAG | "Can I travel to Japan with my passport?" (a later trip) and "Give me an itinerary that fits my preferences from my past trips." The model has never seen the travel documents, and no provider holds them. A few files fit in the window; a history of many trips and saved guides does not, and the providers' hotel and map reviews already fill it. | Retrieval over the travel documents, as a custom tool that returns only the relevant passages: five knobs on one pipeline, and only documents that someone you trust added (poisoning). |

## How each chapter uses the example

Every chapter follows the same three beats:

1. **Problem.** The chapter opens with the trip request and shows where the agent fails. No method is named yet.
2. **Method.** The chapter explains the method in general terms. The example steps back here, so the concept does not depend on travel.
3. **Repair.** The chapter returns to the same failure and shows the agent with the method in place.

What stays the same across chapters:

- The trip request, the traveller and the numbers: 4 days, two people, 1,500 euro, about 200 options per search.
- The agent keeps what it got in earlier chapters. In the Subagents chapter it already has the planning skill. In the RAG chapter it already has the providers.
- The introduction presents the agent and the trip request once, in two or three slides, before the first problem.
- The Introduction may preview later chapters only at goal level: what we want and the kind of method. It names the chapters only on its last slide.
- The example is hypothetical. One "what if" pill per chapter, on the first slide where the trip planner appears (pattern 13 in `introduction/patterns.md`). The trip request card and the itinerary card are drawn as that pattern shows, in every chapter.

What the example does not cover:

- Cost and caching, security, and how to write a good skill description. These slides use their own short examples or none.
- No real brand names for providers.
