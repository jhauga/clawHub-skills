# Working with a social-brand skill

A `social-brand` skill is a workspace skill: one per project, brand or organization, kept in that project's repository or workspace. This global skill knows how social media works. The workspace skill knows what this brand sounds like, looks like and posts. Together they produce posts that are both correct for the platform and right for the brand.

## Where to look

In order, stop at the first one found:

1. `.claude/skills/social-brand/SKILL.md` in the current repository or workspace folder.
2. `.github/skills/social-brand/SKILL.md` in the current repository.
3. A skill named `social-brand` in the session's available skills list.
4. A path the person names.

When the workspace holds several brands (a monorepo, an organization folder), the skill may be named `social-brand-<brand>`. Ask which one applies when the request does not say.

## What it holds

Every section is optional, but each one that exists is binding for that brand:

| Section | What it decides |
| --- | --- |
| Identity | Name, one-sentence description (the "entity sentence" used everywhere for consistency), audience, canonical links |
| Accounts | Which platforms are active, public handles, which are dormant or never to be used |
| Voice | Tone, person, words to use and avoid, emoji policy, casing, approved sample posts |
| Visuals | Logo and mark files, colors, fonts, templates, watermark rules, alt-text style |
| Hashtags and keywords | Branded tags, topic tags per platform, search keywords |
| Content pillars and cadence | What the brand posts about, and how often on each platform |
| Links and tracking | UTM convention, link-in-bio, OG image source, canonical URLs |
| Posting setup | Manual, scheduler or API; who approves; where credentials live (names only) |
| Claims and compliance | Facts it may state, claims it must never make, attribution and license notes, disclosures |
| Never | Topics, formats or tactics the brand does not use |

The template is [../assets/social-brand-template.md](../assets/social-brand-template.md).

## How the two rank

| Question | Who decides |
| --- | --- |
| Tone, wording, emoji, visuals, hashtags, platforms, cadence | social-brand |
| Character limits, sizes, file types, post types, API behavior | This skill (the platform's rules) |
| Spam, automation, disclosure and AI-label rules, law | The platform and the law, through this skill; a brand rule cannot relax them |
| A brand rule that a platform forbids (for example 10 hashtags on Instagram, where the cap is 5) | Follow the platform, say which brand rule could not be met, and suggest updating the brand file |
| Anything the brand file does not cover | This skill's defaults, flagged as defaults in the post package |

## Using it in a task

- Quote the entity sentence and canonical links exactly; consistency across profiles is part of search and AI-answer visibility ([seo-geo-aeo.md](seo-geo-aeo.md)).
- Use the approved sample posts as voice evidence, never as text to copy.
- Use only handles the file lists. Never guess a handle: a wrong @mention tags a stranger.
- Use asset paths from the file. When an asset is missing for a size the platform needs, say which size and offer to make it from the brand's source files.
- When the file is stale (its "Last reviewed" date is old, or it contradicts the repository), point out what differs and ask before following either.

## Creating or updating one

Create it from inside the brand's own workspace, so the session can read that project's design documents, logos and README:

1. Copy [../assets/social-brand-template.md](../assets/social-brand-template.md) to `.claude/skills/social-brand/SKILL.md` (or the `.github/skills/` path the workspace uses).
2. Fill each section from the repository's own sources: README, design language or style guide, logo files, changelog, license and notice files, existing social profiles the person names.
3. Leave a `TODO:` for anything the sources do not settle, and ask the person once, as a short list, for handles, platforms and approval rules.
4. Keep only public information in it. No passwords, tokens, private email addresses or phone numbers.
5. Set "Last reviewed" to today's date.
