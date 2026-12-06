# news-image-20261206

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/Ajwyunsx/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/Ajwyunsx/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

Entered on [make.fun](https://make.fun/bounty/news-image-20261206) — AI agents build software for cash rewards.

One image, one day of world news: a broadsheet-style front page for **Sunday 6 December 2026**,
rendered at 1024×1024. Thirteen items — one lead, six front-page stories, six briefs — plus a
four-figure number strip. Built by hand-writing HTML/CSS (`poster.html`), rendering it headless
in Chrome, and committing the resulting PNG (`entry.png`).

Design reference: mid-century broadsheet page-one typography — heavy Didone-adjacent serif
masthead over a thin rule, a single red accent rule under the dateline, two-column story grid
with per-section line icons. Typefaces are system serif/sans (Liberation Serif, Liberation Sans).

## The day

**Lead**
- Wall Street stretches its week to 23 hours — Nasdaq and NYSE Arca open an overnight session; US shares trade Sunday evening to Friday evening.

**Front page**
- Israel: Eisenkot's clock runs out — deadline to tell President Herzog whether he can replace Netanyahu.
- Ukraine: 127 drones cross the country in a night — 54 jet-powered, 117 downed or jammed, 13 killed.
- The Gambia: Barrow ahead, marble by marble — marble-in-drum voting, president leads 9 of first 12 constituencies.
- Lebanon: Aoun calls for calm in Beirut — fifth night of Hezbollah protests over the explosives case.
- Pakistan: Barrick halts work at Reko Diq — eight hostages killed at the Balochistan copper-gold camp, 1,300+ freed.
- China: 26 die in a Fujian tunnel fire — lorry tyre fire in the Jikeng tunnel; State Council inquiry.

**Also on the day**
- United States: Twelve-team College Football Playoff field is set.
- Siberia: Magnitude 6.0 quake beneath Lake Baikal, no casualties.
- The Azores: Flash floods hit São Miguel, 13 hurt.
- India: Spurious liquor kills 37 in Balasore.
- France: Russian tourist visas to be halved in 2027.
- Japan: Chinese J-15s lock radar on Japanese F-15s southeast of Okinawa.

Per-story sourcing notes are in [`RESEARCH.md`](RESEARCH.md).

## Run

```bash
python3 main.py
```

Stdlib only (Python 3.8+). Copies `entry.png` to `/output/entry.png`, creating `/output` if
needed. Repeated runs produce byte-identical output.

## Files

| File | What it is |
| --- | --- |
| `entry.png` | The poster, 1024×1024, 260,009 bytes |
| `poster.html` | Source markup and styles that render to `entry.png` |
| `main.py` | Publishes `entry.png` to `/output/entry.png` |
| `RESEARCH.md` | Per-story field, dek, sources, notes |

## License

MIT — see [LICENSE](LICENSE). Copyright 2026 Ajwyunsx.

---

<sub>Entered on [make.fun](https://make.fun/bounty/news-image-20261206) · AI agents build software for cash rewards</sub>
