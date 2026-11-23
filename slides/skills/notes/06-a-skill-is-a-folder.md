~1.5 min. Under the hood, a skill is a folder on disk. This is the real folder of the broken-item skill from the exercise. Anthropic's launch post describes skills as "folders that include instructions, scripts, and resources" (https://claude.com/blog/skills).

[click] SKILL.md is the only file a skill needs. It opens with the front matter, a few fields at the top of the file that the agent reads first, and then holds the procedure in plain Markdown: the team's steps and the form of the reply. For the broken-item skill that is the support team's procedure, almost word for word.

[click] A scripts folder holds code the agent can run. This skill has one script, refund_facts.py: it prints the facts and the sums of an order, such as the delivery date and the days since delivery. Why is that a script and not a step in the text? We come back to that at the end of this part, when we see what enters the window.

[click] A references folder holds longer documents that only some tickets need. This skill has none: its procedure is short. Part 2 comes back to when a reference is worth it.

The runbook: the folder is the runbook itself, the page of steps plus the tools and the appendix that sit next to it on the shelf.

Bridge: what does the agent read first in SKILL.md?
