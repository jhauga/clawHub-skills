# TikTok

Verified: 2026-12-07. Check first: <https://developers.tiktok.com/doc/content-posting-api-get-started>, <https://developers.tiktok.com/doc/content-sharing-guidelines>, <https://support.tiktok.com/en/using-tiktok/creating-videos/ai-generated-content>.

## At a glance

| Item | Value |
| --- | --- |
| Caption | 4,000 characters in the app; 2,200 through the API |
| Video | 9:16 at 1080 x 1920; up to 10 minutes recorded in the app, up to 60 minutes uploaded (TikTok Studio on the web), at least 3 seconds |
| Photo posts | Up to 35 images in the app; through the API, JPEG or WebP, up to 1080p and 20 MB each |
| Hashtags | `#tag` in the caption; 3 to 5 specific ones |
| API | Content Posting API; posts stay private until your app passes TikTok's audit |
| AI label | Required for realistic AI-generated or heavily AI-edited content |

## Post types

Video, photo post (slideshow), Story (24 hours), LIVE, duet and stitch (responses built on another video), reposts, and series (paid collections).

## Captions, search and hashtags

TikTok is a search engine for many users. Put the searchable phrase in the caption's first line, say it in the first seconds, and show it as on-screen text; TikTok reads all three. Use a few specific hashtags (the topic, the niche) rather than `#fyp`-style tags, which describe nothing.

## Media

| Item | Value |
| --- | --- |
| Video | MP4 or MOV, H.264 or HEVC, AAC; 1080 x 1920; 30 fps (up to 60) |
| Safe zone | Keep text and faces out of roughly the top 150 px, the bottom 450 px and the right 150 px of a 1080 x 1920 frame (caption, buttons and audio label) |
| Cover | 9:16; the profile grid crops it, so center the title |
| API upload | Up to 4 GB per video through the API |

## What the feed rewards

The For You feed tests each video on a small audience and widens distribution by how that audience watches: completion and rewatches, shares, comments, follows from the video. Hooks in the first second, tight edits, native text and trending (licensed) audio matter. Original content beats reuploads; watermarks from other apps reduce reach.

## API

- **Products:** Content Posting API with two modes: **Direct Post** (scope `video.publish`) publishes to the creator's profile; **Upload** (scope `video.upload`) sends a draft to the creator's TikTok inbox to finish in the app. Login Kit gets the user token.
- **Audit:** until TikTok audits the app, every Direct Post lands as private (`SELF_ONLY`), only 5 users can post through the app in 24 hours, and their accounts must be private at the time; a public account gets `403 unaudited_client_can_only_post_to_private_accounts`. Posts made before the audit stay private.
- **Required posting screen:** the audit checks your app shows the creator's nickname and avatar, the privacy options from `creator_info`, interaction toggles (comments, duet, stitch), and the commercial content disclosure, and that the creator confirms before posting.
- **Flow:** `POST /v2/post/publish/creator_info/query/`, then `POST /v2/post/publish/video/init/` (by `FILE_UPLOAD` in chunks or `PULL_FROM_URL` from a verified domain), then poll `POST /v2/post/publish/status/fetch/`. Photos use `/v2/post/publish/content/init/`.
- **Limits:** about 15 posts per creator per day shared across all apps; 6 requests a minute per user token on init; access tokens last 24 hours (refresh tokens longer).
- TikTok lists no fee for these APIs.

## Scheduling

TikTok Studio on the web schedules videos ahead (the window has been 10 days; check). Scheduling tools with audited apps post publicly; your own unaudited app cannot.

## Rules that bite

- **AI content:** label realistic AI-generated or significantly AI-edited images, audio and video with TikTok's AI-generated setting. TikTok auto-labels content made with its AI effects or carrying C2PA Content Credentials, and an auto label cannot be removed. AI likenesses of private adults without permission, and of anyone under 18, are not allowed even when labeled.
- **Commercial content:** promote a brand, product or service only with the content disclosure setting on.
- **Business accounts** use the Commercial Music Library, not popular tracks.
- Spam and deceptive behavior (fake engagement, mass follows, repeated identical posts) leads to reduced reach and bans.
