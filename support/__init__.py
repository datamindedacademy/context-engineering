"""The code that runs the exercises. Provided: you do not need to read it."""

from pathlib import Path

from dotenv import load_dotenv

EXERCISES = Path(__file__).resolve().parent.parent / "exercises"

load_dotenv(EXERCISES / ".env")  # the model settings
