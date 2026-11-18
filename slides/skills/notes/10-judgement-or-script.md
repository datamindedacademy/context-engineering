So the steps of a skill split into two kinds.

[click] Some steps depend on context: the area that fits a traveller who walks a lot, or the hotel to pick from the shortlist. Those stay in SKILL.md, in words, for the model to judge.

[click] Other steps must give the same result every time: add up the costs and compare them with the 1,500 euro. Those go in a script, code in the scripts folder. A script is the calculator next to the desk.

[click] A script can also check the work. The model provider's best-practices guide says: "Run validator, fix errors, repeat." For the trip planner: the script says the itinerary is over the 1,500 euro, the agent picks another hotel and runs the script again. Source: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices. budget_check.py does both: it adds up the costs and checks them against the 1,500 euro.
