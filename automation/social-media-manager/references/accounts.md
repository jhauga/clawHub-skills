# Making and Securing Accounts

Verified: 2026-12-07. Sign-up steps change often; check the platform's help page as you go.

## Before signing up anywhere

1. **Pick one handle** and check it on every platform at once (and as a domain). Short, pronounceable, no numbers unless they are the brand. Reserve it on platforms you may use later, but leave them clearly marked ("Coming soon, find us on ...") rather than empty.
2. **Use a shared brand mailbox** (not a person's inbox) and a password manager entry per platform. Two-factor authentication with an authenticator app or a security key, not SMS where avoidable; store recovery codes in the password manager.
3. **Write the profile once:** the entity sentence, the canonical link, the logo (square, readable at 40 px), a banner per platform size. Keep them identical everywhere ([seo-geo-aeo.md](seo-geo-aeo.md)).
4. **Separate automated accounts** from human ones: a bot gets its own account, labeled, never a person's main account.

## Platform notes

| Platform | Account to make | Notes |
| --- | --- | --- |
| X | Personal or brand account; Premium for long posts, long video and ranking preference; Verified Organizations for companies | Turn on the "Automated" label for bots; a phone number may be required |
| Threads | Uses an Instagram account | Can be public and indexed even when the Instagram account is used mostly for Stories |
| Bluesky | Any account; set a domain handle (`@example.com`) by DNS TXT record or a `/.well-known/atproto-did` file | Bluesky also verifies notable accounts and lets trusted organizations verify others |
| Mastodon | An account on a server whose rules fit (some ban brands or bots); or self-host | Verify the profile link with `rel="me"` on the site, shown as a green check |
| Instagram | Switch to a **Creator** or **Business** professional account | Needed for the API, insights, Google indexing; Business accounts lose most popular music |
| Facebook | A **Page** (managed from a personal profile with two-factor on) inside a Meta business portfolio | Add a second admin; Meta Business Suite for scheduling and roles |
| TikTok | **Business** account for brands (Commercial Music Library, ads, link in bio); Creator (personal) for individuals | Business Center for teams |
| YouTube | A channel on a Brand Account (so several managers can be added) | Verify the channel by phone for custom thumbnails and long uploads |
| LinkedIn | Company **Page** (needs a personal profile to create it) and, for individuals, a profile with Creator mode features | Add Page admins; showcase pages for sub-brands |
| Pinterest | **Business** account; claim the website (meta tag or DNS) | Claiming adds the site's name to Pins and unlocks analytics |
| Reddit | A plain account; build history by taking part before posting anything of your own | Many subreddits require account age or karma |
| GIPHY | A brand or artist channel; apply for verification | Needed for channel uploads by API |
| GitHub (for software brands) | Organization profile with a README and social preview images | Often the first place people look |

Minimum age is 13 on most platforms (higher in some countries); brand accounts are opened by an adult who controls the business.

## Security habits

- Two admins on every brand Page or business portfolio; remove people who leave.
- Connected apps: review and revoke third-party access every quarter (each platform has a "connected apps" or "apps and sessions" page).
- App passwords (Bluesky) and per-app tokens instead of the main password for every tool.
- Phishing: "copyright violation" and "verification" DMs asking to log in are the most common account-takeover route on Instagram, Facebook and X. Platforms do not ask for passwords by DM.
- Never buy or sell accounts or handles; Instagram's terms forbid it and transfers are a common cause of bans.
