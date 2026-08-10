# Reddit Trend Monitor

A personal, non-commercial, read-only Reddit trend monitoring tool. It uses
Reddit's OAuth Data API through [PRAW](https://praw.readthedocs.io/) to find
emerging product and startup discussions in a small, explicit set of public
communities.

## Purpose

This application monitors public discussions related to:

- new products
- developer tools
- startups
- SaaS
- AI applications
- unmet user needs

It produces a ranked list that links back to the original Reddit submissions.
It is an MVP for personal trend research, not a commercial service.

## Exact Reddit API scope

The monitored communities are fixed in
[`src/reddit_trend_monitor/config.py`](src/reddit_trend_monitor/config.py):

- r/SideProject
- r/startups
- r/Entrepreneur
- r/SaaS
- r/smallbusiness
- r/EntrepreneurRideAlong

For each community, the app requests a limited number of recent public
submissions with PRAW's `subreddit.new()` listing. Keyword matching and trend
scoring happen locally. It does **not** search all subreddits.

The application is read-only and does not:

- post or comment
- vote
- send private messages
- perform moderation actions
- profile Reddit users
- scrape Reddit pages
- train or fine-tune AI/ML models

## Data processing

For matching, the application temporarily processes a submission's title and
text. Its output contains only:

- post ID and title
- subreddit
- creation timestamp
- score and comment count
- matched keyword(s) and calculated trend score
- a link to the original Reddit post

No Reddit data is stored by the application. Output is written to the terminal
or, when explicitly requested, to standard output as JSON. The app does not
collect usernames, profiles, comments, private data, or user credentials. See
[PRIVACY.md](PRIVACY.md) for the concise privacy and retention statement.

## Trend score

The score is a transparent 0-100 heuristic. It combines:

- keyword matches: up to 30 points
- submission score: up to 25 points
- comment count: up to 25 points
- freshness over the first 24 hours: up to 20 points

It is intended only to sort the current run's results; it is not a prediction
and does not profile individual Reddit users.

## Setup

Requirements: Python 3.10+ and a Reddit **script** application approved for
this use case.

```bash
git clone https://github.com/jeffzzfsj/reddit-trend-monitor.git
cd reddit-trend-monitor
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Add the credentials issued for your Reddit application to `.env`:

```dotenv
REDDIT_CLIENT_ID=your_client_id
REDDIT_CLIENT_SECRET=your_client_secret
REDDIT_USER_AGENT=reddit-trend-monitor/0.1 by u/your_reddit_username
```

Do not commit `.env`; it is ignored by Git.

## Run

Run one bounded scan (50 newest submissions per configured community):

```bash
reddit-trend-monitor
```

Return at most 10 matches as JSON:

```bash
reddit-trend-monitor --json --limit 10
```

The tool exits after the scan. Scheduling, if desired, should be handled by the
operator (for example with cron) at a frequency consistent with Reddit's API
limits and the application's approval.

## Development

```bash
python -m pip install -e '.[dev]'
pytest
```

Tests use fake PRAW objects and make no network requests.

## Responsible use

Use this application only after Reddit approves the described use case. Keep
the OAuth identity and user agent accurate, honor Reddit's rate limits and
terms, and delete any exported data when it is no longer needed. This repository
does not itself grant access to Reddit's API.

## Attribution

Adapted from [AlexAbbamondi/Reddit-Monitor](https://github.com/AlexAbbamondi/Reddit-Monitor),
which is available under the MIT License. The original copyright notice is
preserved in [LICENSE](LICENSE). This version replaces the original all-Reddit
medical-keyword/email-alert use case with the limited, read-only trend-monitoring
scope documented above.

## License

[MIT](LICENSE)
