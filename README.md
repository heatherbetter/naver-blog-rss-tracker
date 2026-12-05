# naver-blog-rss-tracker

A small Python tool that watches Naver blogs through their public RSS
feeds and lists posts published after a given date.

I run it every evening to scan reference blogs for new topic signals
before planning the next day's posts.

## Usage

```bash
python rss_tracker.py 2026-12-05
```

- Standard library only, no dependencies.
- Blog IDs are configured at the top of `rss_tracker.py`.
- Output: new posts per blog with publish time (KST), title, and link.

Part of the HeatherBetter blog workflow — https://blog.naver.com/heatherbetter
