"""The code that runs the exercises. Provided: you do not need to read it."""

import sys
from pathlib import Path

from dotenv import load_dotenv

EXERCISES = Path(__file__).resolve().parent.parent / "exercises"

load_dotenv(EXERCISES / ".env")  # the model settings

# A Python file in a chapter folder can be imported by its name. For example
# exercises/1-rag/search.py:  from search import search_policies
for chapter in sorted(EXERCISES.glob("[0-9]-*")):
    if str(chapter) not in sys.path:
        sys.path.append(str(chapter))
