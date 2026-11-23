~2 min. The first rule is about the one line that is always in the window. Until a skill loads, the model sees only its name and its description, so that line decides alone. This is the second ticket of the chapter, from Ines Martens: "I opened the earbuds I ordered this month and the left one makes no sound at all. What can you do?" She never says "broken", gives no order number, and asks for nothing in particular.

[click] A first description often looks like this: "Helps with broken items." It says vaguely what, and nothing about when. The model reads that one line next to Ines's ticket and must guess if a silent earbud is a broken item. It may not load the skill, and then the agent handles the ticket its own way again: the problem this chapter started with.

[click] The creators' rule: the description "should include both what the Skill does and when to use it" (Skill authoring best practices, https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices). You read this description when we opened the front matter. Now we see why it is written this way. This is the description of the broken-item skill. What: an item that arrived broken, damaged or defective, or that does not work out of the box, with the words customers use: dead, no sound, does not turn on, cracked. When: the customer asks for a refund or a replacement, also when they never say "broken".

[click] Now the ticket matches: the description names "no sound", the customer's own words, so the model does not have to guess. So write the description in the words your tickets use, not in the name of your procedure. The guide says the same: "Be specific and include key terms", because the model picks one skill out of many by this line alone. In the example each procedure is its own skill, so each description names one kind of ticket.

This description is longer than the vague one, and it sits in the window on every turn of every ticket, also the kettle ticket. That is the trade-off of this part at its sharpest: each word is paid on every turn, and each word left out, the model must guess. Keep the words that tell one kind of ticket from another, and stop there.

Link back to the introduction: a tool's description decides when the model calls the tool; a skill's description decides when the model loads the skill. It is the same rule.

The runbook: the label on the spine. A runbook labelled "misc" stays on the shelf.

Bridge: the description gets the skill loaded. What should the body hold, once it is?
