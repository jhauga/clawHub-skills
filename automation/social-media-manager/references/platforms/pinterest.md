# Pinterest

Verified: 2026-12-07. Check first: <https://help.pinterest.com/en/article/review-pin-specs>, <https://developers.pinterest.com/docs/api/v5/>, <https://developers.pinterest.com/docs/content/update/>.

## At a glance

| Item | Value |
| --- | --- |
| Image Pin | 1000 x 1500 (2:3); BMP, JPEG, PNG, TIFF, WEBP; up to 20 MB on the web |
| Video Pin | 1080 x 1920 (9:16) or 1000 x 1500 (2:3); MP4, M4V or MOV; 4 seconds to 5 minutes for organic Pins (ads allow longer) |
| Title | 100 characters |
| Description | 500 characters |
| Alt text | 500 characters |
| Link | Every Pin can carry a destination URL |
| API | v5; Trial access works on your own account only |

## Post types

Image Pin, video Pin, and multi-image Pins (each image becoming its own Pin), saved to boards; boards and board sections organize them. Pinterest simplified organic formats to image and video Pins.

## Writing for it

Pinterest is a visual search engine, not a feed of friends. People search with intent ("python cheat sheet", "small kitchen ideas") and save for later.

- Title: the search phrase people type.
- Description: what the Pin offers, using the words people search, in plain sentences.
- Text on the image: a short, legible headline; it is read by people and by Pinterest.
- Board names are keyword phrases too.
- Hashtags add little; skip them or use one.
- Fresh Pins (new images) are favored over repinning the same image.

## What the feed rewards

Saves, outbound clicks and close-ups (taps to enlarge) on Pins that match a search. Pins keep getting found for months, unlike most social posts.

## API

- **Access:** create an app at developers.pinterest.com; new apps get **Trial** access, which can call the API but only on the account that created the app. **Standard** access needs a review with a demo of your app. Apps registered on or after September 14, 2026 may get `403 PINNER_DATA_ACCESS_DENIED` for some account data until approved.
- **Scopes:** `boards:read`, `pins:read`, `pins:write` (and `boards:write` to create boards).
- **Image Pin:** `POST https://api.pinterest.com/v5/pins` with `board_id`, `title`, `description`, `link`, `alt_text` and `media_source` (`image_url` or base64).
- **Video Pin:** register with `POST /v5/media` (`media_type: video`), upload the file to the returned URL, poll `GET /v5/media/{media_id}` until `succeeded`, then create the Pin with `media_source.source_type: video_id` and a cover image.

## Scheduling

Pinterest's own Pin builder can schedule Pins ahead (check how far). Scheduling tools use the API; the API itself publishes at once.

## Rules that bite

- Spam policy: no misleading links, no redirect chains, no mass-created Pins of the same image, no hidden affiliate links (disclose affiliate links).
- Deceptive or AI-generated content is labeled; Pinterest labels AI-modified images it detects.
