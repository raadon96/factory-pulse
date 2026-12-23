from pathlib import Path

import pytest

from factory_pulse.settings import PROJECT_ROOT, Settings


def test_data_dir_defaults_to_project_data(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("FP_DATA_DIR", raising=False)

    # skip .env so a local override cannot change the result
    settings = Settings(_env_file=None)

    assert settings.data_dir == PROJECT_ROOT / "data"


def test_env_var_overrides_data_dir(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    monkeypatch.setenv("FP_DATA_DIR", str(tmp_path))

    settings = Settings(_env_file=None)

    assert settings.data_dir == tmp_path
    assert settings.raw_dir == tmp_path / "raw"
