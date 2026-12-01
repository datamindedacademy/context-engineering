~2.5 min. Nothing here is new machinery. You know all of it from the Introduction: a tool list, a tool call, a tool result.

The skills are folders outside the window. When the agent starts, the harness reads the front matter of each folder and adds one line per skill to the window: its name and its description. You did not write these lines, and they are not part of your instructions. The harness adds them, next to the instructions, the way it adds the tool list. It also adds one tool to the tool list: a tool that loads a skill by name. Its name differs per agent. In Claude Code it is called Skill, in Gemini CLI activate_skill, and in the exercise get_skill_instructions. On the Claude API there is no special tool: the model reads the file with its shell.

[click] A request comes in. The model reads the descriptions, as it reads everything in its window, and one of them fits the request.

[click] So the model writes a tool call: load the skill refund. This is an ordinary tool call. The model chooses to make it, as it chooses any tool.

[click] The harness reads SKILL.md from that folder and returns the body as the tool result. The steps are now in the window, and the model follows them. The other two skills are still only a line each.

Sources: https://code.claude.com/docs/en/skills, https://geminicli.com/docs/cli/skills/, https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview

Bridge: this way of loading has a name.
