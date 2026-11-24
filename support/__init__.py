"""The code that runs the exercises. Provided: you do not need to read it."""

from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent.parent / "exercises" / ".env")  # the model settings
