"""Read-only PRAW access and local trend detection."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Iterable

import praw

from .config import KEYWORDS, SUBREDDITS, Settings
from .models import TrendResult
from .scoring import trend_score


def create_reddit(settings: Settings) -> praw.Reddit:
    reddit = praw.Reddit(
        client_id=settings.client_id,
        client_secret=settings.client_secret,
        user_agent=settings.user_agent,
        check_for_async=False,
    )
    reddit.read_only = True
    return reddit


def find_keywords(title: str, body: str) -> tuple[str, ...]:
    searchable = f"{title}\n{body}".casefold()
    return tuple(keyword for keyword in KEYWORDS if keyword.casefold() in searchable)


def scan(
    reddit: Any,
    settings: Settings,
    *,
    now: datetime | None = None,
) -> list[TrendResult]:
    """Fetch bounded public listings and return locally ranked matches."""
    current = now or datetime.now(timezone.utc)
    results: list[TrendResult] = []

    for community in SUBREDDITS:
        submissions: Iterable[Any] = reddit.subreddit(community).new(
            limit=settings.posts_per_subreddit
        )
        for submission in submissions:
            title = str(submission.title)
            # selftext is used transiently for matching and is not retained.
            matches = find_keywords(title, str(submission.selftext or ""))
            if not matches:
                continue

            created_at = datetime.fromtimestamp(float(submission.created_utc), timezone.utc)
            score = int(submission.score)
            comment_count = int(submission.num_comments)
            permalink = str(submission.permalink)
            results.append(
                TrendResult(
                    post_id=str(submission.id),
                    title=title,
                    subreddit=str(submission.subreddit.display_name),
                    created_at=created_at,
                    score=score,
                    comment_count=comment_count,
                    matched_keywords=matches,
                    trend_score=trend_score(
                        score=score,
                        comment_count=comment_count,
                        created_at=created_at,
                        keyword_matches=len(matches),
                        now=current,
                    ),
                    url=f"https://www.reddit.com{permalink}",
                )
            )

    return sorted(results, key=lambda item: item.trend_score, reverse=True)
