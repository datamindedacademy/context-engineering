On disk, the drawer is a folder. The Agent Skills specification defines a skill as a folder with a SKILL.md file. Source: https://agentskills.io/specification. Here is the trip planner's folder, trip-planning.

[click] First, SKILL.md. Its top lines are the metadata: the name and the description. Under them comes the planning procedure. The format calls this part the instructions; in this course that word stays for the text at the start of every context.

[click] Next to it, three more files: the itinerary format, a file only for trips to more than one city, and a file only for trips with children. These are resources: files that SKILL.md points to, read only when a trip needs them. That keeps SKILL.md short. Two of the five sections, the planning steps and adding up the costs, are now in SKILL.md. The other three each get their own file.

[click] And a folder called scripts, with code in the skill that the agent can run. It holds one script, budget_check.py, which adds up the costs. The agent runs it with a tool that runs code, which the harness gives it in this chapter. We come back to why that step is code later in the chapter. Open SKILL.md. The first lines are the most important ones.
