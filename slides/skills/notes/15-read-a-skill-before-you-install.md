Say you find a trip-planning skill online, with better hotel picks than yours. A skill is a procedure that the agent follows, plus code that the agent runs, both with your access. It is a drawer from a stranger in your filing cabinet: the agent follows a page in it as if you wrote it. A skill from an unknown author is the same risk as a script from an unknown author. So read it before you install it.

[click] First SKILL.md, the procedure that the agent follows.

[click] Then the scripts, and what they depend on.

[click] And every place where the skill reaches an external address: a web address in SKILL.md, a network call in a script or in a dependency. Find every one. A single line can tell the agent to send the trip file, with the traveller's decisions in it, to that address. The model provider's rule: "Use Skills only from trusted sources: those you created yourself or obtained from Anthropic." It names the risks as "data exfiltration, unauthorized system access, or other security risks". Source: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview. A skill you wrote and tested, or read line by line, is one you can let the agent load on every trip.
