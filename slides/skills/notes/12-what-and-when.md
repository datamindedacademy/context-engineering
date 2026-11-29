~2.5 min. The first rule is about the one line that is always in the window. Until a skill loads, the model sees only its name and its description, so that line decides alone. Two tickets of the exercise. The earbuds: "I opened the earbuds I ordered this month and the left one makes no sound at all. What can you do?" A broken item, but the customer never says "broken" or "refund". The sweater: "The merino sweater I bought last month is too small. Can I send it back?" An item that works: not a case for the refund skill.

[click] The description the exercise starts with, the one we read in the front matter: "Use it when the customer writes the word refund or asks for money back." Keywords only. The earbud ticket has neither, so in most runs the skill does not load, and the agent handles the ticket its own way again: the problem this chapter started with. The sweater ticket is about money for an item, so the model loads the skill to be sure. Both are wrong, in opposite ways.

[click] The creators' rule: the description "should include both what the Skill does and when to use it" (Skill authoring best practices, https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices). This is the description of the exercise's solution. What: an item that arrived broken, damaged or faulty, or that does not work, with the words customers use: dead, no sound, does not turn on, cracked. When: a customer reports such an item, also when they never say "broken" and do not ask for a refund. And when not: an item that works, for example a return because of the size, a late parcel or a missing part.

[click] Now both tickets go the right way. The earbud ticket matches "no sound", the customer's own words, so the model does not have to guess. The sweater is too small, and the description says not to use it for a return because of the size, so the skill stays on disk. So write the description in the words your tickets use, and name the close cases it is not for. The guide says the same: "Be specific and include key terms", because the model picks one skill out of many by this line alone.

This description is longer, and it sits in the window on every turn of every ticket, also the kettle ticket. That is the trade-off of this part at its sharpest: each word is paid on every turn, and each word left out, the model must guess. Keep the words that tell one kind of ticket from another, and stop there.

Link back to the introduction: a tool's description decides when the model calls the tool; a skill's description decides when the model loads the skill. It is the same rule.

The runbook: the label on the spine. A runbook labelled "misc" stays on the shelf, and one labelled "money" gets taken down for every ticket about money.

The exercise expects these results in most runs, not in every run (README of `exercises/3-skills/`, EX 3); the solution's description is in `exercises/3-skills/hints.md`.

Bridge: the description gets the skill loaded. What should the body hold, once it is?
