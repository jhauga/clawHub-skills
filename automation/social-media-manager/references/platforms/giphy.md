# GIPHY

Verified: 2026-12-07. Check first: <https://developers.giphy.com/docs/api/endpoint/upload/>, <https://developers.giphy.com/docs/api>, <https://support.giphy.com/>.

GIPHY is where GIFs and stickers used inside other apps come from: Threads (GIPHY is its only GIF provider since Tenor support ended in March 2026), Instagram Stories and DMs, X, Slack, iMessage and others. A brand channel there puts its GIFs into those pickers.

## At a glance

| Item | Value |
| --- | --- |
| Upload | Animated GIF or video file up to 100 MB |
| Channel | A GIPHY account; brands and artists can apply for a verified brand or artist channel |
| Tags | Comma-separated per upload; they are the search terms |
| Stickers | Transparent-background GIFs, uploaded as stickers |
| API keys | Every key starts as a rate-limited beta key; production keys need approval |

## Making GIFs that get used

- Loop cleanly: last frame flows into the first.
- 2 to 6 seconds; one reaction, one action, one idea.
- Readable at small sizes; captions in large type.
- Tag with the words people type when they reach for a reaction ("thank you", "mind blown", "it works").
- Keep the source as video (MP4) and let GIPHY make the GIF; it serves MP4 and WebP to most apps anyway.

## API

- **Upload:** `POST https://upload.giphy.com/v1/gifs` with `api_key`, and either `file` (multipart) or `source_image_url`, plus `tags` (comma-separated) and `source_post_url`.
- **Beta keys:** rate-limited (100 calls an hour), 10 uploads a day, and cannot set `username`, so uploads do not land in your channel. A production key (after approval) can upload to a channel by `username`.
- **Search and trending** endpoints (`/v1/gifs/search`, `/v1/stickers/search`) are for apps that show GIFs, and require GIPHY attribution.

## Rules that bite

- Upload only what you own or have rights to; no copyrighted film or TV clips on a brand channel.
- GIPHY moderates uploads and gives each a rating (G, PG, PG-13, R); apps often show only G or PG, so brand content should aim for those.
