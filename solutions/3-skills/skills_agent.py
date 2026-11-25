"""Skills exercise: what the chapter connects to the agent. One possible solution.

Copy it over exercises/3-skills/skills_agent.py, and the skills/ folder over
exercises/3-skills/skills/, to use it.
"""

from pathlib import Path

from agno.skills import LocalSkills, Skills

# Every folder in 3-skills/skills/ with a SKILL.md is a skill.
skills = Skills(loaders=[LocalSkills(str(Path(__file__).parent / "skills"))])

# The list of skills (one name and one description per skill) goes in the instructions.
# With a full system message, Agno does not add it by itself.
instructions = "\n" + skills.get_system_prompt_snippet()
