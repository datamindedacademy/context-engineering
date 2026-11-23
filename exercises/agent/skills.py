"""The agent's skills. Yours to write (Skills exercise, medium level).

A skill is a folder in `agent/skills/` with a SKILL.md in it:

    agent/skills/broken-item/
        SKILL.md          front matter (name, description), then the procedure
        scripts/          optional: scripts the agent can run

Three things make skills work, and you write the first two here:

1. One line per skill, in the instructions: its name and its description.
   The model reads these lines at every call. They are all it knows about
   a skill until it loads it.
2. A tool that returns the body of one SKILL.md. The model calls it when a
   ticket matches a description. Only then does the procedure enter the
   window, as a tool result.
3. (Advanced A) A tool that runs a script of a skill and returns what the
   script prints. The script's code never enters the window.
"""

from pathlib import Path

SKILLS = Path(__file__).parent / "skills"
EXERCISES = Path(__file__).resolve().parent.parent


def read_skill(folder: Path) -> tuple[dict, str]:
    """The front matter and the body of the SKILL.md in a skill's folder. Provided."""
    raw = (folder / "SKILL.md").read_text()
    meta = {}
    if raw.startswith("---\n"):
        head, _, raw = raw[4:].partition("\n---\n")
        for line in head.splitlines():
            key, _, value = line.partition(":")
            meta[key.strip()] = value.strip().strip('"')
    return meta, raw.strip()


def skill_folders() -> list[Path]:
    """Every folder in agent/skills/ that has a SKILL.md. Provided."""
    return sorted(p.parent for p in SKILLS.glob("*/SKILL.md"))


def skill_list() -> str:
    """The section of the instructions that lists the skills.

    TODO 1: return a `## Skills` section. Say in one or two sentences what a
    skill is and that the agent must load one before it handles a ticket that
    matches. Then one line per skill: `- name: description`.

    Use skill_folders() and read_skill(). Return "" when there are no skills.
    """
    return ""


def make_skill_tools() -> list:
    """The tools that let the model use skills."""

    def load_skill(name: str) -> str:
        """TODO 2: write this description for the model. When must it call this tool?

        Args:
            name: TODO 2: what is a name, and where does the model find it?
        """
        # TODO 2: return the body of the skill's SKILL.md (not its front matter).
        # If there is no skill with that name, return a message that lists the
        # names that do exist, so the model can try again.
        return "Not written yet."

    # TODO 3 (advanced A): a tool run_skill_script(name, script, arguments) that
    # runs agent/skills/<name>/scripts/<script> and returns what it printed.
    # Run it with subprocess, from the exercises/ folder:
    #   subprocess.run([sys.executable, str(path), *arguments], cwd=EXERCISES,
    #                  env={**os.environ, "PYTHONPATH": str(EXERCISES)},
    #                  capture_output=True, text=True, timeout=30)
    # Refuse a script that is not inside the skill's scripts/ folder.

    return [load_skill]
