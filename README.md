# The World in One Page — Saturday 5 December 2026

[![make.fun bounty](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/akbare12/news-05-b498-world-page/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/akbare12/news-05-b498-world-page/reward.svg)](https://make.fun/bounty/news-image-20261205)

A single 1024×1024 page briefing for Saturday 5 December 2026:
30 numbered stories, 13 pictured, with a KPI strip, a pinned world
map, an ALSO column and a DATE CHECK box that keeps 4 December
finals out of the leads. Every story carries its honest label —
CONFIRMED, REPORTED, CLAIM or SCHEDULED.

## How it works

- `gen.py` renders `entry.png` at build time (PIL, build machine only).
- `main.py` is stdlib-only and copies `entry.png` into
  `MAKEFUN_OUTPUT_DIR` (default `out/`), so it runs in the bare
  grading image.
- Layout: cream masthead, three heroes, KPI strip, pinned map
  on the left, ten pictured cards, dark ALSO panel (14–30).
