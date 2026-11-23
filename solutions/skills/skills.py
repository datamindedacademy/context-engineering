"""Skills exercise: the skill loader. One possible solution, with advanced A.

Copy it over exercises/agent/skills.py to use it, and copy the folder
solutions/skills/skills/ to exercises/agent/skills/.
"""

import os
import subprocess
import sys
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
    """The section of the instructions that lists the skills: one line each."""
    folders = skill_folders()
    if not folders:
        return ""
    lines = [
        "## Skills",
        "",
        "A skill is a procedure of the support team for one kind of ticket. Before you handle a ticket, "
        "check this list. If a skill matches, call load_skill with its name first, and follow what it says. "
        "If none matches, go on without one.",
        "",
    ]
    for folder in folders:
        meta, _ = read_skill(folder)
        lines.append(f"- {meta.get('name', folder.name)}: {meta.get('description', '')}")
    return "\n".join(lines)


def make_skill_tools() -> list:
    """The tools that let the model use skills."""
    names = {read_skill(f)[0].get("name", f.name): f for f in skill_folders()}

    def load_skill(name: str) -> str:
        """Load a skill: the support team's procedure for one kind of ticket. Call it before you act on a ticket that matches a skill in the Skills list.

        Returns the procedure. Follow its steps in order.

        Args:
            name: The name of the skill, exactly as in the Skills list.
        """
        if name not in names:
            return f"No skill named {name!r}. The skills are: {', '.join(names) or 'none'}."
        return read_skill(names[name])[1]

    def run_skill_script(name: str, script: str, arguments: list[str]) -> str:
        """Run a script of a skill and return what it prints. Use it only when the skill's procedure tells you to.

        Args:
            name: The name of the skill.
            script: The file name of the script, as the procedure gives it.
            arguments: The arguments, in the order the procedure gives them.
        """
        if name not in names:
            return f"No skill named {name!r}. The skills are: {', '.join(names) or 'none'}."
        scripts = (names[name] / "scripts").resolve()
        path = (scripts / script).resolve()
        if scripts not in path.parents or not path.is_file():
            found = ", ".join(p.name for p in scripts.glob("*.py")) or "none"
            return f"No script {script!r} in skill {name!r}. Its scripts are: {found}."
        run = subprocess.run([sys.executable, str(path), *map(str, arguments)], cwd=EXERCISES,
                             env={**os.environ, "PYTHONPATH": str(EXERCISES)},
                             capture_output=True, text=True, timeout=30)
        return run.stdout.strip() if run.returncode == 0 else f"The script failed: {run.stderr.strip()[-500:]}"

    return [load_skill, run_skill_script]
