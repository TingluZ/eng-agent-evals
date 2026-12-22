"""Load settings such as OPENAI_API_KEY from the project's `.env` file.

The file is gitignored; `.env.example` lists the settings it can hold.
"""

from __future__ import annotations

from pathlib import Path

from dotenv import load_dotenv

ENV_FILE = Path(__file__).resolve().parents[2] / ".env"


def load_env(path: Path = ENV_FILE) -> bool:
    """Load `path` into the environment if it exists, and return whether it did.

    The file wins over variables already set, so a stale key exported in a
    shell profile cannot shadow the one in `.env`. CI has no `.env` and uses
    its secrets unchanged.
    """
    return load_dotenv(path, override=True)
