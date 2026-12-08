#!/usr/bin/env python3
"""
check_post.py - check social media text and media against platform limits.

Text:
    python check_post.py --platform x "Text to check"
    python check_post.py --platform x,bluesky,mastodon --file post.txt
    echo "Text" | python check_post.py --platform threads
    python check_post.py --platform mastodon --limit 1000 --file post.txt

Media:
    python check_post.py --media clip.mp4 --placement tiktok-video
    python check_post.py --media card.png --placement instagram-feed,og-image

Lists:
    python check_post.py --list

Each platform is counted the way that platform counts:
    x, x-premium   twitter-text weighting: most Latin text 1, other scripts 2,
                   each emoji 2, every URL 23
    bluesky        graphemes (what a reader sees as one character), and bytes
    threads        UTF-8 bytes (the API counts emoji by their bytes)
    mastodon       graphemes, URLs as 23, remote mentions by username only

Limits were verified on LIMITS_VERIFIED below. When a platform changes a
limit, update this table and the platform's reference file together.

Exit codes: 0 all within limits, 1 something over a limit or rejected,
2 usage error or a file that cannot be read.

Standard library only. Media checks use ffprobe for video and Pillow,
ImageMagick or identify for images when they are installed, and say so when
they are not.
"""

import argparse
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import unicodedata

LIMITS_VERIFIED = "2026-12-07"

# ---------------------------------------------------------------------------
# Text limits
# ---------------------------------------------------------------------------
# counter: how length is counted. hashtags: maximum hashtags, or None.
TEXT_LIMITS = {
    "x": {"limit": 280, "counter": "x", "note": "free accounts"},
    "x-premium": {"limit": 25000, "counter": "x", "note": "Premium long posts"},
    "threads": {"limit": 500, "counter": "utf8", "topic_tags": 1, "links": 5,
                "note": "counted as UTF-8 bytes to be safe with emoji and non-Latin text"},
    "threads-attachment": {"limit": 10000, "counter": "chars", "note": "text attachment on a text-only post"},
    "bluesky": {"limit": 300, "counter": "graphemes", "bytes": 3000},
    "mastodon": {"limit": 500, "counter": "mastodon", "note": "default; servers set their own (use --limit)"},
    "facebook": {"limit": 63206, "counter": "chars"},
    "instagram": {"limit": 2200, "counter": "chars", "hashtags": 5, "fold": 125},
    "tiktok": {"limit": 4000, "counter": "chars", "note": "in the app"},
    "tiktok-api": {"limit": 2200, "counter": "chars", "note": "through the Content Posting API"},
    "youtube-title": {"limit": 100, "counter": "chars"},
    "youtube-description": {"limit": 5000, "counter": "chars", "hashtags": 60,
                            "note": "more than 60 hashtags and YouTube ignores all of them"},
    "linkedin": {"limit": 3000, "counter": "chars", "fold": 210},
    "linkedin-comment": {"limit": 1250, "counter": "chars"},
    "pinterest-title": {"limit": 100, "counter": "chars"},
    "pinterest-description": {"limit": 500, "counter": "chars"},
    "reddit-title": {"limit": 300, "counter": "chars"},
    "reddit-text": {"limit": 40000, "counter": "chars"},
    "telegram": {"limit": 4096, "counter": "chars"},
    "telegram-caption": {"limit": 1024, "counter": "chars"},
    "google-business": {"limit": 1500, "counter": "chars"},
}

# ---------------------------------------------------------------------------
# Media placements
# ---------------------------------------------------------------------------
# kind: image, video, gif, document. max_bytes, max_seconds, min_seconds.
# ratio: (low, high) allowed width/height, enforced as an error.
# want: recommended width/height ratio, a warning when far off.
MB = 1000 * 1000
GB = 1000 * MB
PLACEMENTS = {
    "x-image": {"kind": "image", "max_bytes": 5 * MB},
    "x-gif": {"kind": "gif", "max_bytes": 15 * MB, "note": "15 MB on the web, smaller on mobile"},
    "x-video": {"kind": "video", "max_bytes": 512 * MB, "max_seconds": 140, "note": "free accounts"},
    "x-video-premium": {"kind": "video", "max_bytes": 16 * GB, "max_seconds": 4 * 3600,
                        "note": "Premium, web and iOS, 1080p"},
    "threads-image": {"kind": "image", "max_bytes": 8 * MB, "min_width": 320, "max_width": 1440,
                      "note": "outside 320 to 1440 px wide is scaled"},
    "threads-video": {"kind": "video", "max_bytes": 1 * GB, "max_seconds": 300, "want": 9 / 16},
    "bluesky-image": {"kind": "image", "max_bytes": 1 * MB,
                      "note": "about 1 MB per image through the API; resize first"},
    "bluesky-video": {"kind": "video", "max_bytes": 300 * MB, "max_seconds": 600},
    "instagram-feed": {"kind": "image", "ratio": (0.75, 1.91), "want": 4 / 5,
                       "note": "4:5 (1080 x 1350) or 3:4 (1080 x 1440); the grid crops to 3:4"},
    "instagram-reel": {"kind": "video", "max_seconds": 180, "min_seconds": 3, "want": 9 / 16,
                       "note": "3 minutes in the app"},
    "instagram-story": {"kind": "any", "want": 9 / 16},
    "facebook-reel": {"kind": "video", "want": 9 / 16, "min_width": 540, "min_height": 960},
    "tiktok-video": {"kind": "video", "max_bytes": 4 * GB, "max_seconds": 3600, "min_seconds": 3,
                     "want": 9 / 16, "note": "4 GB through the API; 60 minutes uploaded on the web"},
    "tiktok-photo": {"kind": "image", "max_bytes": 20 * MB, "max_height": 1920, "max_width": 1920,
                     "note": "API: JPEG or WebP, up to 1080p"},
    "youtube-short": {"kind": "video", "max_seconds": 180, "ratio": (0.0, 1.0), "want": 9 / 16,
                      "note": "square or vertical, up to 3 minutes"},
    "youtube-video": {"kind": "video", "max_bytes": 256 * GB, "max_seconds": 12 * 3600, "want": 16 / 9},
    "youtube-thumbnail": {"kind": "image", "max_bytes": 2 * MB, "want": 16 / 9},
    "linkedin-image": {"kind": "image"},
    "linkedin-video": {"kind": "video", "max_bytes": 5 * GB, "min_seconds": 3, "max_seconds": 900,
                       "warn_seconds": 600, "note": "10 minutes is the safe length"},
    "linkedin-document": {"kind": "document", "max_bytes": 100 * MB, "note": "up to 300 pages"},
    "pinterest-image": {"kind": "image", "max_bytes": 20 * MB, "want": 2 / 3},
    "pinterest-video": {"kind": "video", "min_seconds": 4, "max_seconds": 300},
    "giphy-upload": {"kind": "any", "max_bytes": 100 * MB},
    "og-image": {"kind": "image", "max_bytes": 5 * MB, "want": 1200 / 630,
                 "note": "1200 x 630 for link previews"},
}

# ---------------------------------------------------------------------------
# Counting helpers
# ---------------------------------------------------------------------------
URL_RE = re.compile(
    r"(?:https?://[^\s<>\"']+)"
    r"|(?:(?<![@\w.])(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+"
    r"(?:com|org|net|io|dev|app|ai|co|me|edu|gov|xyz|info|tv|gg|ly|so|sh|page|site|blog|social)"
    r"(?:/[^\s<>\"']*)?)",
    re.IGNORECASE,
)
HASHTAG_RE = re.compile(r"(?<![\w#&])#(\w+)", re.UNICODE)
REMOTE_MENTION_RE = re.compile(r"@(\w+)@[\w.-]+\.\w+", re.UNICODE)

ZWJ = 0x200D


def _is_emoji_cp(cp):
    return (
        0x1F000 <= cp <= 0x1FAFF
        or 0x2600 <= cp <= 0x27BF
        or 0x2300 <= cp <= 0x23FF
        or 0x2B00 <= cp <= 0x2BFF
        or 0x1F1E6 <= cp <= 0x1F1FF
        or cp in (0x203C, 0x2049, 0x2122, 0x2139, 0x3030, 0x303D)
    )


def _extends(cp):
    """Code points that attach to the previous grapheme."""
    if unicodedata.combining(chr(cp)):
        return True
    cat = unicodedata.category(chr(cp))
    return (
        cat in ("Mn", "Me", "Mc")
        or cp in (0xFE0E, 0xFE0F, ZWJ, 0x20E3)
        or 0x1F3FB <= cp <= 0x1F3FF  # skin tones
        or 0xE0020 <= cp <= 0xE007F  # tag sequences (flags)
    )


def graphemes(text):
    """Approximate extended grapheme clusters with the standard library."""
    out = []
    cps = [ord(c) for c in text]
    i = 0
    while i < len(cps):
        start = i
        cp = cps[i]
        i += 1
        if cp == 0x0D and i < len(cps) and cps[i] == 0x0A:
            i += 1
        elif 0x1F1E6 <= cp <= 0x1F1FF and i < len(cps) and 0x1F1E6 <= cps[i] <= 0x1F1FF:
            i += 1  # regional indicator pair (flag)
        while i < len(cps):
            if _extends(cps[i]):
                if cps[i] == ZWJ and i + 1 < len(cps):
                    i += 2  # ZWJ joins the next code point
                else:
                    i += 1
            else:
                break
        out.append("".join(chr(c) for c in cps[start:i]))
    return out


def _x_weight_cp(cp):
    if (0x0000 <= cp <= 0x10FF or 0x2000 <= cp <= 0x200D
            or 0x2010 <= cp <= 0x201F or 0x2032 <= cp <= 0x2037):
        return 1
    return 2


def x_length(text):
    """twitter-text v3 weighted length."""
    text = unicodedata.normalize("NFC", text)
    total = 0
    pos = 0
    for m in URL_RE.finditer(text):
        total += _x_plain(text[pos:m.start()])
        total += 23
        pos = m.end()
    total += _x_plain(text[pos:])
    return total


def _x_plain(text):
    total = 0
    for g in graphemes(text):
        # An emoji, or a character shown as emoji (keycaps, U+FE0F), counts 2.
        if any(_is_emoji_cp(ord(c)) or ord(c) in (0xFE0F, 0x20E3) for c in g):
            total += 2
        else:
            total += sum(_x_weight_cp(ord(c)) for c in g)
    return total


def mastodon_length(text, url_weight=23):
    text = REMOTE_MENTION_RE.sub(lambda m: "@" + m.group(1), text)
    text = URL_RE.sub("x" * url_weight, text)
    return len(graphemes(text))


def count(text, counter):
    if counter == "x":
        return x_length(text)
    if counter == "graphemes":
        return len(graphemes(text))
    if counter == "utf8":
        return len(text.encode("utf-8"))
    if counter == "mastodon":
        return mastodon_length(text)
    return len(text)


COUNTER_NAMES = {
    "x": "twitter-text weighted",
    "graphemes": "graphemes",
    "utf8": "UTF-8 bytes",
    "mastodon": "graphemes, URLs as 23",
    "chars": "characters",
}


def hashtags(text):
    return [t for t in HASHTAG_RE.findall(text) if not t.isdigit()]


# ---------------------------------------------------------------------------
# Text check
# ---------------------------------------------------------------------------
def check_text(text, platform, limit_override=None):
    spec = TEXT_LIMITS[platform]
    limit = limit_override or spec["limit"]
    n = count(text, spec["counter"])
    problems, notes = [], []
    if n > limit:
        problems.append(f"{n - limit} over the limit")
    if "bytes" in spec:
        b = len(text.encode("utf-8"))
        if b > spec["bytes"]:
            problems.append(f"{b} UTF-8 bytes, over {spec['bytes']}")
    tags = hashtags(text)
    if spec.get("hashtags") is not None and len(tags) > spec["hashtags"]:
        problems.append(f"{len(tags)} hashtags, over {spec['hashtags']}")
    if spec.get("topic_tags") and len(tags) > spec["topic_tags"]:
        notes.append(f"{len(tags)} hashtags: only the first (#{tags[0]}) becomes the topic tag")
    if spec.get("links"):
        links = len(URL_RE.findall(text))
        if links > spec["links"]:
            problems.append(f"{links} links, over {spec['links']}")
    if spec.get("fold") and len(text) > spec["fold"]:
        notes.append(f"about the first {spec['fold']} characters show before the fold: "
                     f"\"{text[:spec['fold']].strip()}...\"")
    if platform.startswith("x") and tags and len(tags) > 2:
        notes.append(f"{len(tags)} hashtags; 1 or 2 read better on X")
    if spec.get("note"):
        notes.append(spec["note"])
    return {
        "platform": platform,
        "count": n,
        "limit": limit,
        "counted_as": COUNTER_NAMES[spec["counter"]],
        "hashtags": len(tags),
        "ok": not problems,
        "problems": problems,
        "notes": notes,
    }


# ---------------------------------------------------------------------------
# Media check
# ---------------------------------------------------------------------------
IMAGE_EXT = {".jpg", ".jpeg", ".png", ".webp", ".bmp", ".tif", ".tiff", ".heic"}
VIDEO_EXT = {".mp4", ".mov", ".m4v", ".webm", ".mkv", ".avi", ".3gp"}


def probe_video(path):
    if not shutil.which("ffprobe"):
        return None, "ffprobe is not installed, so duration and size in pixels were not read"
    cmd = ["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", path]
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=60, check=True).stdout
    except (subprocess.SubprocessError, OSError) as exc:
        return None, f"ffprobe could not read the file: {exc}"
    data = json.loads(out)
    video = next((s for s in data.get("streams", []) if s.get("codec_type") == "video"), None)
    audio = next((s for s in data.get("streams", []) if s.get("codec_type") == "audio"), None)
    info = {"duration": float(data.get("format", {}).get("duration") or 0)}
    if video:
        w, h = int(video.get("width", 0)), int(video.get("height", 0))
        rotation = 0
        for side in video.get("side_data_list", []) or []:
            if "rotation" in side:
                rotation = int(side["rotation"])
        rotation = rotation or int((video.get("tags") or {}).get("rotate", 0) or 0)
        if abs(rotation) % 180 == 90:
            w, h = h, w
        info.update(width=w, height=h, vcodec=video.get("codec_name"))
    if audio:
        info["acodec"] = audio.get("codec_name")
    return info, None


def probe_image(path):
    try:
        from PIL import Image  # type: ignore
        with Image.open(path) as im:
            frames = getattr(im, "n_frames", 1)
            return {"width": im.width, "height": im.height, "frames": frames}, None
    except ImportError:
        pass
    except OSError as exc:
        return None, f"Pillow could not read the file: {exc}"
    for tool in (["magick", "identify"], ["identify"]):
        if shutil.which(tool[0]):
            try:
                out = subprocess.run(tool + ["-format", "%w %h\n", path], capture_output=True,
                                     text=True, timeout=60, check=True).stdout.split()
                return {"width": int(out[0]), "height": int(out[1]), "frames": len(out) // 2}, None
            except (subprocess.SubprocessError, OSError, ValueError, IndexError) as exc:
                return None, f"{tool[0]} could not read the file: {exc}"
    return None, "Neither Pillow nor ImageMagick is installed, so the size in pixels was not read"


def fmt_bytes(n):
    for unit, size in (("GB", GB), ("MB", MB), ("KB", 1000)):
        if n >= size:
            return f"{n / size:.1f} {unit}"
    return f"{n} B"


def check_media(path, placement):
    spec = PLACEMENTS[placement]
    problems, notes = [], []
    size = os.path.getsize(path)
    ext = os.path.splitext(path)[1].lower()
    kind = "gif" if ext == ".gif" else "video" if ext in VIDEO_EXT else \
        "image" if ext in IMAGE_EXT else "document" if ext in {".pdf", ".ppt", ".pptx", ".doc", ".docx"} else "other"
    want_kind = spec["kind"]
    if want_kind != "any" and want_kind != kind and not (want_kind == "image" and kind == "gif"):
        problems.append(f"expects {want_kind}, got {kind} ({ext or 'no extension'})")
    if spec.get("max_bytes") and size > spec["max_bytes"]:
        problems.append(f"{fmt_bytes(size)}, over {fmt_bytes(spec['max_bytes'])}")
    info, warn = ({}, None)
    if kind == "video":
        info, warn = probe_video(path)
    elif kind in ("image", "gif"):
        info, warn = probe_image(path)
    if warn:
        notes.append(warn)
    info = info or {}
    w, h = info.get("width"), info.get("height")
    dur = info.get("duration")
    if dur:
        if spec.get("max_seconds") and dur > spec["max_seconds"]:
            problems.append(f"{dur:.1f} s, over {spec['max_seconds']} s")
        if spec.get("min_seconds") and dur < spec["min_seconds"]:
            problems.append(f"{dur:.1f} s, under {spec['min_seconds']} s")
        if spec.get("warn_seconds") and dur > spec["warn_seconds"]:
            notes.append(f"{dur:.1f} s is past the safe length of {spec['warn_seconds']} s")
    if w and h:
        ratio = w / h
        if spec.get("ratio"):
            low, high = spec["ratio"]
            if not (low - 0.01 <= ratio <= high + 0.01):
                problems.append(f"ratio {w}:{h} ({ratio:.3f}) is outside {low:.3f} to {high:.3f}")
        if spec.get("want") and abs(ratio - spec["want"]) / spec["want"] > 0.03:
            notes.append(f"ratio {ratio:.3f}; this placement wants about {spec['want']:.3f}")
        for key, label, val in (("min_width", "wide", w), ("min_height", "tall", h)):
            if spec.get(key) and val < spec[key]:
                problems.append(f"{val} px {label}, under {spec[key]} px")
        for key, label, val in (("max_width", "wide", w), ("max_height", "tall", h)):
            if spec.get(key) and val > spec[key]:
                notes.append(f"{val} px {label}; over {spec[key]} px is scaled down")
    if info.get("vcodec") and info["vcodec"] not in ("h264", "hevc"):
        notes.append(f"video codec {info['vcodec']}; H.264 or HEVC is safest")
    if kind == "video" and info and not info.get("acodec"):
        notes.append("no audio track")
    if spec.get("note"):
        notes.append(spec["note"])
    return {
        "file": path,
        "placement": placement,
        "bytes": size,
        "width": w,
        "height": h,
        "seconds": round(dur, 2) if dur else None,
        "ok": not problems,
        "problems": problems,
        "notes": notes,
    }


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------
def print_result(res, as_json):
    if as_json:
        return
    status = "OK  " if res["ok"] else "OVER"
    if "platform" in res:
        print(f"[{status}] {res['platform']}: {res['count']} of {res['limit']} "
              f"({res['counted_as']}), {res['hashtags']} hashtags")
    else:
        dims = f"{res['width']} x {res['height']}" if res["width"] else "size unknown"
        secs = f", {res['seconds']} s" if res["seconds"] else ""
        print(f"[{status}] {res['placement']}: {os.path.basename(res['file'])}, "
              f"{fmt_bytes(res['bytes'])}, {dims}{secs}")
    for p in res["problems"]:
        print(f"    problem: {p}")
    for n in res["notes"]:
        print(f"    note: {n}")


def main(argv=None):
    ap = argparse.ArgumentParser(
        description=f"Check social posts and media against platform limits (verified {LIMITS_VERIFIED}).")
    ap.add_argument("text", nargs="?", help="text to check (or use --file, or stdin)")
    ap.add_argument("--platform", help="one or more platforms, comma-separated")
    ap.add_argument("--file", help="read the text from this file (UTF-8)")
    ap.add_argument("--limit", type=int, help="override the limit (for example a Mastodon server's own)")
    ap.add_argument("--media", help="a media file to check")
    ap.add_argument("--placement", help="one or more media placements, comma-separated")
    ap.add_argument("--list", action="store_true", help="list platforms and placements")
    ap.add_argument("--json", action="store_true", help="print results as JSON")
    args = ap.parse_args(argv)

    if args.list:
        print(f"Limits verified {LIMITS_VERIFIED}\n\nText platforms:")
        for name, spec in TEXT_LIMITS.items():
            print(f"  {name:22} {spec['limit']:>6}  {COUNTER_NAMES[spec['counter']]}")
        print("\nMedia placements:")
        for name, spec in PLACEMENTS.items():
            print(f"  {name:22} {spec['kind']}")
        return 0

    results = []
    if args.media:
        if not args.placement:
            ap.error("--media needs --placement (see --list)")
        if not os.path.isfile(args.media):
            print(f"Cannot read {args.media}", file=sys.stderr)
            return 2
        for p in args.placement.split(","):
            p = p.strip()
            if p not in PLACEMENTS:
                ap.error(f"unknown placement {p!r} (see --list)")
            results.append(check_media(args.media, p))
    if args.platform:
        if args.file:
            try:
                with open(args.file, encoding="utf-8") as fh:
                    text = fh.read()
            except OSError as exc:
                print(f"Cannot read {args.file}: {exc}", file=sys.stderr)
                return 2
        elif args.text is not None:
            text = args.text
        elif not sys.stdin.isatty():
            text = sys.stdin.read()
        else:
            ap.error("give the text, --file, or pipe text in")
        text = text.rstrip("\n")
        for p in args.platform.split(","):
            p = p.strip()
            if p not in TEXT_LIMITS:
                ap.error(f"unknown platform {p!r} (see --list)")
            results.append(check_text(text, p, args.limit))
    if not results:
        ap.error("give --platform (text) or --media with --placement, or --list")

    if args.json:
        print(json.dumps({"verified": LIMITS_VERIFIED, "results": results}, indent=2, ensure_ascii=False))
    for r in results:
        print_result(r, args.json)
    return 0 if all(r["ok"] for r in results) else 1


if __name__ == "__main__":
    if hasattr(signal, "SIGPIPE"):
        signal.signal(signal.SIGPIPE, signal.SIG_DFL)  # quiet when piped into head
    sys.exit(main())
