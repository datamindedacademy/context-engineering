~2 min. Under the hood, a skill is a folder on disk. This is the folder of the broken-item skill from the exercise. Anthropic's launch post describes skills as "folders that include instructions, scripts, and resources" (https://claude.com/blog/skills).

[click] SKILL.md is the only file a skill needs. It opens with the front matter, a few fields at the top of the file that the agent reads first, and then holds the procedure in plain Markdown: the team's steps and the form of the reply. For the broken-item skill that is the support team's procedure, almost word for word.

[click] A scripts folder holds code the agent can run. This skill has one script, refund_facts.py: it prints the facts and the sums of an order, such as the delivery date and the days since delivery. Why is that a script and not a step in the text? We come back to that at the end of this part, when we see what enters the window.

[click] A references folder holds longer documents that only some tickets need. The two files here are a what if, made up for the slide: the skill of the exercise has none, because its procedure is short. partner-items.md would hold what to do with an item sold by a partner; warranty.md what to tell a customer whose item broke after the 30 days, since step 4 of the skill says to tell them about the warranty. Part 2 comes back to when a reference is worth it.

[click] And where does the folder live? In the repo: a project skill, and everyone who works in that repo gets it. Or in your home folder: a personal skill, in all your projects. The standard does not fix the place: its guide for tool makers says that most tools look in both, the project and the user's home folder, and that "the Agent Skills specification does not mandate where skill directories live" (https://agentskills.io/client-implementation/adding-skills-support). One coding agent's docs put it this way: "Save it under your home directory to get it in every project, commit it to a repository to share it with everyone who works there" (https://code.claude.com/docs/en/skills). The exact folder names differ per tool. For the support team, the repo is the natural place: the procedure is the team's, so the team shares one copy.

The runbook: the folder is the runbook itself, the page of steps plus the tools and the appendix that sit next to it on the shelf. On the team's shelf, or on your own desk.

Bridge: what does the agent read first in SKILL.md?
