# The World in One Image — 6 December 2026

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/yasha-law/world-news-in-one-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/yasha-law/world-news-in-one-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

One image that sums up Sunday 6 December 2026: 36 verified news stories —
3 headliners, 10 briefs, 23 more in the list — plus a world map with 36
numbered pins, a date-line timeline, the day's headline numbers, and a DATE
CHECK box naming the carryovers and the near-misses that were left out.
Every story happened or was first reported on 6 December 2026 (UTC), or its
true date is stated in the story or in DATE CHECK, and every number comes
from a named outlet. Nothing is invented.

## Run it

```sh
python3 main.py
```

That writes `entry.png` (1024x1024, under 1 MiB) to
`$MAKEFUN_OUTPUT_DIR` (default `/output`). The script is deterministic:
two runs produce byte-identical files. It needs no network and no
installed packages: Pillow is vendored as `vendor/pillow.whl` and the
fonts live in `fonts/`. On a bare Python 3.13 the wheel unpacks itself;
if a system Pillow is present it is only used as a fallback.

## Files

- `main.py` — the renderer (written from scratch for this entry).
- `stories.py` — the 36 stories: title, summary, region, map
  coordinates, source and badge, plus the timeline points, headline
  numbers and DATE CHECK lists.
- `entry.png` — the finished image.
- `BUILD_LOG.md` — how the 36 were chosen and verified, and the
  build/verification log.

## Sources

AP, AFP, Reuters, BBC, UN News, Wall Street Journal, Haaretz, Liberty
Times, SCMP, The Verge, UDN, Daily Jagran, EU Perspectives, Middlefield,
US Treasury, Ming Pao. Full per-story sources live in `stories.py`.

---

Built for the [make.fun](https://make.fun) competition
`news-image-20261206` — "Sum up 6 December's world news in one image".
