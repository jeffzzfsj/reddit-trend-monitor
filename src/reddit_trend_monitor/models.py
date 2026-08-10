"""Small output model containing no Reddit user information."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime
from typing import Any


@dataclass(frozen=True, slots=True)
class TrendResult:
    post_id: str
    title: str
    subreddit: str
    created_at: datetime
    score: int
    comment_count: int
    matched_keywords: tuple[str, ...]
    trend_score: float
    url: str

    def to_dict(self) -> dict[str, Any]:
        result = asdict(self)
        result["created_at"] = self.created_at.isoformat()
        result["matched_keywords"] = list(self.matched_keywords)
        return result
