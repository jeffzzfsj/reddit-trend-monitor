"""Application scope and environment configuration."""

from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv


# This tuple is deliberately fixed so the code matches the declared API scope.
SUBREDDITS: tuple[str, ...] = (
    "SideProject",
    "startups",
    "Entrepreneur",
    "SaaS",
    "smallbusiness",
    "EntrepreneurRideAlong",
)

KEYWORDS: tuple[str, ...] = (
    "launched",
    "built this",
    "side project",
    "new app",
    "saas",
    "prototype",
)


@dataclass(frozen=True, slots=True)
class Settings:
    client_id: str
    client_secret: str
    user_agent: str
    posts_per_subreddit: int = 50

    @classmethod
    def from_env(cls) -> "Settings":
        load_dotenv()
        values = {
            "client_id": os.getenv("REDDIT_CLIENT_ID", "").strip(),
            "client_secret": os.getenv("REDDIT_CLIENT_SECRET", "").strip(),
            "user_agent": os.getenv("REDDIT_USER_AGENT", "").strip(),
        }
        missing = [name for name, value in values.items() if not value]
        if missing:
            env_names = ", ".join(f"REDDIT_{name.upper()}" for name in missing)
            raise ValueError(f"Missing required environment variable(s): {env_names}")

        try:
            posts_per_subreddit = int(os.getenv("POSTS_PER_SUBREDDIT", "50"))
        except ValueError as exc:
            raise ValueError("POSTS_PER_SUBREDDIT must be an integer") from exc
        if not 1 <= posts_per_subreddit <= 100:
            raise ValueError("POSTS_PER_SUBREDDIT must be between 1 and 100")

        return cls(**values, posts_per_subreddit=posts_per_subreddit)
