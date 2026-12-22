"""Tests for loading settings from a .env file. Uses temporary files, never the real .env."""

from __future__ import annotations

import os

from eng_agent_evals.env import ENV_FILE, load_env


def test_loads_variables_from_the_file(tmp_path, monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    env = tmp_path / ".env"
    env.write_text("OPENAI_API_KEY=sk-test-from-file\n")
    assert load_env(env) is True
    assert os.environ["OPENAI_API_KEY"] == "sk-test-from-file"


def test_variables_already_set_take_precedence(tmp_path, monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "sk-from-shell")
    env = tmp_path / ".env"
    env.write_text("OPENAI_API_KEY=sk-test-from-file\n")
    load_env(env)
    assert os.environ["OPENAI_API_KEY"] == "sk-from-shell"


def test_missing_file_is_not_an_error(tmp_path):
    assert load_env(tmp_path / "absent.env") is False


def test_default_file_is_at_the_project_root():
    assert ENV_FILE.name == ".env"
    assert (ENV_FILE.parent / "pyproject.toml").exists()
