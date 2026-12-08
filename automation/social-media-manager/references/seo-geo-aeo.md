# Social SEO, Link Previews, GEO and AEO

Verified: 2026-12-07. Check first: Google's "Optimizing your website for generative AI features on Google Search" (<https://developers.google.com/search/docs/fundamentals/ai-optimization-guide>, May 15, 2026, updated since), <https://ogp.me/>, and X's cards documentation on <https://docs.x.com/>.

## Terms

- **Social SEO:** being found by search inside social platforms (TikTok, YouTube, Instagram, Pinterest, LinkedIn search) and by web search engines that index social posts.
- **GEO (generative engine optimization)** and **AEO (answer engine optimization):** being cited or named in AI-generated answers (Google AI Overviews and AI Mode, ChatGPT, Perplexity, Gemini, Claude, Copilot). The terms overlap; AEO is sometimes used for direct-answer surfaces (snippets, voice) and GEO for generative ones.

## Link previews (Open Graph and X cards)

Every link post on every platform depends on the linked page's tags. Put these in the page's `<head>`:

```html
<meta property="og:title" content="Slugify Text in PowerShell">
<meta property="og:description" content="Turn any string into a URL-safe slug with one function.">
<meta property="og:image" content="https://example.com/og/slugify-text.png">
<meta property="og:image:alt" content="Code that turns 'Hello, World!' into 'hello-world'">
<meta property="og:url" content="https://example.com/posts/slugify-text/">
<meta property="og:type" content="article">
<meta name="twitter:card" content="summary_large_image">
```

- `og:image`: 1200 x 630, under 5 MB (smaller is faster), absolute HTTPS URL, text inside the center so square crops still read.
- One image per page, made for that page; a generic logo card earns fewer clicks.
- Caches: platforms cache previews. Refresh with Meta's Sharing Debugger and LinkedIn's Post Inspector; X refreshes over time (re-check in the composer); Bluesky and Mastodon build the card when the post is made.
- GitHub repositories: set the "Social preview" image in the repository settings (1280 x 640).

## Social SEO, platform by platform

| Platform | What search reads | Do this |
| --- | --- | --- |
| YouTube | Title, description, chapters, captions, spoken words | Searched phrase first in the title; chapters; correct captions |
| TikTok | Caption, on-screen text, spoken words, hashtags | Say and show the phrase in the first seconds |
| Instagram | Caption, on-screen text, alt text, name field, hashtags (5 max) | Keywords in the name field and first caption line; public professional accounts can be indexed by Google and Bing |
| Pinterest | Pin title, description, board names, image text | Title as the searched phrase; boards named by topic |
| LinkedIn | Post text, headline, Page About, skills | Clear terms; posts can appear in web search |
| X, Threads, Bluesky | Post text | Plain terms people search for; Threads and many X posts are indexed by web search |
| Reddit | Title and body | Titles that state the question or answer; heavily indexed by Google |

Alt text is read by search systems as well as screen readers; write it for people first.

## GEO and AEO: what the evidence supports

Google's own guide (May 2026) says that optimizing for its generative AI features is still SEO: AI Overviews and AI Mode use the same index and ranking systems as Search, and unique, useful, non-commodity content matters most. Its "Mythbusting" section says you do not need, for Google:

- an `llms.txt` file or other AI-specific machine-readable files;
- content "chunking" or rewriting pages for AI;
- special AI schema or markup beyond normal structured data;
- manufactured mentions: AI features surface authentic third-party coverage (blogs, videos, forum discussions), and inauthentic mentions do not help.

Research on generative engines (Aggarwal et al., "GEO: Generative Engine Optimization", KDD 2024; later studies through 2026) found that content with statistics, citations to sources and quotations is cited more, and that AI search leans on earned media (third-party coverage) over a brand's own pages. Other engines (ChatGPT, Perplexity) cite a different and less search-ranked set of pages than Google does, so presence outside your own site matters more there.

What follows for a brand on social media:

1. **Be the clearest source.** Answer-first pages and posts: the question, then the direct answer, then the detail. Real numbers, dates and sources.
2. **Be consistent as an entity.** The same name, the same one-sentence description, the same canonical links on the site, the repository, every social profile and package registry (the social-brand file's entity sentence). Link profiles to the site, and list them in the site's Organization or Person structured data (`sameAs`); that is ordinary SEO, and it helps every system connect the profiles.
3. **Earn third-party mentions honestly:** useful answers on Reddit, Stack Overflow, Hacker News, DEV and GitHub discussions; talks, podcasts and videos; other people's blog posts. Disclose that you are the maker when you mention your own project.
4. **Keep it fresh:** update docs and pages when facts change, with visible dates.
5. **Let crawlers in, on purpose.** `robots.txt` decides which AI crawlers may fetch the site (for example `OAI-SearchBot`, `PerplexityBot`, `Google-Extended` for Gemini training; Googlebot itself serves AI Overviews). Blocking search crawlers removes you from their answers.
6. **`llms.txt` is optional.** Harmless to add for tools that read it, but not a ranking lever for Google and not proven elsewhere.
7. **Measure it:** referrals from `chatgpt.com`, `perplexity.ai`, `gemini.google.com` and `copilot.microsoft.com` in analytics; Search Console reports AI features traffic under Search; ask the main assistants the questions your audience asks and note who they cite.

## What not to do

- No fake reviews, sock-puppet accounts or planted "recommendations" in forums: they break platform rules and, in the US, the FTC's rule on fake reviews and fake indicators of social media influence.
- No mass-produced pages or posts made only to be picked up by AI engines; Google's guidance treats scaled low-value content as spam.
