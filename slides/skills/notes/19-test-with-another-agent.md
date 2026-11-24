~2 min. Two tickets came out right. How do you know the skill works on yours? Build it with one agent, and test it with another. Start from your own tickets: tickets your team already handled, where you know the right resolution.

[click] One agent helps you write the skill. Handle a few real tickets with it, correct it where it goes wrong, and then ask it to turn what worked into a SKILL.md: your steps, your corrections, your reply form. The open standard's guide for skill authors says the same: "Complete a real task in conversation with an agent, providing context, corrections, and preferences along the way. Then extract the reusable pattern into a skill." (https://agentskills.io/skill-creation/best-practices)

[click] But that agent, and you, know what you meant. So test with another agent, a fresh one: the same instructions and tools as your support agent, the skill, and one of your tickets, nothing of the conversation in which the skill was written. In the introduction we saw that the model knows only its training and its window: the fresh agent knows only what the skill says. Here the ticket is the cracked vacuum, where the right resolution is a photo, a return label, no refund, and a colleague approves. Watch every step it takes, not only the reply. Where it follows the skill, that part is clear.

[click] Where it guesses, the skill is unclear. Here, at step 5: must the vacuum come back? Step 3 says to take from the policy the price from which an item must come back. If the agent still guesses, that line is unclear: make it name the policy to search. Fix the line with the first agent, and run the same tickets again. Then cut every line the model gets right without it, and run again after each cut. Test the other side too: a ticket that needs no skill, like the kettle ticket, must not load it.

The creators' guide describes the same loop. One instance of the model, which the guide calls Claude A, helps you design the skill; "a fresh instance with the Skill loaded", Claude B, uses it on real tasks. "Give Claude B (with the Skill loaded) actual tasks, not test scenarios." "If Claude B struggles or misses something, return to Claude A with specifics". And: "Iterate based on these observations rather than assumptions." (https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)

This is the easiest test, and the advanced exercise does it: swap skills with a neighbour and run theirs on the headphones and the vacuum tickets. Measuring over many tickets with scores is evaluation, for a later course: [speaker: name the later course on evaluation].

The runbook: one colleague writes it with you; a new colleague tries it, and you watch where they stop to ask.

Bridge: four things to take home.
