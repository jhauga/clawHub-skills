# Bluesky

Verified: 2026-12-07. Check first: <https://docs.bsky.app/docs/advanced-guides/rate-limits>, <https://docs.bsky.app/docs/advanced-guides/posts>, <https://docs.bsky.app/docs/advanced-guides/moderation>, <https://bsky.social/about/blog>.

## At a glance

| Item | Value |
| --- | --- |
| Text | 300 graphemes and 3,000 bytes per post (a grapheme is what a reader sees as one character) |
| Links | Count in full toward the 300; Bluesky does not shorten them. UTM-tagged links eat the post |
| Images | Up to 4 per post; JPEG, PNG, WebP; the post schema has capped each image blob at about 1 MB, which the app meets by resizing, so resize before an API upload (check `app.bsky.embed.images` for the current cap) |
| Video | 1 per post, up to 10 minutes and 300 MB (since August 2026); 25 videos or 10 GB per account per day |
| Alt text | Up to 2,000 characters |
| Hashtags | `#tag` in text; through the API they must be declared as facets |
| API | Open AT Protocol; no fee, no app review |

## Post types

Text post, images, video, link card (external embed), quote post, reply, thread (a chain of self-replies), starter packs (lists of accounts to follow), custom feeds, and lists.

## Text, mentions and hashtags

- `scripts/check_post.py --platform bluesky` counts graphemes.
- Mentions are `@handle.bsky.social` or a domain handle such as `@example.com`; the full handle counts toward the limit.
- Through the API, plain text is not enough: links, mentions and hashtags must be sent as **facets** with UTF-8 **byte** offsets (not character offsets), or they render as plain text.
- A domain handle (`@yourdomain.com`, set by a DNS TXT record or a `/.well-known/atproto-did` file) is the self-serve way to show the account belongs to the domain.

## Media

| Use | Size | Ratio |
| --- | --- | --- |
| Single image | 1080 to 2000 px on the long side, under 1 MB | any; 4:5 and 16:9 crop least |
| Link card thumbnail (from `og:image`, uploaded as a blob by the client) | 1200 x 630 | 1.91:1 |
| Video | 1080 x 1920 or 1920 x 1080 | MP4, H.264, AAC |

## What the feed rewards

Bluesky's default "Following" feed is chronological; discovery happens through custom feeds (topic feeds pick posts by keyword, hashtag or label), reposts and starter packs. So: the right keywords and one relevant hashtag get a post into topic feeds; replies and reposts carry it further. Link posts are normal and not penalized.

## API

- **Auth:** an app password (Settings, Privacy and security, App passwords) for a personal script or bot, or OAuth for an app other people sign into. Never use the account's main password.
- **Session:** `com.atproto.server.createSession` once, then reuse and refresh the token; logging in per post hits the session limit (30 per 5 minutes, 300 per day).
- **Posting:** `com.atproto.repo.createRecord` with collection `app.bsky.feed.post`, `text`, `createdAt`, `facets`, `langs`, and an `embed` (images, video, external link card, or record for a quote).
- **Media:** upload images with `com.atproto.repo.uploadBlob`; video goes through the video service, then into an `app.bsky.embed.video` embed.
- **Rate limits** (accounts hosted by Bluesky): record writes cost points (create 3, update 2, delete 1), capped at 5,000 points an hour and 35,000 a day. Self-hosted servers set their own.
- Keep the `uri` and `cid` returned for each post; replies and quotes need both.

## Scheduling

No built-in scheduler in the official app; use a scheduling tool with Bluesky support, or your own queue on the API.

## Rules that bite

- Bots should identify themselves: Bluesky added an automated-account label in 2026; set it on any automated account (check the current settings or docs for how), and say who runs it in the bio.
- Bluesky's moderation reduces the visibility of replies it classes as spammy or off-topic; unsolicited automated replies get accounts removed.
- Custom self-labels on posts (`porn`, `sexual`, `nudity`, `graphic-media`) exist for adult content; use them when they apply.
