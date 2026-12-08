# YouTube (long-form and Shorts)

Verified: 2026-12-07. Check first: <https://support.google.com/youtube/answer/15424877>, <https://developers.google.com/youtube/v3/docs/videos/insert>, <https://developers.google.com/youtube/v3/determine_quota_cost>, <https://support.google.com/youtube/answer/14328491>.

## At a glance

| Item | Value |
| --- | --- |
| Short | Square or vertical video up to 3 minutes (uploads since October 15, 2024); YouTube classifies it automatically |
| Long-form | Anything longer than 3 minutes, or landscape (16:9) of any length |
| Title | 100 characters; about 60 to 70 show in search |
| Description | 5,000 characters; the first 2 lines show before "more" |
| Tags | 500 characters total; minor signal |
| Hashtags | In the title or description; the first 3 from the description show above the title; more than 60 and YouTube ignores all of them |
| Thumbnail | 1280 x 720 (16:9), JPG, PNG or GIF, up to 2 MB (custom thumbnails need a verified channel) |
| API | Free; quota-based; uploads from unverified API projects are private |

## Post types

Long-form video, Short, Live, Premiere, community posts (text, image, poll, quiz) for eligible channels, playlists, podcasts (playlists marked as podcasts), and Collabs.

## Writing titles and descriptions

- Title: the searched phrase first, then the promise. Specific beats clever.
- Description: two lines that sum up the video with the keyword, then links, then chapters.
- Chapters: timestamps starting at `0:00`, at least three, each 10 seconds or longer; they show in search and help viewers skip to what they need.
- Captions: upload or correct auto-captions; they are read for search and accessibility.
- `scripts/check_post.py --platform youtube-title` and `--platform youtube-description` check lengths and the hashtag count.

## Media

| Use | Size |
| --- | --- |
| Long-form | 1920 x 1080 or 3840 x 2160, 16:9; MP4 H.264 or HEVC, AAC; up to 256 GB or 12 hours |
| Short | 1080 x 1920 (9:16) or 1080 x 1080; up to 3 minutes; keep text out of the bottom 20% and the right edge |
| Thumbnail | 1280 x 720; readable at phone size; faces and 3 to 5 words at most |
| Channel banner | 2560 x 1440; safe area 1546 x 423 in the center |

## What the feed rewards

YouTube says it recommends what viewers watch and are satisfied with: click-through on the thumbnail and title, watch time and retention, likes and surveys, and return visits. For Shorts, the main signal is whether a viewer watches or swipes away, so the first second decides it. A Short can lead viewers to a long video with a related-video link.

## API

- **Access:** a Google Cloud project with the YouTube Data API v3 enabled, and OAuth for the channel's account (scope `youtube.upload`, or `youtube` for more).
- **Unverified projects:** every video uploaded through `videos.insert` from an API project created after July 28, 2020 that has not passed YouTube's compliance audit is locked private. The audit (the "API Services - Audit and Quota Extension Form") checks your use against YouTube's API policies.
- **Quota:** Google's current calculator gives a default of 100 `videos.insert` calls and 100 `search.list` calls a day in their own buckets, plus 10,000 units a day for everything else (`videos.update` 50, `thumbnails.set` 50, `captions.insert` 400, `list` calls 1). Older guides that say an upload costs 1,600 units are out of date. Every request, even an invalid one, costs at least 1.
- **Upload:** resumable upload to `https://www.googleapis.com/upload/youtube/v3/videos` with `snippet` (title, description, tags, categoryId) and `status` (`privacyStatus`, `publishAt`, `selfDeclaredMadeForKids`, `containsSyntheticMedia`).

## Scheduling

YouTube Studio schedules uploads and Premieres. Through the API, upload with `privacyStatus` `private` and `publishAt` set to an ISO 8601 time; YouTube makes it public then.

## Rules that bite

- **Altered or synthetic content:** realistic content that is AI-generated or meaningfully altered must be disclosed at upload (Studio's "Altered content" setting, or `status.containsSyntheticMedia` in the API). Since May 2026 YouTube also detects and labels it automatically, and the label is permanent for content made with YouTube's own AI tools or carrying C2PA metadata showing it was fully generated. Disclosure does not reduce reach or monetization.
- **Made for kids** must be set on every upload.
- **Copyright:** Content ID claims can block a Short or mute or monetize a video for the rights holder; use the YouTube Audio Library or licensed music.
- **Automation:** the Terms of Service forbid accessing the service by automated means (robots, scrapers) except through the API or with permission. Upload through the API, not by driving a browser.
- Spam policies cover misleading metadata, repetitive uploads and incentive-for-engagement schemes.
