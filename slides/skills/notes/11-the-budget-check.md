In this chapter that script is called the budget check. Careful with the words: the budget check checks the 1,500 euro; the budget is still the context window. The costs are in the trip file, and so is the 1,500 euro. The script reads both from trip.md.

[click] The trip planner has a tool that runs code, the same kind of tool as the agent in the published figure. The agent calls it the way it calls a search, and asks it to run scripts/budget_check.py.

[click] The script and the costs stay outside the window. The model never reads the script, and it never adds anything up. The model provider's skills article says the agent can run a script without loading the script or its input into the context. And it says: "sorting a list via token generation is far more expensive than simply running a sorting algorithm." Source: https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills.

[click] What comes back is short: the total, and the gap to the 1,500 euro. A few tokens. The calculator does the sum; the model reads only the display.

[click] The itinerary takes its total cost from the budget check, added up in code. The planning skill now has its steps, its files and its script. None of it runs unless the skill loads, and the description decides that.
