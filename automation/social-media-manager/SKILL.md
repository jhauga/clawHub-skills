---
name: social-media-manager
description: 'Expert social media manager for X (Twitter), Threads, Bluesky, Mastodon, Facebook, Instagram, TikTok, YouTube and Shorts, LinkedIn, Pinterest, Reddit and GIPHY: platform-native posts and captions, character and hashtag rules, accepted file types and image, video and GIF sizes, post types, writing and making content for each feed, social SEO plus GEO and AEO (AI answer visibility), link previews, posting APIs and how to get access, making accounts, scheduling and automating posts, and staying clear of spam rules and bot detection. Use whenever someone wants to post, announce, promote or schedule anything on social media, asks what size or format a platform wants, asks about hashtags, reach, the algorithm, a platform API, a scheduler, a bot account or an account restriction, even if they never say "social media". Reads a workspace social-brand skill for brand voice and assets when one exists, and works with make-blog-post when a blog post is being promoted.'
---

# Social Media Manager

Plan, write, size, schedule and automate social media posts the way each platform expects, in the brand's voice, without tripping spam or automation rules.

Platforms change their limits, APIs and ranking every few months. Every reference file opens with the date its facts were last verified and the official pages to check. Before you state a number that decides whether a post fails (a size cap, a character limit, an API quota), check it against the platform's current page when you can, and say when you could not.

## When to Use This Skill

- Writing posts, threads, captions, titles, descriptions or alt text for one or more platforms.
- Announcing or promoting something: a release, a repository, a blog post, a product, an event.
- Choosing post types, image, video and GIF sizes, file formats, or cover images.
- Hashtags, keywords, link previews, social SEO, GEO and AEO.
- A content plan, calendar, cadence or repurposing plan.
- Making or setting up accounts, getting API access, building a posting script or bot.
- Scheduling and automating posts, with or without a third-party tool.
- Lost reach, an action block, a restricted or suspended account, a spam flag.

## Start Every Task Here

1. **Find the brand.** Look for a workspace `social-brand` skill: `.claude/skills/social-brand/SKILL.md` or `.github/skills/social-brand/SKILL.md` in the current repository or workspace, or `social-brand` in the available skills list. Read it fully. It decides voice, handles, hashtags, visuals, platforms and cadence. See [references/social-brand.md](references/social-brand.md) for what it holds and how its rules rank against this skill's.
   - None found: work from the request, ask at most three questions that change the output (platforms, audience, the link to promote), and offer to create one with [assets/social-brand-template.md](assets/social-brand-template.md).
2. **Find the content.** What is being posted, and its canonical link. When it is a blog post, or the request asks for one, follow [references/make-blog-post.md](references/make-blog-post.md): `make-blog-post` writes the post, this skill promotes it.
3. **Pick the platforms and the goal** (reach, clicks, sign-ups, community, search visibility). The goal decides the format and where the link goes.
4. **Open only the platform files you need** from the table below, plus any topic file the task touches.

## Platforms

| Platform | File | The facts that break posts most often |
| --- | --- | --- |
| X (Twitter) | [platforms/x.md](references/platforms/x.md) | 280 weighted characters free (URLs count 23, emoji 2), 25,000 with Premium; non-API automation can suspend the account |
| Threads | [platforms/threads.md](references/platforms/threads.md) | 500 characters with emoji counted as UTF-8 bytes; one topic tag per post; up to 5 links |
| Bluesky | [platforms/bluesky.md](references/platforms/bluesky.md) | 300 graphemes; links, mentions and tags need facets through the API |
| Mastodon | [platforms/mastodon.md](references/platforms/mastodon.md) | 500 characters by default, set per server; links count 23; CamelCase hashtags |
| Facebook | [platforms/facebook.md](references/platforms/facebook.md) | Every video is a Reel; the API posts to Pages, never to personal profiles |
| Instagram | [platforms/instagram.md](references/platforms/instagram.md) | 5 hashtags per post at most; 3:4 profile grid crop; API needs a professional account |
| TikTok | [platforms/tiktok.md](references/platforms/tiktok.md) | API posts stay private until the app passes TikTok's audit; realistic AI content must be labeled |
| YouTube | [platforms/youtube.md](references/platforms/youtube.md) | Square or vertical up to 3 minutes is a Short; uploads from unverified API projects stay private |
| LinkedIn | [platforms/linkedin.md](references/platforms/linkedin.md) | 3,000 characters; PDF document posts; browser automation is against the User Agreement |
| Pinterest | [platforms/pinterest.md](references/platforms/pinterest.md) | 2:3 at 1000 x 1500; a visual search engine, so keywords beat hashtags |
| Reddit | [platforms/reddit.md](references/platforms/reddit.md) | No hashtags; each subreddit's rules govern self-promotion; API access needs approval |
| GIPHY | [platforms/giphy.md](references/platforms/giphy.md) | GIF or video up to 100 MB; beta keys allow 10 uploads a day |
| Others | [platforms/others.md](references/platforms/others.md) | Snapchat, Tumblr, Telegram, Discord, WhatsApp Channels, Google Business Profile, DEV, Hashnode, Medium |

## Topic Files

| Topic | File |
| --- | --- |
| Sizes, file types and safe zones across platforms, export commands | [media-specs.md](references/media-specs.md) |
| Writing and making content for each feed, hooks, repurposing, calendars | [content-playbook.md](references/content-playbook.md) |
| Social SEO, link previews, GEO and AEO | [seo-geo-aeo.md](references/seo-geo-aeo.md) |
| APIs: who has one, access, auth, limits, posting flow | [apis.md](references/apis.md) |
| Making and securing accounts | [accounts.md](references/accounts.md) |
| Scheduling and automation, posting queues, scripts | [automation-and-scheduling.md](references/automation-and-scheduling.md) |
| Spam rules, bot detection, disclosure, AI labels, copyright | [compliance.md](references/compliance.md) |

## Workflows

### Write posts for one or more platforms

1. Read the brand and the content (Start Every Task Here).
2. Write each platform's version from scratch, not by trimming one master post: each feed rewards a different shape ([content-playbook.md](references/content-playbook.md)).
3. Decide where the link goes per platform. X and LinkedIn tend to show posts with external links to fewer people, Instagram captions have no clickable links, and Pinterest and Reddit link posts are normal. The platform files say which.
4. Check every text with the checker (its path is relative to this skill's folder), and fix anything over a limit:

   ```bash
   python scripts/check_post.py --platform x --file post-x.txt
   python scripts/check_post.py --platform bluesky "Text to check"
   python scripts/check_post.py --list
   ```

5. Deliver a post package (format below), and stop. Publishing, scheduling, or calling an API is a separate step that needs the person's explicit yes.

### Prepare media

Read [media-specs.md](references/media-specs.md) and the platform files. Export to the platform's recommended size, keep text inside the safe zone, write alt text, and check each file:

```bash
python scripts/check_post.py --media clip.mp4 --placement tiktok-video
python scripts/check_post.py --media card.png --placement instagram-feed
```

`--media` reads sizes with `ffprobe` (video) or Pillow or ImageMagick (images) when they are installed, and says so when they are not.

### Plan content or a calendar

Use [content-playbook.md](references/content-playbook.md): pillars from the brand, a cadence each platform can sustain, a repurposing chain from one source into several native posts, and the metrics that matter on each platform.

### Set up accounts, API access, scheduling or a bot

Read [accounts.md](references/accounts.md), [apis.md](references/apis.md), [automation-and-scheduling.md](references/automation-and-scheduling.md) and [compliance.md](references/compliance.md) before writing code. Prefer, in order: the platform's own scheduler, a scheduling tool with official API access, then your own script on the official API. Label automated accounts where the platform has a label. Keep tokens in environment variables or the operating system's credential store, never in a tracked file, a prompt or a log.

### Diagnose lost reach or a restricted account

Read [compliance.md](references/compliance.md) and the platform file. Check, in this order: a policy notice or strike in the account, a change in what was posted (links, reposted content, other apps' watermarks, hashtag counts), automation or third-party apps connected to the account, posting rate, then the content itself. Do not suggest ways to hide automation from a platform; suggest moving it to the official API or a compliant tool.

## Post Package Format

Use this shape for every delivered set of posts, one block per platform:

```markdown
## <Platform>: <post type>

<post text exactly as it will be posted>

- Length: <n> of <limit> (<counting rule>), checked with check_post.py
- Hashtags or tags: <n>, within the platform's rule
- Link: <where it goes: in the post, first reply, bio, sticker, none>
- Media: <file, size, ratio, duration>; alt text: "<alt text>"
- Labels: <AI content, paid partnership, automated account, or none>
- When: <suggested time and time zone, or "your call">
- Notes: <anything the person must do by hand>
```

## Ground Rules

- **Approval before anything goes public.** Drafting needs none. Posting, scheduling, replying, following, uploading or calling a write API needs the person's explicit yes for that action, because a public post cannot be fully taken back.
- **No fake engagement and no evasion.** No bought followers, likes or views (in the US this breaks the FTC's rule on fake indicators of social media influence), no engagement pods, no account farms, and no help hiding automation from a platform: no fingerprint spoofing, rotating proxies, CAPTCHA solving or stealth browser plugins. These get accounts banned, and they are the conduct bot detection exists to find.
- **Disclose.** Paid or gifted promotion gets the platform's paid-partnership tool and a clear "#ad" or "Sponsored"; realistic AI-generated or AI-altered media gets the platform's AI label; automated accounts get the automated or bot label where the platform has one.
- **Secrets stay secret.** Name where a token lives, never its value. Mask personal phone numbers and emails.
- **Accessibility is part of the post.** Alt text on every image, captions on every video, CamelCase multi-word hashtags, and no meaning carried by emoji or color alone.
- **The brand decides taste, the platform decides mechanics, the law and platform rules decide limits.** When a brand rule asks for something a platform forbids, say so and offer the nearest compliant option.

## Scripts

- `scripts/check_post.py`: text length by each platform's counting rule (X weighted, Bluesky graphemes, Threads UTF-8 bytes, Mastodon URL weighting), hashtag caps, Threads topic tags, and media checks against common placements. Run `python scripts/check_post.py --help`. Its limits carry the date they were verified; when a platform has changed a limit since, update the script's table and the platform file together.
