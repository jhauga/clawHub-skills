# Posting APIs: Who Has One and How to Use It

Verified: 2026-12-07. Each platform file has the posting flow and sources; this file compares them and covers the habits every integration needs.

## Who has a posting API

| Platform | Posting API | Cost | Gate before public posting | Default posting limits |
| --- | --- | --- | --- | --- |
| X | X API v2 | Pay per use (credits) | None beyond a paid developer account; automated accounts must be labeled | Per-endpoint rate limits; spending cap you set |
| Threads | Threads API | None listed | Meta App Review for other people's accounts | 250 posts, 1,000 replies a day per profile |
| Instagram | Instagram Platform, Content Publishing | None listed | Professional account; Meta App Review for other people's accounts | 50 or 100 posts a day per account (read the account's quota endpoint) |
| Facebook | Graph API, Pages and Reels | None listed | Meta App Review; Pages only | 30 Reels a day per Page via API |
| TikTok | Content Posting API | None listed | **Audit**: unaudited apps post privately only | About 15 posts a day per creator; 6 init calls a minute per token |
| YouTube | Data API v3 | Free, quota | **Audit**: unverified projects upload privately only | 100 uploads a day per project by default |
| LinkedIn | Posts API | Free | Self-serve for your own profile; vetted Community Management API for Pages | Development tier 500 calls a day per app |
| Pinterest | API v5 | Free | Trial works on your own account; Standard access by review | Per-endpoint rate limits |
| Bluesky | AT Protocol | Free | None | 5,000 write points an hour, 35,000 a day |
| Mastodon | Mastodon REST API | Free | Server rules; some ban bots | 300 requests per 5 minutes per account |
| Reddit | Data API | Free tier with approval | Approval under the Responsible Builder Policy; new requests closed Oct 31, 2026 | About 100 queries a minute per client |
| GIPHY | Upload API | Free | Production key by approval (beta keys: 10 uploads a day) | 100 calls an hour on beta keys |
| Telegram | Bot API | Free | None | Flood limits per chat |
| Snapchat, WhatsApp Channels | Partner-only or none | | | |

"None listed" means the platform's documentation shows no fee for the API itself; access still needs an app and permissions.

## Patterns every integration needs

- **Create, then publish.** Meta (Instagram, Threads, Facebook Reels), TikTok, Pinterest video and Bluesky video all upload or register media first, wait for processing, then publish. Poll the status; do not sleep a fixed time and hope.
- **Public media URLs** (Instagram, Threads, TikTok `PULL_FROM_URL`) must be reachable by the platform: no login, no robots.txt block, no expiring link that dies before processing. TikTok's pull mode needs a verified domain or URL prefix.
- **Idempotency:** record each post's returned ID before anything else, and check the record before retrying, so a timeout does not double-post. Mastodon accepts an `Idempotency-Key` header.
- **Rate limits:** read the response headers (`x-rate-limit-*` on X, `X-RateLimit-*` on Mastodon, `ratelimit-*` on Bluesky, Meta's `X-App-Usage` and `X-Business-Use-Case-Usage`), back off exponentially on 429, and never run parallel posters against one account.
- **Tokens:** short-lived access tokens plus refresh tokens (TikTok access tokens last 24 hours; Meta long-lived tokens about 60 days; LinkedIn member tokens about 60 days). Refresh before expiry, and alert a person when a refresh fails rather than retrying forever.
- **Secrets:** app secrets, tokens and app passwords live in environment variables, the operating system's credential store or a secrets manager. Never in a repository, a prompt, a log or a screenshot. Log post IDs and status codes, not request bodies with tokens.
- **Least privilege:** request only the scopes the job needs (post, not read DMs).
- **Versioning:** Meta Graph (`v26.0`), LinkedIn (`LinkedIn-Version: YYYYMM`) and others retire versions; pin one, and watch the changelogs.

## Unified posting APIs

Services that wrap many platforms behind one API (Ayrshare, Late, Publer, Postiz's API, bundle.social, Blotato, Upload-Post and others) carry their own audited apps, so TikTok and YouTube posts can be public without your own audit. Trade-offs: a monthly fee, another party holding your tokens, and their limits on top of the platform's. Postiz and Mixpost can be self-hosted, but then you need your own platform app approvals again.

## Browser automation is not an API

Driving a browser to post (Playwright, Selenium, extensions, desktop automation) breaks the terms of X (non-API automation can mean permanent suspension), LinkedIn (prohibited software and extensions), Instagram and Meta (automated access without permission) and YouTube (automated access outside the API). Some platforms tolerate a person using assistive tools in their own session, but scripts that post on a schedule are what their detection is built to find. When a platform has an API, use it; when it does not (or access is closed), post by hand or through a scheduler that has official access. If the person still chooses browser automation for their own account, say plainly which terms it breaks and what it risks, and do not add measures to disguise it.
