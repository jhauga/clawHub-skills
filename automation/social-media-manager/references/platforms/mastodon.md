# Mastodon (and the fediverse)

Verified: 2026-12-07. Check first: <https://docs.joinmastodon.org/user/posting/>, <https://docs.joinmastodon.org/methods/statuses/>, <https://docs.joinmastodon.org/api/rate-limits/>, and the server's own `/api/v2/instance`.

## At a glance

| Item | Value |
| --- | --- |
| Text | 500 characters by default; each server sets its own limit |
| Links | Count as 23 characters whatever their length |
| Media | Up to 4 attachments by default; image and video size caps are set per server |
| Hashtags | Letters, digits and underscores, not digits only; write multi-word tags in CamelCase |
| Content warning | Optional `spoiler_text`, widely used by convention for sensitive or long topics |
| Scheduling | Built into the API: `scheduled_at` |

## Read the server's real limits

Every server publishes its configuration: `GET https://<server>/api/v2/instance` returns `configuration.statuses.max_characters`, `max_media_attachments`, `characters_reserved_per_url`, and `configuration.media_attachments` with image and video size limits and supported MIME types. Use those numbers, not the defaults, before posting through the API.

## Post types

Post (called a status or toot), with images, video, audio or a poll; reply; boost (repost); quote posts (newer servers, with quote controls); content warnings; visibility of public, unlisted, followers-only or direct.

## Text and hashtags

- `scripts/check_post.py --platform mastodon` counts with links weighted at 23; pass `--limit` when the server allows more than 500.
- CamelCase multi-word tags (`#OpenSource`, `#WebDev`) let screen readers read them as words; many people expect it.
- Hashtags are the main discovery route (there is no ranked home feed), so 2 to 4 accurate tags help; a wall of tags reads as spam.
- Mentions of people on other servers use the full address: `@name@server.example`.

## What the feed rewards

There is no ranking algorithm: home timelines are chronological. Reach comes from boosts, hashtag follows, server trends and search. Conversation, image descriptions and content warnings are cultural expectations; accounts that only broadcast links get muted.

## API

- **Auth:** register an app on the server (`POST /api/v1/apps`), then OAuth for a user token with `write:statuses` and `write:media`. For a personal bot, a token from the account's Development settings works.
- **Posting:** upload media with `POST /api/v2/media` (asynchronous for video: poll until processed), then `POST /api/v1/statuses` with `status`, `media_ids[]`, `spoiler_text`, `visibility`, `language`.
- **Idempotency:** send an `Idempotency-Key` header so a retried request does not double-post.
- **Rate limits** (defaults): 300 requests per 5 minutes per account; media uploads 30 per 30 minutes.

## Scheduling

`POST /api/v1/statuses` with `scheduled_at` (ISO 8601) at least 5 minutes ahead returns a ScheduledStatus. Manage them with `/api/v1/scheduled_statuses` (list, reschedule, cancel). Mastodon's source caps an account at 300 scheduled posts in total and 25 for any one day. A time in the past publishes at once.

## Rules that bite

- Mark automated accounts as bots (profile setting; the account's `bot` flag is `true`). Many servers require it, and some forbid bots entirely; read the server's rules before creating one.
- Each server has its own rules, and server admins can limit or block accounts and whole servers.
- Unsolicited mentions and replies from bots are the fastest way to be reported.
