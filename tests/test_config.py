import pytest
from rawprice_job.config import load_settings

def test_path_wins_over_env_var(monkeypatch):
    monkeypatch.setenv("RAWPRICE_INPUT_PATH", "from_env.csv")
    settings = load_settings("from_cli.csv")
    assert settings.input_path == "from_cli.csv"

def test_env_win_when_no_cli_path(monkeypatch):
    monkeypatch.setenv("RAWPRICE_INPUT_PATH", "from_env.csv")
    settings = load_settings()
    assert settings.input_path == "from_env.csv"

def test_when_nothing_is_set(monkeypatch):
    monkeypatch.delenv("RAWPRICE_INPUT_PATH",raising=False)
    with pytest.raises(ValueError):
        settings = load_settings()
    
