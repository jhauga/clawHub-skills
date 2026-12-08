# Media Specs Across Platforms

Verified: 2026-12-07. The platform files hold each platform's details and sources; this file is the cross-platform view, plus export commands.

## One master, many exports

Shoot or design once at the largest size, then export per platform:

| Master | Exports | Works on |
| --- | --- | --- |
| Vertical video 1080 x 1920 (9:16) | as is | TikTok, Instagram Reels and Stories, YouTube Shorts, Facebook Reels, Snapchat, Pinterest video, LinkedIn and X (mobile) |
| Portrait image 1080 x 1350 (4:5) | as is; 1080 x 1440 (3:4) for Instagram grid matching | Instagram, Facebook, LinkedIn, Threads, Bluesky, Mastodon, X (cropped in timeline) |
| Landscape video 1920 x 1080 (16:9) | as is | YouTube long-form, X, LinkedIn desktop, Facebook |
| Link card image 1200 x 630 (1.91:1) | as `og:image` | Every link preview: X, Facebook, LinkedIn (1200 x 627), Bluesky, Threads, Mastodon, Discord, Slack |
| Pin 1000 x 1500 (2:3) | as is | Pinterest |
| Thumbnail 1280 x 720 (16:9) | as is | YouTube |

## Hard limits that reject uploads

| Placement | Format | Size or length cap |
| --- | --- | --- |
| X image | JPG, PNG, WEBP; GIF | 5 MB; GIF 15 MB (web) |
| X video | MP4 or MOV, H.264, AAC | 140 s and 512 MB free; up to 4 h (16 GB) with Premium on web and iOS |
| Threads video | MP4 or MOV | 5 min, 1 GB |
| Bluesky image | JPEG, PNG, WebP | about 1 MB per image through the API (resize) |
| Bluesky video | MP4 | 10 min, 300 MB; 25 videos or 10 GB a day |
| Instagram Reel (app) | MP4 | 3 min |
| TikTok video | MP4 or MOV | 60 min uploaded on the web, 10 min in the app; 4 GB through the API |
| YouTube Short | any video | square or vertical, 3 min |
| YouTube video | MP4, MOV and others | 256 GB or 12 h |
| LinkedIn video | MP4 | 5 GB; 10 min is the safe length |
| LinkedIn document | PDF, PPT(X), DOC(X) | 100 MB, 300 pages |
| Pinterest image | BMP, JPEG, PNG, TIFF, WEBP | 20 MB |
| Pinterest video (organic) | MP4, M4V, MOV | 4 s to 5 min |
| GIPHY upload | GIF or video | 100 MB |

`scripts/check_post.py --media <file> --placement <name>` checks a file against these (run `--list` for placement names).

## Safe zones for vertical video (1080 x 1920)

App buttons, captions and the account name cover the edges. Keep text and faces inside roughly:

| Platform | Keep clear (approximate) |
| --- | --- |
| TikTok | top 150 px, bottom 450 px, right 150 px |
| Instagram Reels | top 14% (about 270 px), bottom 35% (about 670 px), 6% each side |
| YouTube Shorts | bottom 20%, right 15% |
| Facebook Reels | similar to Instagram |

A center box of about 900 x 1100 px is safe everywhere.

## Video basics that avoid recompression damage

- H.264 (High profile) or HEVC, AAC audio at 128 kbps or more, 48 kHz.
- 30 fps (or the source rate up to 60); constant frame rate.
- 8 to 12 Mbps for 1080p vertical; the platforms recompress anyway, so more does not help.
- `yuv420p` pixel format and `+faststart` so the file streams before it fully loads.
- Burn in captions for muted autoplay, or upload SRT where supported (YouTube, LinkedIn, Facebook, X).

## Export commands

Vertical 1080 x 1920 from any source, padded to fit:

```bash
ffmpeg -i in.mp4 -vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,fps=30,format=yuv420p" \
  -c:v libx264 -profile:v high -crf 20 -preset veryfast -c:a aac -b:a 160k -ar 48000 -movflags +faststart out-9x16.mp4
```

Trim to a length (for example 140 seconds for X free accounts):

```bash
ffmpeg -i in.mp4 -t 140 -c copy out-140s.mp4
```

Image to 1080 x 1350, cropped to fill:

```bash
magick in.png -resize 1080x1350^ -gravity center -extent 1080x1350 -strip out-4x5.jpg
```

Shrink a JPEG under about 1 MB for Bluesky:

```bash
magick in.jpg -resize 2000x2000\> -strip -quality 82 out-bsky.jpg
```

Make a looping GIF from a clip (palette for clean color):

```bash
ffmpeg -i clip.mp4 -vf "fps=15,scale=480:-1:flags=lanczos,split[a][b];[a]palettegen[p];[b][p]paletteuse" -loop 0 out.gif
```

SVG logo to PNG and a favicon:

```bash
magick -background none icon.svg -resize 256x256 icon.png
magick -background none icon.svg -define icon:auto-resize=16,32,48 favicon.ico
```

## Alt text

Describe what the image shows and why it is in the post, in one or two sentences; for screenshots of code or text, include the important text itself. Do not start with "Image of". Limits: X 1,000; Instagram and Threads 1,000 (Threads per item); Bluesky 2,000; Mastodon 1,500 by default; LinkedIn a few hundred (the editor shows the cap); Pinterest 500.
