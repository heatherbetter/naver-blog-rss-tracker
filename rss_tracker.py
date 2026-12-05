"""Naver blog RSS tracker.

Fetches the latest posts from a list of Naver blogs via their public RSS
feeds (https://rss.blog.naver.com/{blog_id}.xml) and prints posts
published after a given date. Used to watch reference blogs for new
topics every evening.

Usage:
    python rss_tracker.py 2026-12-05
"""

import sys
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone, timedelta

BLOG_IDS = [
    "heatherbetter",   # my blog
    "studyinghamtol",  # my finance blog
    # add reference blog ids here
]

KST = timezone(timedelta(hours=9))


def fetch_posts(blog_id):
    url = f"https://rss.blog.naver.com/{blog_id}.xml"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        root = ET.fromstring(resp.read())
    posts = []
    for item in root.iter("item"):
        title = (item.findtext("title") or "").strip()
        link = (item.findtext("link") or "").strip()
        raw = (item.findtext("pubDate") or "").strip()
        try:
            dt = datetime.strptime(raw, "%a, %d %b %Y %H:%M:%S %z")
        except ValueError:
            continue
        posts.append((dt.astimezone(KST), title, link))
    return posts


def main():
    since = sys.argv[1] if len(sys.argv) > 1 else datetime.now(KST).strftime("%Y-%m-%d")
    since_dt = datetime.strptime(since, "%Y-%m-%d").replace(tzinfo=KST)
    for blog_id in BLOG_IDS:
        try:
            posts = fetch_posts(blog_id)
        except Exception as exc:  # keep going for the other blogs
            print(f"[{blog_id}] fetch failed: {exc}")
            continue
        fresh = [p for p in posts if p[0] >= since_dt]
        print(f"[{blog_id}] {len(fresh)} new post(s) since {since}")
        for dt, title, link in fresh:
            print(f"  {dt:%m-%d %H:%M}  {title}")
            print(f"           {link}")


if __name__ == "__main__":
    main()
