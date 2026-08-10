"""Transparent, deterministic trend-scoring heuristic."""

from __future__ import annotations

import math
from datetime import datetime, timezone


def trend_score(
    *,
    score: int,
    comment_count: int,
    created_at: datetime,
    keyword_matches: int,
    now: datetime | None = None,
) -> float:
    """Return a bounded 0-100 score based on content and engagement signals."""
    current = now or datetime.now(timezone.utc)
    if created_at.tzinfo is None:
        created_at = created_at.replace(tzinfo=timezone.utc)

    age_hours = max(0.0, (current - created_at).total_seconds() / 3600)
    keyword_points = min(max(keyword_matches, 0), 3) * 10
    score_points = min(25.0, math.log1p(max(score, 0)) * 8)
    comment_points = min(25.0, math.log1p(max(comment_count, 0)) * 8)
    freshness_points = max(0.0, 20.0 * (1.0 - age_hours / 24.0))
    return round(
        min(100.0, keyword_points + score_points + comment_points + freshness_points),
        2,
    )
