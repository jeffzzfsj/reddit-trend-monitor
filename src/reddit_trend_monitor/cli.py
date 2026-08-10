"""Command-line entry point."""

from __future__ import annotations

import argparse
import json
import sys

from .config import Settings
from .monitor import create_reddit, scan


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Scan six configured subreddits for product/startup trends."
    )
    parser.add_argument("--json", action="store_true", help="print results as JSON")
    parser.add_argument(
        "--limit",
        type=int,
        default=20,
        help="maximum results to print (default: 20)",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.limit < 1:
        print("error: --limit must be at least 1", file=sys.stderr)
        return 2

    try:
        settings = Settings.from_env()
        results = scan(create_reddit(settings), settings)[: args.limit]
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    except Exception as exc:  # PRAW exposes multiple API/network exception types.
        print(f"Reddit API request failed: {exc}", file=sys.stderr)
        return 1

    if args.json:
        print(
            json.dumps(
                [item.to_dict() for item in results], indent=2, ensure_ascii=False
            )
        )
    elif not results:
        print("No matching trends found in this scan.")
    else:
        for item in results:
            keywords = ", ".join(item.matched_keywords)
            print(f"[{item.trend_score:6.2f}] r/{item.subreddit}: {item.title}")
            print(f"         keywords: {keywords}")
            print(f"         {item.url}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
