from datetime import datetime, timedelta, timezone

from reddit_trend_monitor.scoring import trend_score


NOW = datetime(2026, 8, 10, tzinfo=timezone.utc)


def test_score_is_bounded():
    result = trend_score(
        score=1_000_000,
        comment_count=1_000_000,
        created_at=NOW,
        keyword_matches=100,
        now=NOW,
    )
    assert result == 100.0


def test_fresh_engaged_post_scores_higher():
    common = {"keyword_matches": 1, "now": NOW}
    fresh = trend_score(
        score=20,
        comment_count=10,
        created_at=NOW - timedelta(hours=1),
        **common,
    )
    old = trend_score(
        score=1,
        comment_count=0,
        created_at=NOW - timedelta(days=2),
        **common,
    )
    assert fresh > old
