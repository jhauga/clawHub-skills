# Reddit

Verified: 2026-12-07. Check first: Reddit's announcements on <https://www.reddit.com/r/redditdev/> (the Responsible Builder Policy, November 11, 2025, and later updates), <https://redditinc.com/policies>, and each subreddit's rules.

## At a glance

| Item | Value |
| --- | --- |
| Title | 300 characters |
| Text post | 40,000 characters |
| Comment | 10,000 characters |
| Hashtags | None; subreddits and post flairs do that job |
| Media | Images, GIFs, video, galleries; per-subreddit permissions |
| API | Data API access now needs Reddit's approval; new public API requests closed October 31, 2026; third-party apps are moving to the Developer Platform |

## Post types

Text, link, image or gallery, video, poll, and crossposts. Every post lives in a subreddit with its own rules, flairs and allowed post types.

## Writing for it

- Read the subreddit's rules and recent top posts before writing. Many forbid self-promotion outright, require a flair, or allow it only on set days or in a weekly thread.
- Lead with value: the explanation, the code, the lesson, the numbers. The link, if allowed, is a footnote.
- Answer every reply; disappearing after a link post marks an account as a spammer.
- Disclose that you made the thing: "I built this" reads honestly; posing as a fan of your own project gets accounts banned.
- Reddit threads are cited heavily in AI answers and Google results, so a genuinely useful answer keeps working for months ([../seo-geo-aeo.md](../seo-geo-aeo.md)).

## What the feed rewards

Upvotes relative to time and the subreddit's size, and comment activity. Moderators and the subreddit's own automated rules (minimum account age or karma, domain filters) often remove posts before anyone sees them.

## API

- **Status (December 2026):** Reddit introduced the Responsible Builder Policy in November 2025 and closed self-service Data API access; every new OAuth client needs prior approval. Logged-out `.json` endpoints stopped in May 2026, new requests for public API access stopped on October 31, 2026, RSS feeds end on November 13, 2026, and Reddit says remaining public Data API access ends in March 2027 for apps not moved to its Developer Platform (Devvit).
- **Existing approved credentials:** OAuth 2.0; about 100 queries per minute per client; a descriptive `User-Agent` is required.
- **Bots:** from March 31, 2026, approved automated accounts show an "[App]" label on their profile.
- For posting your own project announcements, post by hand.

## Rules that bite

- Site-wide rules ban spam, vote manipulation (asking friends or alts to upvote), ban evasion and using multiple accounts to boost content.
- Reddit may ask accounts to prove they are human (2026); automated accounts must use the approved route and label.
