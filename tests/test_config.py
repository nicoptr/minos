from pathlib import Path

import pytest

from minos.config import Settings


def test_from_env_applies_defaults(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("POLIBENCH_API_URL", "http://backend:8000/api/v1/")
    monkeypatch.setenv("MINOS_API_TOKEN", "secret")

    settings = Settings.from_env()

    assert settings.polibench_api_url == "http://backend:8000/api/v1"
    assert settings.poll_interval_seconds == 10
    assert settings.work_dir == Path("/tmp/minos")


def test_from_env_requires_polibench_url(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("POLIBENCH_API_URL", raising=False)
    monkeypatch.setenv("MINOS_API_TOKEN", "secret")

    with pytest.raises(KeyError):
        Settings.from_env()
