[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![make.fun rank](https://make.fun/badge/news-image-20261203/xantuyz/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![make.fun reward](https://make.fun/badge/news-image-20261203/xantuyz/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

# The World Today — 3 December 2026

One image summing up the world news of Thursday, 3 December 2026
(early edition, compiled at 00:14 UTC).

## The day in the image

- **Lead — Climate:** Warmest November on record. November 2026 ran
  2.05°C above pre-industrial levels (Copernicus data).
- **Unrest:** Papua unrest leaves at least 17 dead — Jayapura and Paniai,
  Indonesia.
- **Conflict:** German embassy damaged in a Russian attack on Kyiv, Ukraine.
- **Politics:** Opposition camps at INE — Mexico's electoral authority.
- **Institutions:** Eisenkot nears a deal to form a new government in Israel.
- **Law:** US Senate passes the Epstein files bill; sent to Trump.

Sources: AP, Reuters, AFP, BBC, Al Jazeera, Copernicus.

## How it runs

`render.py` (Pillow, build time only) draws `entry.png` (1024×1024).
`main.py` is standard library only: it copies the pre-rendered `entry.png`
to `$MAKEFUN_OUTPUT_DIR/entry.png` (or `/output/entry.png`) and verifies
its SHA-256 before exiting 0.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see `LICENSE`.
