~2 min. Back to the window, with generic labels. On the left, the parts of a skill on disk: its name and description, the body of SKILL.md, and its references and scripts. They stand beside the level that loads them, not in the order of the file: in SKILL.md the front matter comes first, as we just saw. In the middle, the window as a ticket arrives: the instructions, with the skill's one line in them, the skill tools, and the ticket.

[click] Level 1, always: the name and the description of every skill sit in the window from the start, one line per skill. The provider's docs: "until a Skill is triggered, only its name and description occupy context." They put it at about 100 tokens per skill. The tools that load a skill sit there too. In the exercise the framework adds three: get_skill_instructions for the body, get_skill_reference for a reference, get_skill_script for a script. Their definitions, and the framework's text on how to use skills in the instructions, cost about 800 tokens on every call, the one description included (measured on a run of the exercise: about 400 for the three definitions, about 400 for the text). That cost is paid once, however many skills you add. And this one line decides if the rest is ever read. That is the cost we named in the trade, and Part 2 starts there.

[click] Level 2, on a match: when a ticket matches a description, the agent reads the body of SKILL.md, and "only then does this content enter the context window". The docs advise a body under 500 lines; the refund body is about 340 tokens, as long as the procedure file it came from.

[click] Level 3, when a step needs it: "Reference files load into context when read. Scripts run through bash, and only their output enters context." Source for all three: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview, and the 500 lines from https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices.

Link back to the introduction: a tool's name and description sit in the window, and its result enters it. A skill works the same way, one level deeper: the description sits in the window like a tool's, and the body enters like a tool result. This is load it just in time, three times over.

The runbook: the spine always, the page when the ticket needs it, the appendix only for the step that needs it.

Bridge: level 3 has one part that never enters the window at all.
