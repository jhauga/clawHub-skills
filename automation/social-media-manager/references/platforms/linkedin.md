# LinkedIn

Verified: 2026-12-07. Check first: <https://learn.microsoft.com/en-us/linkedin/marketing/community-management/shares/posts-api>, <https://learn.microsoft.com/en-us/linkedin/marketing/increasing-access>, <https://www.linkedin.com/help/linkedin/answer/a1341387>.

## At a glance

| Item | Value |
| --- | --- |
| Post text | 3,000 characters; about 210 show before "...see more" on desktop, fewer on mobile |
| Comment | 1,250 characters |
| Document post | PDF, PPT or PPTX, DOC or DOCX; up to 100 MB and 300 pages |
| Images | Up to 20 per post through the API; JPG, PNG, GIF |
| Video | MP4; 3 seconds to 10 minutes is the safe range (desktop uploads have allowed up to 15); up to 5 GB |
| Link preview | From Open Graph tags; 1200 x 627 |
| Hashtags | 0 to 3; they matter little now |
| API | Self-serve for posting as yourself; vetted for company Pages |

## Post types

Text, image or multi-image, video, document (the PDF "carousel"), poll, link, article and newsletter (long-form), event, reshare with commentary, and Company Page posts.

## Writing for it

- The first two lines decide whether anyone clicks "see more": a specific claim, a number, or a problem the reader has.
- Short paragraphs and white space; one idea per post.
- Teach something from your own experience. Generic advice that anyone could write ranks poorly.
- Comments are the reach engine: reply to each comment with substance, in the first hour especially.

## Media

| Use | Size |
| --- | --- |
| Single image | 1200 x 627 (1.91:1), 1080 x 1080, or 1080 x 1350 (4:5) |
| Document pages | 1080 x 1350 (4:5) or 1080 x 1080; one size for every page; big type, one point per page |
| Video | 1080 x 1920, 1080 x 1350 or 1080 x 1080 for mobile; 1920 x 1080 for desktop audiences; add captions (SRT) |
| Company Page cover | 1128 x 191 |

## Links

LinkedIn tends to show posts with external links to fewer people, and posts that keep readers on LinkedIn (documents, native video, long text) earn more dwell time. When clicks matter, put the link near the end of the post or in the first comment, and test both for your audience. Refresh a stale preview with the Post Inspector (<https://www.linkedin.com/post-inspector/>).

## What the feed rewards

LinkedIn ranks by predicted value to each reader: dwell time (how long people stay on a post), substantive comments, saves and shares with commentary. Its feed moved to a single large ranking model ("360Brew") in March 2026, which matches posts to readers by topic and expertise. Engagement pods and bait ("comment YES") are detected and demoted.

## API

- **As yourself:** the "Share on LinkedIn" product (self-serve) grants `w_member_social`; post with `POST https://api.linkedin.com/rest/posts` and the `LinkedIn-Version` (YYYYMM) and `X-Restli-Protocol-Version: 2.0.0` headers.
- **As a Company Page:** the Community Management API (`w_organization_social`, `r_organization_social`), which LinkedIn vets. It starts at a Development tier (500 calls per app and 100 per member per 24 hours) and needs a separate application for Standard. It must be the only product on its developer app.
- **Media:** register uploads with the Images, Videos or Documents APIs, upload the bytes, then reference the returned URN in the post.
- Tokens: 3-legged OAuth; member tokens last about 60 days.

## Scheduling

LinkedIn's own composer schedules posts for profiles and Pages. Scheduling tools use the APIs above. The Posts API has no scheduled-time field.

## Rules that bite

- **No browser automation.** LinkedIn's User Agreement and its "Prohibited software and extensions" page forbid third-party software, bots, browser plug-ins and extensions that scrape, change the look of, or automate activity on LinkedIn. Automated connection requests and messages are the most common cause of restrictions, and reinstatement often asks for an ID.
- No fake profiles or Pages, and no buying engagement.
