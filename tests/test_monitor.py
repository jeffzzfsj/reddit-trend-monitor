from datetime import datetime, timezone
from types import SimpleNamespace

from reddit_trend_monitor.config import SUBREDDITS, Settings
from reddit_trend_monitor.monitor import find_keywords, scan


NOW = datetime(2026, 8, 10, 10, 0, tzinfo=timezone.utc)


class FakeCommunity:
    def __init__(self, name, submissions, calls):
        self.name = name
        self.submissions = submissions
        self.calls = calls

    def new(self, *, limit):
        self.calls.append((self.name, limit))
        return self.submissions


class FakeReddit:
    def __init__(self, submissions):
        self.submissions = submissions
        self.calls = []

    def subreddit(self, name):
        return FakeCommunity(name, self.submissions.get(name, []), self.calls)


def make_submission(**overrides):
    values = {
        "id": "abc123",
        "title": "I launched a new app",
        "selftext": "A small side project prototype",
        "created_utc": NOW.timestamp(),
        "score": 10,
        "num_comments": 4,
        "permalink": "/r/SideProject/comments/abc123/example/",
        "subreddit": SimpleNamespace(display_name="SideProject"),
    }
    values.update(overrides)
    return SimpleNamespace(**values)


def test_find_keywords_is_case_insensitive():
    assert find_keywords("My NEW APP", "A SaaS prototype") == (
        "new app",
        "saas",
        "prototype",
    )


def test_scan_uses_only_fixed_communities_and_ranks_results():
    reddit = FakeReddit({"SideProject": [make_submission()]})
    settings = Settings("id", "secret", "agent", posts_per_subreddit=12)

    results = scan(reddit, settings, now=NOW)

    assert [name for name, _ in reddit.calls] == list(SUBREDDITS)
    assert all(limit == 12 for _, limit in reddit.calls)
    assert len(results) == 1
    assert results[0].post_id == "abc123"
    assert results[0].url.startswith("https://www.reddit.com/r/SideProject/")
    assert not hasattr(results[0], "body")
    assert not hasattr(results[0], "author")


def test_scan_ignores_non_matching_submission():
    submission = make_submission(title="A general question", selftext="No signal here")
    reddit = FakeReddit({"startups": [submission]})

    assert scan(reddit, Settings("id", "secret", "agent"), now=NOW) == []
