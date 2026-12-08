# Instagram

Verified: 2026-12-07. Check first: <https://developers.facebook.com/documentation/instagram-platform/content-publishing>, <https://developers.facebook.com/documentation/instagram-platform/changelog>, <https://help.instagram.com/>, and the @creators account for format news.

## At a glance

| Item | Value |
| --- | --- |
| Caption | 2,200 characters; about the first 125 show before "more" |
| Hashtags | 5 per post at most, counted across caption and comments (since December 2025) |
| Links | Not clickable in captions; use the bio link, a Story link sticker, or a DM |
| Feed images | 1080 x 1350 (4:5) or 1080 x 1440 (3:4); square 1080 x 1080 and landscape 1080 x 566 also work |
| Profile grid | Shows every post as a 3:4 crop, centered |
| Reels | 1080 x 1920 (9:16); up to 3 minutes in the app |
| Carousel | Up to 20 photos and videos in the app |
| Stories | 1080 x 1920 (9:16); 24 hours |
| API | Professional (business or creator) accounts only |

## Post types

Feed photo, carousel, Reel (all single feed videos are Reels), Trial Reel (shown first to non-followers), Story, Live, Broadcast channel, Notes, collab posts (two or more authors share one post), and comments.

## Captions and hashtags

- Write the first line as the hook and the search phrase; most people see only that line.
- Five hashtags at most: pick tags that describe the post for someone searching (topic, format, community), not generic reach tags. Instagram's own guidance is that a few relevant tags beat many generic ones.
- Keywords in the caption, on-screen text, spoken words and alt text feed Instagram search, and Google: public posts from professional accounts whose owners are 18 or older can appear in Google and Bing results (since July 10, 2025; the "search engine indexing" setting is on by default for those accounts).
- `scripts/check_post.py --platform instagram` checks length and the 5-tag cap.

## Media

| Use | Size | Notes |
| --- | --- | --- |
| Portrait post | 1080 x 1350 (4:5) | Safe default; design the center 3:4 for the grid crop |
| Tall post | 1080 x 1440 (3:4) | Matches the grid with no crop |
| Square | 1080 x 1080 | Loses height in the feed |
| Carousel | All slides one ratio | The first slide's ratio sets the rest |
| Reel | 1080 x 1920, MP4 H.264, AAC | Keep text out of the top 14% and bottom 35% for the UI; set a cover designed for the 3:4 grid |
| Story | 1080 x 1920 | Keep 250 px clear top and bottom |

Upload at 1080 px wide or more; Instagram recompresses everything.

## What the feed rewards

Instagram's head, Adam Mosseri, has named the three strongest signals: **watch time**, **sends per reach** (shares by DM) and **likes per reach**. Originality is rewarded: reposted content and videos with another app's watermark get less distribution. Trial Reels let you test a Reel on non-followers first, and can be scheduled.

- Make content people send to a friend: useful steps, a sharp tip, something specific.
- Hook in the first second; cut every pause.
- Carousels earn saves and time spent; the last slide can ask for a save or a share without begging for comments.

## API

- **Access:** the Instagram API with Instagram Login (no Facebook Page needed) or with Facebook Login (a linked Page); the account must be a professional account. The old Basic Display API is gone (December 2024).
- **Permissions:** `instagram_business_basic` and `instagram_business_content_publish` (Instagram Login), granted through App Review for other people's accounts.
- **Posting:** create a container (`POST /{ig-user-id}/media` with `image_url` or `video_url` and `media_type` of `REELS`, `STORIES` or `CAROUSEL`), poll its `status_code` until `FINISHED`, then `POST /{ig-user-id}/media_publish`. Carousels: one container per item, then a `CAROUSEL` container listing them. Media must be at a public URL, or uploaded through the resumable upload host for video.
- **AI label:** set `is_ai_generated=true` on the container to apply Meta's AI info label at publish (added September 2026).
- **Limits:** Meta's page states both 50 and 100 API-published posts per 24 hours in different sections; read `GET /{ig-user-id}/content_publishing_limit` for the account's real quota. Containers expire after 24 hours; 400 containers per account per 24 hours. A carousel counts as one post.
- Polls and comment prompts ("caption add-ons") can be published through the API since September 2026.

## Scheduling

Instagram's own composer and Meta Business Suite schedule posts, Reels and Stories; Trial Reels can be scheduled too. Scheduling tools use the Content Publishing API. The API has no scheduled-time field: hold the post and publish at the time.

## Rules that bite

- Terms: no creating accounts or collecting information in an automated way without Meta's permission; no buying or selling accounts or usernames. Meta has sued providers of automated likes and follows.
- Action blocks follow bursts of follows, likes, comments or DMs. Slow down; they lift on their own.
- Business accounts cannot use most popular music in Reels; use Meta's Sound Collection or original audio.
- Paid partnerships need the "Paid partnership" label.
