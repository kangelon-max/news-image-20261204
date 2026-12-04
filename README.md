# The World in One Day — Friday 4 December 2026

A Python program that draws a one-page newspaper poster summing up the
verified world news of Friday 4 December 2026, and writes it to
`/output/entry.png` (1024×1024 PNG, deterministic — the same bytes on
every run).

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/kangelon-max/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/kangelon-max/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

## The day it sums up

- **Hero:** Bitcoin crashes about 12% to near $52,000 — a two-year low —
  after a US warning that AI advances threaten today's encryption;
  cybersecurity shares surge.
- **Panels:** Kyiv's day of mourning after a third day of Russian
  strikes · the White House hosts the AI accord firms · South Korea cuts
  ex-president Yoon's sentence to 23 years.
- **Briefs:** 14 more verified stories from India, Australia, Germany,
  climate, diplomacy, markets and sport, plus a markets strip. Every
  figure was checked against the day's reporting (Reuters, Yonhap, WMO,
  ACCC, CoinMarketCap, CoinGlass); claims are labelled as claims.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.png
```

The program draws the poster with Pillow and the DejaVu fonts; where
those are unavailable it copies the `entry.png` shipped in this
repository, which the same program rendered.
