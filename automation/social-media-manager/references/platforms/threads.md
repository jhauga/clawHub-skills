# Threads

Verified: 2026-12-07. Check first: <https://developers.facebook.com/documentation/threads/posts>, <https://developers.facebook.com/documentation/threads/overview>, <https://developers.facebook.com/documentation/threads/changelog>.

## At a glance

| Item | Value |
| --- | --- |
| Text | 500 characters; the API counts emoji by their UTF-8 bytes, so treat the limit as 500 UTF-8 bytes to be safe with non-Latin text and emoji |
| Text attachment | One per text-only post, up to 10,000 characters, with basic styling |
| Links | Up to 5 per post; the first link in a text-only post becomes the preview |
| Topic tags | One per post, 1 to 50 characters, no periods or ampersands; `#1` (a hash before a number) is not a tag |
| Media | Image, video, or a carousel of images and videos; GIFs through GIPHY |
| API posting limit | 250 posts, 1,000 replies and 100 deletes per profile in a rolling 24 hours |

## Post types

Text post (with optional link preview or text attachment), image, video, carousel, poll, GIF (GIPHY), reply, quote, repost, and multi-post threads.

## Text and tags

- Threads shows one topic tag per post, clickable, filing the post under that topic. Pick the topic a newcomer would browse, not the brand name.
- Mentions use `@handle`; Instagram handles carry over.
- `scripts/check_post.py --platform threads` counts UTF-8 bytes and flags extra topic tags.

## Media

| Item | Value |
| --- | --- |
| Images | JPEG or PNG, up to 8 MB, 320 to 1440 px wide (scaled if outside), sRGB |
| Video | MOV or MP4 (H.264 or HEVC, AAC), up to 5 minutes and 1 GB; 9:16 recommended |
| Carousel | 2 to 20 items of images and videos (check the API reference for the current cap) |
| Alt text | Up to 1,000 characters per item |

The API takes no custom video thumbnail.

## What the feed rewards

Threads favors conversation: replies, and replies to replies, more than likes. Short, opinionated, question-led posts start more threads than announcements. Public posts are indexed by search engines, so a clear first line also works as search text.

## API

- **Access:** a Meta developer app with the Threads use case; `threads_basic` and `threads_content_publish` (plus others such as `threads_manage_replies`) granted through App Review. Meta lists no fee.
- **Posting:** two calls. Create a container (`POST /{threads-user-id}/threads` with `media_type`, `text`, `image_url` or `video_url`, `topic_tag`, `link_attachment`, `text_attachment`, `gif_attachment`), wait about 30 seconds for media to process (poll the container's `status`), then `POST /{threads-user-id}/threads_publish`. Text-only posts can set `auto_publish_text=true` to skip the second call.
- **Quota:** `GET /{threads-user-id}/threads_publishing_limit`.
- **Containers** expire after 24 hours unpublished.
- **GIFs:** GIPHY only; Tenor support ended March 31, 2026.

## Scheduling

The Threads composer can schedule posts (check your app version); scheduling tools with Threads API access (Buffer, Hootsuite, Later, Sprout and others) also schedule. Through the API, hold the post in your own queue and publish at the time.

## Rules that bite

- Meta's terms: no accounts created or content collected "in an automated way" without permission; spam and inauthentic behavior rules apply as on Instagram.
- Realistic AI-generated media gets Meta's "AI info" label; disclose it.
