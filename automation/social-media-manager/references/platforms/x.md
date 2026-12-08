# X (Twitter)

Verified: 2026-12-07. Check first: <https://help.x.com/en/using-x/x-videos>, <https://help.x.com/en/rules-and-policies/x-automation>, <https://docs.x.com/x-api/getting-started/pricing>, <https://docs.x.com/developer-guidelines>.

## At a glance

| Item | Value |
| --- | --- |
| Text | 280 weighted characters on free accounts; up to 25,000 with Premium |
| Counting | Most Latin text counts 1; CJK and many other scripts count 2; each emoji counts 2; every URL counts 23 no matter its length |
| Media per post | Up to 4 photos, or 1 GIF, or 1 video. X began showing posts with up to 20 photos and videos in November 2026; check whether your account and tool can use it |
| Images | JPG, PNG, WEBP; 5 MB (GIF up to 15 MB on the web) |
| Video, free | Up to 140 seconds, 512 MB |
| Video, Premium | Up to 4 hours at 1080p (16 GB) on the web and iOS; shorter on Android |
| Hashtags | `#` plus letters, digits and underscores; 1 or 2 at most |
| API | Pay per use with credits; no free tier for new developers |

## Post types

- **Post:** text with up to the media limit, a poll, or a link card.
- **Thread:** replies to your own post. The first post carries the reach; each later post must stand on its own.
- **Quote post** and **repost.**
- **Long post** (Premium): up to 25,000 characters, shown truncated with "Show more".
- **Article** (Premium tiers): long-form with headings and images.
- **Community post**, **Space** (live audio), **Broadcast** (live video).

## Text, mentions and hashtags

- The weighted count is the twitter-text rule; `scripts/check_post.py --platform x` applies it.
- `@handle` mentions notify; a post that starts with `@handle` reads as a reply to many readers, so start with a word.
- Hashtags: no spaces or punctuation; `#OpenSource`, not `#open source`. Cashtags (`$TICKER`) exist for symbols.
- More than two hashtags reads as spam to people and adds little reach.

## Media

| Use | Size | Ratio |
| --- | --- | --- |
| Single landscape image | 1600 x 900 or 1200 x 675 | 16:9 |
| Single portrait image | 1080 x 1350 | 4:5 (may be cropped in the timeline) |
| Link card image (from `og:image`) | 1200 x 630 | 1.91:1 |
| Video | 1920 x 1080 or 1080 x 1920 or 1080 x 1350 | 16:9, 9:16, 4:5; MP4 H.264, AAC |

Videos of 60 seconds or less loop. Add alt text to every image (up to 1,000 characters). Burn in captions or upload an SRT: most people watch muted.

## Links

Posts with external links are widely observed to reach fewer people, and X's published ranking code favors keeping people on X. When reach matters most, put the value in the post and the link in the first reply. When clicks matter most, keep the link in the post with a large `og:image` card.

## What the feed rewards

X's "For You" feed is ranked by a Grok-based transformer that predicts actions (reply, repost, like, dwell, video watch). X published it on GitHub in January 2026 and said it would update it every four weeks; read the current repository before claiming a specific weight.

- Conversation: replies, and your replies to them, count for more than likes.
- Native media, especially video under 2:20, outperforms links.
- A consistent topic helps the system learn who your posts are for.
- Premium accounts get ranking preference in replies and recommendations.
- The first hour matters: post when your audience is awake, then reply to early replies.

## API

- **Access:** pay per use. Buy credits in the Developer Console; each endpoint has its own price; set a spending limit. Free scaled access remains only for approved public-utility apps. Enterprise is for heavy reading.
- **Auth:** OAuth 2.0 with PKCE (user context) or OAuth 1.0a user context for posting; app-only bearer tokens cannot post.
- **Posting:** `POST /2/tweets`; upload media first through the v2 media upload endpoints (chunked for video), then pass the media IDs.
- **Limits:** rate limits are separate from billing; read the `x-rate-limit-*` headers. Media length limits follow the posting account's Premium status, not your API plan.

## Scheduling

- The x.com composer schedules posts; X Pro (the former TweetDeck, a Premium feature) schedules and manages several columns.
- The API has no scheduled-post field: hold the post in your own queue and publish it at the time.

## Rules that bite

- **Automation rules:** automated accounts must turn on the "Automated" label (it links to the human account that runs them) and say in the bio what they are and who runs them.
- **No non-API automation.** X's automation rules name scripting the X website as a reason for permanent suspension. Driving a browser to post is that.
- No auto-replies to keyword mentions, no auto-DMs to new followers, no bulk DMs, no posting the same content from several accounts, no trend or hashtag stuffing.
- Duplicate posts (the same text again) are rejected or limited.
