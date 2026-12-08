# Scheduling and Automating Posts

Verified: 2026-12-07. Each platform file says what its own scheduler and API support.

## Choose the lightest option that works

1. **The platform's own scheduler.** Free, never against the rules, and posts look native. Meta Business Suite (Facebook and Instagram), the Instagram and Threads composers, YouTube Studio, TikTok Studio on the web, LinkedIn's composer, Pinterest's Pin builder, the x.com composer and X Pro, Tumblr's queue, Telegram's scheduled messages.
2. **A scheduling tool with official API access.** One calendar for many platforms, approvals, analytics. Hosted: Buffer, Hootsuite, Later, Sprout Social, Metricool, Publer, Agorapulse, Typefully (X, Threads, Bluesky, LinkedIn, Mastodon). Self-hosted, open source: Postiz, Mixpost. Unified posting APIs for your own code: Ayrshare, Late, bundle.social and others ([apis.md](apis.md)).
3. **Your own script on the official APIs**, run by cron, Windows Task Scheduler, GitHub Actions or a small server. Worth it when posts come from a pipeline (a release, a changelog, a build) or a platform the tools do not cover.

## Which APIs schedule for you

| Platform | API scheduling |
| --- | --- |
| Mastodon | `scheduled_at` on `POST /api/v1/statuses` (5 minutes ahead at least; 300 queued and 25 a day per account) |
| Facebook Pages | `published=false` with `scheduled_publish_time` on Page posts |
| YouTube | Upload private with `status.publishAt` |
| Tumblr | NPF `state` of `queue` or a scheduled `publish_on` |
| X, Threads, Instagram, TikTok, LinkedIn, Pinterest, Bluesky, Reddit | None: hold the post in your own queue and publish at the time |

## A posting queue your scripts can share

Keep each scheduled post as a file (YAML or JSON) in a folder the script reads; it makes the queue reviewable and diffable:

```yaml
id: 2026-12-10-release-1-4
publish_at: 2026-12-10T15:30:00-05:00
status: approved            # draft | approved | posted | failed
approved_by: Jane Doe
link: https://example.com/releases/1.4
utm: utm_source={platform}&utm_medium=social&utm_campaign=release-1-4
variants:
  bluesky:
    text: "Version 1.4 is out: ..."
    media: [media/release-1-4-1080x1350.png]
    alt: ["The new export dialog with three format options"]
  mastodon:
    text: "..."
    tags: [OpenSource, WebDev]
results: {}                 # the script writes post IDs and URLs here
```

The script:

1. Picks posts with `status: approved` and `publish_at` in the past.
2. Checks every variant with `scripts/check_post.py` and the link with an HTTP request (200, and the `og:image` present), and stops that post on any failure.
3. Publishes one platform at a time, writing each returned post ID into `results` immediately, so a crash or retry never double-posts.
4. Sets `status: posted` (or `failed`, with the error) and logs status codes, never tokens.
5. Has a `--dry-run` that does everything except the publish calls.

## Approvals

A post that someone has not approved never goes out. In a shared workflow, approval is a field set by a person (or a merged pull request that changes `status` to `approved`), not something the script decides. An AI agent preparing posts sets `draft` only.

## Timing

- Store times with a time zone (ISO 8601 with offset); convert at publish time.
- Stagger platforms by minutes to hours; identical posts at the same second on every network look automated and tire people who follow you in several places.
- Avoid round-number times (:00, :30) when many tools post then; it matters little for reach, but staggering is free.
- Re-check scheduled posts when news breaks; pause the queue for events where a cheerful scheduled post would land badly.

## Automated accounts (bots)

When an account posts without a person writing each post (release feeds, status bots, daily facts):

- Give it its own account, labeled where the platform has a label: X "Automated" label, Mastodon bot flag, Bluesky's automated label, Reddit "[App]" through the Developer Platform.
- Say in the bio what it posts and who runs it, with a link to the human or organization account.
- Post only from the official API, at a steady, modest rate, with no unsolicited replies, mentions, follows or DMs.
- Respond to people: a bot that cannot answer should say where to reach a human.

## Mixed setups

Owners of their own content sometimes drive their own signed-in browser to post where an API is closed or audit-gated. Know the trade before choosing it: it breaks the terms of X, LinkedIn, Instagram and YouTube ([apis.md](apis.md)), and an account restriction can take the brand's history with it. Prefer, in order: the platform's own scheduler, a tool with an audited app, then the API with the private-until-audit limitation accepted (for example, upload private on YouTube or TikTok and make public by hand).
