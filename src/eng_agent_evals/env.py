"""Load settings such as OPENAI_API_KEY from the project's `.env` file.

The file is gitignored; `.env.example` lists the settings it can hold.
"""

from __future__ import annotations

from pathlib import Path

from dotenv import load_dotenv

ENV_FILE = Path(__file__).resolve().parents[2] / ".env"


def load_env(path: Path = ENV_FILE) -> bool:
    """Load `path` into the environment if it exists, and return whether it did.

    Variables already set win over the file, so CI secrets and one-off
    `export`s take precedence over a local `.env`.
    """
    return load_dotenv(path, override=False)
