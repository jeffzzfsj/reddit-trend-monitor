import pytest

from reddit_trend_monitor.config import Settings


REQUIRED_ENV = {
    "REDDIT_CLIENT_ID": "client",
    "REDDIT_CLIENT_SECRET": "secret",
    "REDDIT_USER_AGENT": "reddit-trend-monitor/0.1 by u/tester",
}


def test_settings_from_env(monkeypatch):
    for name, value in REQUIRED_ENV.items():
        monkeypatch.setenv(name, value)
    monkeypatch.setenv("POSTS_PER_SUBREDDIT", "25")

    settings = Settings.from_env()

    assert settings.posts_per_subreddit == 25
    assert settings.client_id == "client"


def test_settings_rejects_unbounded_limit(monkeypatch):
    for name, value in REQUIRED_ENV.items():
        monkeypatch.setenv(name, value)
    monkeypatch.setenv("POSTS_PER_SUBREDDIT", "101")

    with pytest.raises(ValueError, match="between 1 and 100"):
        Settings.from_env()
