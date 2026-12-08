# Other Platforms and Syndication

Verified: 2026-12-07. Lighter coverage: check each platform's help pages before relying on a number.

## Snapchat

- **Formats:** Stories, Spotlight (public short video, its TikTok-style feed), Public Profiles for creators and businesses, Saved Stories.
- **Media:** 1080 x 1920 (9:16) video; Spotlight videos up to 60 seconds have been the norm, with longer uploads rolling out (check).
- **Writing:** a few words of on-screen text; topics (`#topic`) on Spotlight help discovery.
- **API:** the Public Profile API and Creative Kit are partner-gated; most posting is by hand or through Snapchat's own tools.

## Tumblr

- **Formats:** text, photo, quote, link, chat, audio and video posts (the Neue Post Format, NPF, builds them from blocks), reblogs with commentary.
- **Tags:** up to 30 per post; tags can contain spaces; the first few drive search.
- **API:** Tumblr API v2 with OAuth 2; NPF for creating posts; a queue and scheduling built into the dashboard and the API (`state: queue` or `schedule` with `publish_on`).

## Telegram (channels)

- **Formats:** channel posts (text up to 4,096 characters, media captions up to 1,024, longer with Telegram Premium), polls, albums.
- **API:** the Bot API posts to channels where the bot is an admin: `sendMessage`, `sendPhoto`, `sendVideo`, `sendMediaGroup`. Free, token from @BotFather. Native scheduling in the apps.

## Discord

- **Formats:** announcement channels (followers in other servers get the post), forum channels, threads, events.
- **Automation:** webhooks post to a channel with no bot account (keep the webhook URL secret: anyone with it can post); bots through the Discord API for more.

## WhatsApp Channels

One-way broadcasts (text, images, video, polls) to followers. No public posting API for most channels; post from the app.

## Google Business Profile

- **Posts:** updates, offers, events, up to 1,500 characters, one image or video; they appear in Google Search and Maps for the business.
- **API:** the Business Profile APIs (local posts) need approved access.

## DEV, Hashnode and Medium (syndicating a blog post)

Republishing a blog post on these sites reaches their readers; the canonical URL keeps search engines crediting the original.

| Site | Canonical setting | Notes |
| --- | --- | --- |
| DEV (dev.to) | `canonical_url` in the post's front matter, or the "Canonical URL" field | Up to 4 tags; Forem API (`POST /api/articles`, API key) |
| Hashnode | "Originally published at" (`originalArticleURL` in the GraphQL API) | Can mirror a GitHub repository of Markdown posts |
| Medium | The "Import a story" tool sets the canonical link automatically | Medium's publishing API is closed to new integrations; import or paste by hand |

Syndicate after the original is indexed (a few days), link back to the original in the first or last line, and keep code blocks and images identical.

## Hacker News and Lobsters

Not social networks in the usual sense, but announcement channels for software. Submit the original URL with its real title, no editorializing; "Show HN:" is for things people can try. Never ask for upvotes; both sites detect and penalize voting rings. Be there to answer comments.
