# Privacy and Data Retention

Reddit Trend Monitor is a personal command-line application. It has no users,
accounts, cookies, analytics, advertising, or telemetry.

## Reddit data used

During a scan, the application reads recent public submissions from the six
communities listed in the README. It temporarily processes the post ID, title,
text, subreddit, creation time, score, comment count, and permalink. It does not
request or process Reddit usernames, profiles, private messages, or private
content.

## Purpose

The data is used only to match product/startup keywords, calculate a simple
trend score, and link the operator back to the original Reddit submission. It
is not used for advertising, user profiling, surveillance, or AI/ML training.

## Storage and sharing

The application has no database and does not persist Reddit data. Results are
printed to standard output. If the operator redirects or exports that output,
the operator controls the resulting local file and should delete it when it is
no longer needed. The application does not send data to third parties.

## Removal and access termination

Because the application does not maintain a data store, there is no retained
Reddit content to remove. If Reddit revokes API access or the operator stops
using the application, the operator must stop running it and delete any output
files they created.

Questions about this repository can be submitted through GitHub Issues.
