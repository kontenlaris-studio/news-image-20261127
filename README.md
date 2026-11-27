<div align="center">

<img src="assets/logo.png?v=1" width="280" alt="News Image — 27 November 2026 logo">

**One poster summing up the day's world news.**

[![Language: Python](https://img.shields.io/badge/Language-Python-0A1931?style=for-the-badge&labelColor=FF7A00&color=0A1931)](#)
[![License: MIT](https://img.shields.io/badge/License-MIT-0A1931?style=for-the-badge&labelColor=FF7A00&color=0A1931)](LICENSE)
[![By Kontenlaris Studio](https://img.shields.io/badge/By-Kontenlaris%20Studio-0A1931?style=for-the-badge&labelColor=FF7A00&color=0A1931)](https://github.com/kontenlaris-studio)

</div>

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/kontenlaris-studio/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/kontenlaris-studio/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

# News Image — 27 November 2026

One poster that sums up Friday 27 November 2026's world news. `main.py`
draws a deterministic 1024x1024 PNG (`artwork.png`, also written to
`/output/entry.png`) using only Pillow and system DejaVu fonts — no network,
no clock, no randomness, so two runs write byte-identical files.

## The six stories (all verified against Reuters / AP headlines of 27 Nov 2026)

1. **Lead — Black Friday:** US shoppers gear up as Wall Street reopens for a
   half-day session after Thanksgiving; holiday spending is seen topping
   $1 trillion.
2. **Energy —** Oil jumps as Houthi strikes hit the Ras Tanura refinery and
   mines hit two tankers in the Strait of Hormuz; Brent settles at $96.57.
3. **War —** Russia hits two grain ships off Odesa, 100,000+ tonnes of grain.
4. **War —** An Iranian drone kills two Italians in Kuwait, technicians for
   the Italian unit of Rheinmetall.
5. **Trade —** Trump calls pre-election GDP figures "fake" and demands a
   probe; new tariffs proposed on 14 trading partners.
6. **Markets —** Nasdaq dodges a bear market after a 4.7% intraday plunge;
   S&P puts Nvidia on negative credit watch.

A "By the Numbers" strip closes the poster: Brent $96.57 · Nasdaq −0.6% ·
Bank of Korea rate 3.25% · 100,000 t of grain · tariffs on 14 partners.

## Run it

```sh
python3 main.py   # writes /output/entry.png and artwork.png
```

## License

MIT — see `LICENSE`.
