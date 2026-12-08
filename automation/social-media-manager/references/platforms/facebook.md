# Facebook

Verified: 2026-12-07. Check first: <https://developers.facebook.com/documentation/video-api/guides/reels-publishing>, <https://developers.facebook.com/docs/pages-api/posts>, <https://www.facebook.com/business/help>.

## At a glance

| Item | Value |
| --- | --- |
| Post text | Up to 63,206 characters; about the first 3 lines show before "See more" |
| Video | Every video is published as a Reel (since mid-2025), with no length or format restriction for Reels |
| Reels via API | Pages only; 30 API-published Reels per Page per rolling 24 hours |
| Images | JPG or PNG; 1080 x 1350 (4:5) or 1080 x 1080 recommended |
| Link preview | From the page's Open Graph tags; `og:image` 1200 x 630 |
| API | Pages, not personal profiles |

## Post types

Text, photo or album, link (with preview card), Reel (all video), Story, Live, event, poll in groups, and Group posts.

## Text and hashtags

- Hashtags work but add little; 0 to 2.
- Write the point in the first line, ask a real question, and reply to comments: Facebook ranks by predicted meaningful interaction.

## Media

| Use | Size |
| --- | --- |
| Feed image | 1080 x 1350 (4:5) or 1080 x 1080 |
| Reel | 1080 x 1920 (9:16); 540 x 960 minimum; MP4 |
| Story | 1080 x 1920 |
| Cover photo (Page) | 1640 x 624 shown; keep text in the center |

## Links

Link posts work and show a card from Open Graph tags. Check the card in Meta's Sharing Debugger (<https://developers.facebook.com/tools/debug/>) and use "Scrape Again" after fixing tags; Facebook caches cards.

## What the feed rewards

Facebook mixes friends' posts with recommended content, especially Reels. Watch time and shares drive Reel distribution; comments and replies drive feed posts. Original content beats reposts of other people's material.

## API

- **Access:** a Meta app with Facebook Login; a Page access token from someone who can create content on the Page; permissions `pages_show_list`, `pages_read_engagement`, `pages_manage_posts`. App Review for other people's Pages.
- **Posts:** `POST /{page-id}/feed` with `message` and `link`; photos `POST /{page-id}/photos`.
- **Reels:** start an upload session (`POST /{page-id}/video_reels` with `upload_phase=start`), upload to `rupload.facebook.com`, then finish with `upload_phase=finish`, `video_state=PUBLISHED` and `description`. Video hosted on Meta's CDN is rejected, and so are files on hosts whose robots.txt blocks Meta.
- **Personal profiles** cannot be posted to through the API.

## Scheduling

Meta Business Suite schedules Facebook and Instagram posts, Reels and Stories. Through the API, a Page post can be scheduled with `published=false` and `scheduled_publish_time` (a Unix time; the Graph API has accepted 10 minutes to 30 days ahead, so check the Pages API reference). Reels: hold and publish at the time, or use the finish call's scheduling options if the reference lists them.

## Rules that bite

- Inauthentic behavior (fake accounts, coordinated networks, fake engagement) gets Pages and accounts removed.
- Meta's terms forbid automated account creation and automated data collection without permission.
- Branded content needs the paid-partnership tag through Meta's branded content tools.
