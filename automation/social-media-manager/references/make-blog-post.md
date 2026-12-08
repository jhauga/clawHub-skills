# Working with make-blog-post

`make-blog-post` turns code into a blog post in its author's voice and saves nothing until the draft is approved. It never publishes. This skill takes over when the post needs to reach people on social media, and it hands back when a social idea needs to become a post.

Check whether `make-blog-post` is in the session's available skills. When it is not, write the social posts from the published post alone, and say that a blog draft is outside this skill.

## Blog post first, then social

1. **Let make-blog-post finish.** It owns the subject, the voice profile, the draft, SEO for the post, the approval and the file. Do not start social copy until the post is approved, because the title, slug and description can still change.
2. **Collect from the approved post:** title, description, slug, primary keyword, published URL (or the URL it will have), the code sample's one-line purpose, and the voice profile it used. A saved voice profile (from `make-blog-post`'s `voice-profile-template.md`) is the best voice evidence for the social posts too; the brand's social-brand file still wins on social specifics such as emoji and hashtags.
3. **Check the link preview** the post will produce before writing around it: `og:title`, `og:description`, `og:image` (1200 x 630), `og:url`, and `twitter:card` set to `summary_large_image` ([seo-geo-aeo.md](seo-geo-aeo.md)). A missing image makes every link post weaker on every platform. When the site's template lacks these, say so and offer the fix to the site, not to the post.
4. **Write platform-native posts**, not one summary pasted everywhere ([content-playbook.md](content-playbook.md)):
   - X: one strong post, or a short thread, with the link in a reply when reach matters more than clicks.
   - LinkedIn: the lesson in the post body, the link near the end or in a comment.
   - Bluesky, Threads, Mastodon: one post with the link card; Mastodon gets CamelCase tags.
   - DEV, Hashnode, Medium: a syndicated copy with the canonical URL pointing at the original ([platforms/others.md](platforms/others.md)).
   - Instagram, TikTok, YouTube Shorts: only when there is something to show; a 20 to 45 second screen recording of the code running often beats a quote card.
   - Pinterest: a 2:3 pin with the title as a keyword phrase, linking to the post.
   - Reddit: only in a subreddit whose rules allow it, written as a contribution, not an advertisement.
5. **Never link before the post is live.** A dead link in a scheduled post cannot be fixed on most platforms after the fact. When scheduling, set the social time after the blog's publish time and check the URL returns 200 first.
6. **Deliver the post package** and stop for approval, the same gate `make-blog-post` uses.

## Social first, then blog

When a thread, a carousel or a reply did well and the person wants it as a post:

1. Gather the social text, the questions people asked in replies, and any code shown.
2. Hand it to `make-blog-post` as the subject, with the author's past posts as voice samples. It applies its own rules (one purpose, generalized sample, security rules, approval gate).
3. When the post is live, link it back from the original social post as a reply, where the platform allows editing or replying.

## What stays with make-blog-post

- The post's voice profile, front matter, SEO level, file and destination.
- Its security and content rules: no credentials, cliche sample data, nothing from the working context. Social posts about the post follow the same rules.
- Committing, pushing and publishing the blog post. Those are the person's calls, as is publishing the social posts.
